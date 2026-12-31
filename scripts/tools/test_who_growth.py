"""Checks the growth percentile calculator against the Feed Flow app and against the WHO's own tables.

Run: python3 -I scripts/tools/test_who_growth.py [--app /path/to/ff-167/MilkLogger/Services/WHOGrowthData.swift]

What runs where
- The calculator side is the page's own script, tools/growth-percentile.js, run in JavaScriptCore (macOS `jsc`),
  with the WHO rows read from the BUILT page (tools/baby-growth-percentile-calculator.html, #gpData): what ships.
- The app side is the app's own Swift file, copied read-only into a temporary folder, compiled with `swiftc` next to
  two stub enums (Gender, GrowthMetric) and a small main. Nothing in the app's repository is changed or built.
- The WHO side is ten hand-picked values from the WHO's published percentile tables (listed in WHO_PICKS with file,
  row and column), plus scripts/tools/who-growth.json for the full daily L, M and S.

It prints every difference. It exits 1 when the calculator disagrees with the WHO beyond the stated tolerance.
Differences from the app are printed as findings and do not fail the run (the spec asks for them to be reported).
"""
import argparse, json, math, re, statistics, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "tools" / "baby-growth-percentile-calculator.html"
SCRIPT = ROOT / "tools" / "growth-percentile.js"
DATA = json.loads((ROOT / "scripts" / "tools" / "who-growth.json").read_text(encoding="utf-8"))
JSC = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc"
APP_DEFAULT = "/Users/robinandersson/Developer/ff-167/MilkLogger/Services/WHOGrowthData.swift"
METRICS = {"weight": ".weight", "length": ".height", "head": ".headCircumference"}
PCTS = [3, 15, 50, 85, 97]
Z = {3: -1.880794, 15: -1.036433, 50: 0.0, 85: 1.036433, 97: 1.880794}
WEEKS = [0, 1, 2, 3, 4, 6, 8, 10, 13, 17, 21, 26, 30, 35, 39, 45, 52, 65, 78, 104]  # twenty ages per table and sex

# Ten inputs read from the WHO's published percentile tables (cdn.who.int, fetched 2026-11-29). Expanded tables give
# 3 decimals, so the calculator must print the column's percentile exactly. The two simplified tables round to 0.1,
# so there the expected percentile is the column's, within the rounding of the WHO's printed value.
WHO_PICKS = [
    ("weight-girls", 0, 3.232, 50, "wfa-girls-percentiles-expanded-tables.xlsx, Age 0, P50"),
    ("weight-boys", 183, 7.081, 15, "wfa-boys-percentiles-expanded-tables.xlsx, Age 183, P15"),
    ("weight-girls", 365, 11.331, 97, "wfa-girls-percentiles-expanded-tables.xlsx, Age 365, P97"),
    ("length-boys", 61, 54.676, 3, "lhfa-boys-percentiles-expanded-tables.xlsx, Day 61, P3"),
    ("length-girls", 548, 83.722, 85, "lhfa-girls-percentiles-expanded-tables.xlsx, Day 548, P85"),
    ("head-boys", 91, 40.501, 50, "hcfa-boys-percentiles-expanded-tables.xlsx, Age 91, P50"),
    ("head-girls", 730, 45.733, 15, "hcfa-girls-percentiles-expanded-tables.xlsx, Age 730, P15"),
    ("weight-boys", 730, 9.317, 1, "wfa-boys-percentiles-expanded-tables.xlsx, Age 730, P1"),
    ("weight-boys", 4 * 30.4375, 7.9, 85, "tab_wfa_boys_p_0_5.xlsx, Month 4, P85 (printed to 0.1 kg)"),
    ("weight-girls", 6 * 7, 4.6, 50, "tab_wfa_girls_p_0_13.xlsx, Week 6, P50 (printed to 0.1 kg)"),
]

# Corrected age: expected curve day for (chronological days, weeks + days of pregnancy at birth), derived by hand
# from CorrectedAge.swift (applies: >= 22 days before the due date, which is before 37 completed weeks, and chronological age <= 730 days; corrected
# age = days since the due date; more than 21 days before term -> no percentile; within 21 days -> day 0).
CORRECTED = [
    (100, None, 100), (100, (39, 0), 100), (100, (37, 1), 100), (100, (37, 0), 100), (100, (36, 6), 78), (100, (32, 0), 44),
    (20, (32, 0), None), (40, (32, 0), 0), (34, (32, 0), None), (35, (32, 0), 0), (36, (32, 0), 0), (56, (32, 0), 0),
    (730, (30, 0), 660), (731, (30, 0), 731), (0, (40, 0), 0),
]


def lms_value(z, L, M, S):
    return M * math.exp(S * z) if abs(L) < 1e-12 else M * (1 + L * S * z) ** (1 / L)


def who_daily(key, day):
    """L, M, S at a (possibly fractional) day, interpolated between the WHO's daily rows."""
    rows = DATA["tables"][key]["rows"]
    a = int(math.floor(day)); b = min(a + 1, 730); f = day - a
    return [rows[a][i] + (rows[b][i] - rows[a][i]) * f for i in (1, 2, 3)]


