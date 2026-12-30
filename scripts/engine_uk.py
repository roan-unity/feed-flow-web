"""British twins of the two angle pages the feature-page engine writes (baby-report, share-feeding-log), under /uk/.

They are the American page with British words (SWAPS) and a British title, description and headline, so they follow the
American page on every build. The landing twins live in scripts/landing_uk.py.
"""
import copy
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://tryfeedflow.app"

PAGES = {
    "baby-report": {
        "title": "Baby Feeding Log for Your Health Visitor | Feed Flow!",
        "description": "A baby report for your health visitor: feeds, nappies, sleep, WHO growth curves, allergens and reactions. Private in your iCloud and ready to share.",
        "h1": "A baby report for your health visitor, from your own log."},
    "share-feeding-log": {
        "title": "Baby Tracker App to Share With Your Partner | Feed Flow!",
        "description": "A shared baby tracker for you, your partner, grandparents or a sitter. Everyone logs from their own iPhone. Sharing is free, with no limit on caregivers.",
        "h1": "A shared baby tracker for you and your partner."},
}
UK_SLUG = {slug: "uk/" + slug for slug in PAGES}

# Words only, never inside an address (no match after / or -).
SWAPS = [("diapers", "nappies"), ("diaper", "nappy"), ("pediatricians", "paediatricians"), ("pediatrician", "paediatrician"),
         ("health nurse", "health visitor"), ("colors", "colours"), ("color", "colour"), ("organizes", "organises"),
         ("organize", "organise"), ("organized", "organised"), ("ounces", "millilitres"),
         ("personalized", "personalised"), ("summarizes", "summarises")]


def british(value):
    if isinstance(value, str):
        for us, uk in SWAPS:
            value = re.sub(rf"(?<![/\\-])\b{us}\b", uk, value)
            value = re.sub(rf"(?<![/\\-])\b{us.capitalize()}\b", uk.capitalize(), value)
        return value
    if isinstance(value, (list, tuple)):
        return type(value)(british(v) for v in value)
    return value


def pages(all_pages):
    out = []
    for slug, over in PAGES.items():
        us = next(p for p in all_pages if p["slug"] == slug)
        page = copy.deepcopy(us)
        for key in ("eyebrow", "intro", "alt", "body", "faqs"):
            page[key] = british(page[key])
        page["related"] = [("/uk" + u if u.lstrip("/") in UK_SLUG else u, british(label)) for u, label in us["related"]]
        page.update(over, slug="uk/" + slug, file=f"uk/{slug}.html", lang="en-GB", ui="en", ct_lang="uk", angle=slug)
        out.append(page)
    return out


def write(page, html):
    path = ROOT / page["file"]
    path.parent.mkdir(parents=True, exist_ok=True)
    import landing_uk
    twin = lambda m: f'href="/{landing_uk.UK_SLUG.get(m.group(1), m.group(1))}"'
    html = re.sub(r"<main.*?</main>", lambda m: re.sub(r'href="/([a-z-]+)"', twin, m.group(0)), html, flags=re.S)
    path.write_text(html.replace("midwife, health nurse", "midwife, health visitor"), encoding="utf-8")
    sitemap = ROOT / "sitemap.xml"
    text = sitemap.read_text(encoding="utf-8")
    loc = f"<loc>{SITE}/{page['slug']}</loc>"
    if loc not in text:
        at = text.rfind("</urlset>")
        text = text[:at] + f"  <url>{loc}<lastmod>2026-12-30</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n" + text[at:]
        sitemap.write_text(text, encoding="utf-8")
    print(f"Built {page['file']}")
