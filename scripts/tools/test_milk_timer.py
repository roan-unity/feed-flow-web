"""Self test of the milk timer's sums, run on the page's own script (tools/milk-timer.js) in macOS JavaScriptCore.

Run: python3 -I scripts/tools/test_milk_timer.py
"""
import json, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JSC = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc"
ROWS = json.loads((ROOT / "scripts" / "tools" / "milk-times.json").read_text(encoding="utf-8"))["rows"]

ADD = [  # made (local time), amount, unit, expected end
    ("2026-12-30T07:43", 24, "hours", "2026-12-31T07:43"),
    ("2026-12-30T07:43", 4, "days", "2027-01-03T07:43"),
    ("2026-12-20T10:00", 2, "weeks", "2027-01-03T10:00"),
    ("2026-08-31T09:00", 6, "months", "2027-02-28T09:00"),
    ("2027-08-31T09:00", 6, "months", "2028-02-29T09:00"),
    ("2026-12-31T09:00", 6, "months", "2027-06-30T09:00"),
    ("2026-10-31T09:00", 6, "months", "2027-04-30T09:00"),
    ("2028-02-29T09:00", 12, "months", "2029-02-28T09:00"),
    ("2026-05-05T09:00", 6, "months", "2026-11-05T09:00"),
]
SPAN = [  # end, now, expected months, weeks, days
    ("2027-06-30T09:00:00", "2026-12-31T09:00:05", [6, 0, 0]),
    ("2027-02-28T09:00:00", "2026-08-31T09:00:00", [6, 0, 0]),
    ("2027-03-20T09:00:00", "2027-01-31T09:00:00", [1, 2, 6]),
    ("2027-01-31T09:00:00", "2027-01-15T08:00:00", [0, 2, 2]),
]


def main():
    js = f"""load({json.dumps(str(ROOT / "tools" / "milk-timer.js"))});
var F = FFMilk, add = {json.dumps(ADD)}, span = {json.dumps(SPAN)}, rows = {json.dumps([[r["id"], r["amount"], r["unit"]] for r in ROWS])};
var a = add.map(function (c) {{ return +F.addTime(new Date(c[0]), c[1], c[2]) === +new Date(c[3]); }});
var s = span.map(function (c) {{ return F.spanParts(new Date(c[0]), new Date(c[1])); }});
var d = rows.filter(function (r) {{ return F.needsDate(r[1], r[2]); }}).map(function (r) {{ return r[0]; }});
var neg = 0, t0 = +new Date(2026, 0, 1, 9);
for (var i = 0; i < 800; i++) [6, 12].forEach(function (n) {{ var m = new Date(t0 + i * 864e5), e = F.addTime(m, n, "months"), p = F.spanParts(e, new Date(+m + 5000)); if (p[0] !== n || p[1] || p[2]) neg++; }});
print(JSON.stringify({{a: a, s: s, d: d, neg: neg}}));"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "h.js"
        path.write_text(js, encoding="utf-8")
        r = json.loads(subprocess.run([JSC, str(path)], capture_output=True, text=True, check=True).stdout)
    want = {x["id"] for x in ROWS if x["unit"] in ("days", "weeks", "months") or (x["unit"] == "hours" and x["amount"] >= 24)}
    checks = [(f"{c[0]} + {c[1]} {c[2]} = {c[3]}", ok) for c, ok in zip(ADD, r["a"])]
    checks += [(f"left from {c[1]} to {c[0]}: {got}", got == c[2]) for c, got in zip(SPAN, r["s"])]
    checks += [(f"asks for a date: {len(r['d'])} rows of 24 hours or more", set(r["d"]) == want)]
    checks += [("800 start days, 6 and 12 months: a full span always reads as whole months", r["neg"] == 0)]
    for name, ok in checks:
        print("ok  " if ok else "FAIL", name)
    bad = sum(1 for _, ok in checks if not ok)
    print(f"{len(checks) - bad} of {len(checks)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