def edge_ok(shown, exact, want):
    """A value ON the 3rd or 97th line prints the line, or the step outside it when it sits a rounding hair beyond:
    like the app, the site never rounds a value from outside the band into it (WHOGrowthData.percentile)."""
    if shown == want:
        return True
    return (want == 3 and shown == 2 and exact > 2.99) or (want == 97 and shown == 98 and exact < 97.01)


def run_js(cases, ages):
    html = PAGE.read_text(encoding="utf-8")
    page_data = re.search(r'<script type="application/json" id="gpData">(.*?)</script>', html, re.S).group(1)
    harness = f"""var window = this;
load({json.dumps(str(SCRIPT))});
var D = {page_data}, G = window.FFGrowth, cases = {json.dumps(cases)}, ages = {json.dumps(ages)};
var out = cases.map(function (c) {{ var r = G.measure(D.t[c.key], D.d, c.day, c.value); return [r.pct, r.shown, r.z]; }});
var ca = ages.map(function (a) {{ var r = G.curveAge(a[0], a[1]); return r.day; }});
var lmsAt = cases.map(function (c) {{ return G.lms(D.t[c.key], D.d, c.day); }});
print(JSON.stringify({{m: out, ca: ca, lms: lmsAt}}));"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "harness.js"
        path.write_text(harness, encoding="utf-8")
        res = subprocess.run([JSC, str(path)], capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def run_app(app_swift, cases):
    main = """import Foundation
