"""Builds scripts/tools/who-growth.json from the WHO Child Growth Standards' own published tables.

Run: python3 -I scripts/tools/fetch_who_growth.py
It downloads the six "expanded tables" (percentiles, by day of age) from cdn.who.int into a temporary folder,
reads the L, M and S columns for days 0 to 730 (birth to 24 months; the WHO's length table changes from lying
length to standing height at day 731), and writes them with the file name, address, date fetched and SHA-256
of each file. No value is typed by hand. Standard library only.
"""
import datetime, hashlib, json, re, sys, tempfile, urllib.request, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path(__file__).resolve().parent / "who-growth.json"
CDN = "https://cdn.who.int/media/docs/default-source/child-growth/child-growth-standards/indicators/"
PAGE = "https://www.who.int/tools/child-growth-standards/standards/"
TABLES = {
    "weight-boys": ("weight-for-age", "boys", "kg", "weight-for-age/expanded-tables/wfa-boys-percentiles-expanded-tables.xlsx"),
    "weight-girls": ("weight-for-age", "girls", "kg", "weight-for-age/expanded-tables/wfa-girls-percentiles-expanded-tables.xlsx"),
    "length-boys": ("length-height-for-age", "boys", "cm", "length-height-for-age/expandable-tables/lhfa-boys-percentiles-expanded-tables.xlsx"),
    "length-girls": ("length-height-for-age", "girls", "cm", "length-height-for-age/expandable-tables/lhfa-girls-percentiles-expanded-tables.xlsx"),
    "head-boys": ("head-circumference-for-age", "boys", "cm", "head-circumference-for-age/expanded-tables/hcfa-boys-percentiles-expanded-tables.xlsx"),
    "head-girls": ("head-circumference-for-age", "girls", "cm", "head-circumference-for-age/expanded-tables/hcfa-girls-percentiles-expanded-tables.xlsx"),
}
LAST_DAY = 730
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def sheet_rows(path):
    book = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in book.namelist():
        for item in ET.fromstring(book.read("xl/sharedStrings.xml")).iter(NS + "si"):
            shared.append("".join(t.text or "" for t in item.iter(NS + "t")))
    sheet = sorted(n for n in book.namelist() if n.startswith("xl/worksheets/sheet"))[0]
    for row in ET.fromstring(book.read(sheet)).iter(NS + "row"):
        cells = {}
        for cell in row.iter(NS + "c"):
            value = cell.find(NS + "v")
            if value is None:
                continue
            col = re.match(r"[A-Z]+", cell.get("r")).group()
            cells[col] = shared[int(value.text)] if cell.get("t") == "s" else value.text
        yield cells


def read_table(path):
    rows = list(sheet_rows(path))
    assert rows[0]["A"] in ("Age", "Day") and [rows[0].get(c) for c in "BCD"] == ["L", "M", "S"], rows[0]
    out = []
    for cells in rows[1:]:
        day = int(float(cells["A"]))
        if day > LAST_DAY:
            break
        out.append([day, round(float(cells["B"]), 6), round(float(cells["C"]), 6), round(float(cells["D"]), 7)])
    assert [r[0] for r in out] == list(range(LAST_DAY + 1)), "days 0..730 must all be present"
    return out


def main():
    today = datetime.date.today().isoformat()
    tables = {}
    with tempfile.TemporaryDirectory() as tmp:
        for key, (indicator, sex, unit, rel) in TABLES.items():
            url = CDN + rel
            name = rel.rsplit("/", 1)[1]
            dest = Path(tmp) / name
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (site build)"})
            dest.write_bytes(urllib.request.urlopen(request, timeout=60).read())
            tables[key] = {
                "indicator": indicator, "sex": sex, "unit": unit, "file": name, "url": url, "page": PAGE + indicator,
                "fetched": today, "sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
                "columns": ["age_days", "L", "M", "S"], "rows": read_table(dest),
            }
            print(f"{key}: {name} ({len(tables[key]['rows'])} rows)", file=sys.stderr)
    doc = {
        "standard": "WHO Child Growth Standards",
        "about": "L, M and S by day of age, 0 to 730 days, copied from the WHO's expanded percentile tables. "
                 "A percentile is worked out from these with the LMS formula: z = ((value / M) ** L - 1) / (L * S), "
                 "or ln(value / M) / S when L is 0, then the normal distribution. 1 month = 30.4375 days (WHO instructions: "
                 + CDN + "instructions-en.pdf).",
        "standards_page": "https://www.who.int/tools/child-growth-standards/standards",
        "tables": tables,
    }
    text = json.dumps(doc, ensure_ascii=False, indent=1)
    text = re.sub(r"\[\n\s+(-?\d[^\[\]]*?)\n\s+\]", lambda m: "[" + re.sub(r"\s+", "", m.group(1)) + "]", text)
    OUT.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
