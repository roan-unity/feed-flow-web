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
        "h1": "A baby report for your health visitor, from your own log"},
    "share-feeding-log": {
        "title": "Shared Baby Tracker App for UK Parents | Feed Flow!",
        "description": "A shared baby tracker for you, your partner, grandparents or a sitter. Everyone logs from their own iPhone. Sharing is free. Invite everyone who looks after your baby.",
        "h1": "A shared baby tracker for you and your partner"},
}
UK_SLUG = {slug: "uk/" + slug for slug in PAGES}

# Words only, never inside an address (no match after / or -).
SWAPS = [("pediatrician, midwife, health nurse or lactation professional", "paediatrician, midwife, health visitor or lactation professional"), ("diapers", "nappies"), ("diaper", "nappy"), ("pediatricians", "paediatricians"), ("pediatrician", "paediatrician"),
         ("A nurse can see", "A health visitor can see"), ("PDF for a nurse", "PDF for a health visitor"), ("health nurse", "health visitor"), ("colors", "colours"), ("color", "colour"), ("organizes", "organises"),
         ("organize", "organise"), ("organized", "organised"), ("Combo feeding", "Mixed feeding"),
         ("personalized", "personalised"), ("summarizes", "summarises")]


def words(text):
    for us, uk in SWAPS:
        text = re.sub(rf"(?<![/\\-])\b{us}\b", uk, text)
        text = re.sub(rf"(?<![/\\-])\b{us[0].upper() + us[1:]}\b", uk[0].upper() + uk[1:], text)
    return text


def british(value):
    """Spelling only, never units: a number is not converted here. In HTML only the text between tags and the alt texts change,
    so no attribute, address or style (color:) is touched."""
    if isinstance(value, str):
        parts = re.split(r"(<style.*?</style>|<script.*?</script>|<[^>]*>)", value, flags=re.S)
        for i, part in enumerate(parts):
            if i % 2 == 0:
                parts[i] = words(part)
            elif not part.startswith(("<style", "<script")):
                parts[i] = re.sub(r'(?<= alt=")[^"]*', lambda m: words(m.group(0)), part)
        return "".join(parts)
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
    html = re.sub(r"<main.*?</main>", lambda m: british(re.sub(r'href="/([a-z-]+)"', twin, m.group(0))), html, flags=re.S)
    path.write_text(html.replace('content="en_US"', 'content="en_GB"'), encoding="utf-8")
    sitemap = ROOT / "sitemap.xml"
    text = sitemap.read_text(encoding="utf-8")
    loc = f"<loc>{SITE}/{page['slug']}</loc>"
    if loc not in text:
        us = re.search(rf"<loc>{SITE}/{page['angle']}</loc><lastmod>([^<]*)</lastmod>", text)
        at = text.rfind("</urlset>")
        text = text[:at] + f"  <url>{loc}<lastmod>{us.group(1)}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n" + text[at:]
        sitemap.write_text(text, encoding="utf-8")
    print(f"Built {page['file']}")