enum Gender { case male, female }
enum GrowthMetric { case weight, height, headCircumference }
let input = try! JSONSerialization.jsonObject(with: FileHandle.standardInput.readDataToEndOfFile()) as! [[String: Any]]
var out: [[Any]] = []
for c in input {
    let sex: Gender = (c["sex"] as! String) == "boys" ? .male : .female
    let m: GrowthMetric = { switch c["metric"] as! String { case "weight": return .weight; case "length": return .height; default: return .headCircumference } }()
    let w = c["weeks"] as! Double, v = c["value"] as! Double
    let p = WHOGrowthData.percentile(value: v, atWeeks: w, sex: sex, metric: m) ?? -1
    let e = WHOGrowthData.exactPercentile(value: v, atWeeks: w, sex: sex, metric: m) ?? -1
    let b = WHOGrowthData.percentiles(atWeeks: w, sex: sex, metric: m)!
    out.append([p, e, b.p3, b.p50, b.p97, WHOGrowthData.isBiologicallyPlausible(value: v, atWeeks: w, sex: sex, metric: m) ? 1 : 0])
}
print(String(data: try! JSONSerialization.data(withJSONObject: out), encoding: .utf8)!)
"""
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / "WHOGrowthData.swift").write_text(Path(app_swift).read_text(encoding="utf-8"), encoding="utf-8")
        (t / "main.swift").write_text(main, encoding="utf-8")
        subprocess.run(["swiftc", "-O", "-o", str(t / "app"), str(t / "main.swift"), str(t / "WHOGrowthData.swift")], check=True, capture_output=True)
        res = subprocess.run([str(t / "app")], input=json.dumps(cases), capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default=APP_DEFAULT)
    args = ap.parse_args()
    failures = 0

    # 1. App comparison: twenty ages per table and sex, at the WHO's own 3rd, 15th, 50th, 85th and 97th values.
    cases = []
    for key in DATA["tables"]:
        metric, sex = key.split("-")
        for w in WEEKS:
            day = w * 7
            L, M, S = who_daily(key, day)
            for p in PCTS:
                cases.append({"key": key, "metric": metric, "sex": sex, "day": day, "weeks": float(w), "value": round(lms_value(Z[p], L, M, S), 4), "who": p})
    calc = run_js(cases, [])["m"]
    app = run_app(args.app, cases) if Path(args.app).is_file() else None
    print("== 1. Calculator against the app, 20 ages x 6 tables x 5 WHO values (value = the WHO's own percentile value at that age)")
    if app is None:
        print(f"   app file not found at {args.app}: skipped")
    else:
        by_key = {}
        for c, js, a in zip(cases, calc, app):
            by_key.setdefault(c["key"], []).append((c, js, a))
        for key, rows in by_key.items():
            diffs = [js[1] - a[0] for c, js, a in rows]
            curve = []
            for c, js, a in rows:
                L, M, S = who_daily(key, c["day"])
                curve.append((c["weeks"], a[2] - lms_value(Z[3], L, M, S), a[3] - M, a[4] - lms_value(Z[97], L, M, S)))
            n_diff = sum(1 for d in diffs if d)
            worst = max(rows, key=lambda r: abs(r[1][1] - r[2][0]))
            print(f"-- {key}: printed percentile differs in {n_diff} of {len(rows)} inputs; mean |diff| {statistics.mean(abs(d) for d in diffs):.1f}, "
                  f"largest {worst[1][1] - worst[2][0]:+d} (week {worst[0]['weeks']:g}, WHO P{worst[0]['who']} = {worst[0]['value']}: site {worst[1][1]}, app {worst[2][0]})")
            print(f"   app curve minus WHO curve, largest: P3 {max((x[1] for x in curve), key=abs):+.2f}, P50 {max((x[2] for x in curve), key=abs):+.2f}, P97 {max((x[3] for x in curve), key=abs):+.2f} ({DATA['tables'][key]['unit']})")
            for c, js, a in rows:
                d = js[1] - a[0]
                if d:
                    print(f"     week {c['weeks']:>5g}  value {c['value']:>8}  WHO P{c['who']:<2}  site {js[1]:>2}  app {a[0]:>2}  diff {d:+d}  (app band P3/P50/P97 {a[2]:.2f}/{a[3]:.2f}/{a[4]:.2f})")

    # 2. Self-consistency: at the WHO's own value for P, the calculator must print P (within the page table's thinning).
    print("\n== 2. Calculator at the WHO's own percentile values (same 600 inputs)")
    edge = [(c, js) for c, js in zip(cases, calc) if js[1] != c["who"] and edge_ok(js[1], js[0], c["who"])]
    miss = [(c, js) for c, js in zip(cases, calc) if not edge_ok(js[1], js[0], c["who"])]
    print(f"   {len(cases) - len(miss) - len(edge)} of {len(cases)} print the WHO's percentile exactly; {len(edge)} sit on the 3rd or 97th line "
          f"and print the step outside it (2 or 98), as the app does for a value a rounding hair beyond the line; {len(miss)} miss; largest |exact - expected| {max(abs(js[0] - c['who']) for c, js in zip(cases, calc)):.3f} points")
    for c, js in miss:
        print(f"   MISS {c['key']} week {c['weeks']:g} P{c['who']}: printed {js[1]} (exact {js[0]:.3f})"); failures += 1

    # 3. Thinning: the page carries every day to day 55, then every week. Measure against all 731 daily rows.
    dense = []
    for key in DATA["tables"]:
        for day in range(0, 731):
            L, M, S = DATA["tables"][key]["rows"][day][1:]
            for zz in (-2.5, -1.88, -1, 0, 1, 1.88, 2.5):
                dense.append({"key": key, "day": day, "value": lms_value(zz, L, M, S), "z": zz})
    dres = run_js(dense, [])["m"]
    worst = max(((abs(js[2] - c["z"]), c) for c, js in zip(dense, dres)), key=lambda t: t[0])
    cdf = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2))) * 100
    wp = max(((abs(js[0] - cdf(c["z"])), c) for c, js in zip(dense, dres)), key=lambda t: t[0])
    print(f"\n== 3. Page table (thinned) against the WHO's daily table, {len(dense)} inputs")
    print(f"   largest z difference {worst[0]:.4f} ({worst[1]['key']} day {worst[1]['day']}); largest percentile difference {wp[0]:.3f} points ({wp[1]['key']} day {wp[1]['day']}, z {wp[1]['z']})")
    if wp[0] > 0.5:
        failures += 1

    # 4. Ten hand-picked inputs from the WHO's own published percentile tables.
    print("\n== 4. Ten hand-picked inputs against the WHO's published percentile tables")
    picks = [{"key": k, "day": d, "value": v} for k, d, v, p, src in WHO_PICKS]
    pres = run_js(picks, [])["m"]
    for (k, d, v, p, src), js in zip(WHO_PICKS, pres):
        rounded = "0.1" in src
        if rounded:
            L, M, S = who_daily(k, d)
            lo_p = round(cdf(((((v - 0.05) / M) ** L - 1) / (L * S)) if abs(L) > 1e-12 else math.log((v - 0.05) / M) / S))
            hi_p = round(cdf(((((v + 0.05) / M) ** L - 1) / (L * S)) if abs(L) > 1e-12 else math.log((v + 0.05) / M) / S))
            ok = lo_p <= js[1] <= hi_p and lo_p <= p <= hi_p
            note = f"(the WHO's 0.1 rounding spans percentiles {lo_p} to {hi_p})"
        else:
            ok = edge_ok(js[1], js[0], p)
            note = "" if js[1] == p else f"(on the line, a hair beyond it: printed as the step outside, as the app does)"
        print(f"   {'ok  ' if ok else 'FAIL'} {src}: {v} at day {d:g} -> printed {js[1]} (exact {js[0]:.2f}), WHO column P{p} {note}")
        failures += 0 if ok else 1

    # 5. Corrected age, against the rule read from CorrectedAge.swift.
    print("\n== 5. Corrected age (curve day) against CorrectedAge.swift's rule")
    ages = [[c, None if ga is None else ga[0] * 7 + ga[1]] for c, ga, _ in CORRECTED]
    got = run_js([], ages)["ca"]
    for (c, ga, want), g in zip(CORRECTED, got):
        ok = g == want
        print(f"   {'ok  ' if ok else 'FAIL'} {c} days old, born at {('%d+%d weeks' % ga) if ga else 'term (no switch)'}: curve day {g}, expected {want}")
        failures += 0 if ok else 1

    print(f"\n{'PASS' if not failures else 'FAIL'}: {failures} failure(s) against the WHO or the corrected-age rule")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
