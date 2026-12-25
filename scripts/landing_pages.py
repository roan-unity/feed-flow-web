"""Landing pages, one per App Store custom product page (RELEASE_STRATEGY section 10.3). English only for now.

Data: content/landing-pages.json. Template: render() below. build-content.py calls build() after the normal pages are
written; a landing page replaces the generated page of the same slug (its translated twins and hreflang links are kept).

Each page's App Store link carries ct=<slug> and an (empty until it exists) ppid. The link carries data-keep-ct so that
analytics.js does not overwrite the page's own campaign token at click time.
"""
import json
import re
from html import escape
from pathlib import Path

from lang_pages import EN_MOVED

ROOT = Path(__file__).resolve().parents[1]
STORE_BASE = "https://apps.apple.com/app/apple-store/id6782075454?pt=126898045"
DATE = "2026-12-25"


US_SPELLING = {"programme": "program"}  # the only UK spelling left in the six restored articles (checked 2026-12-25)


# US wording for the restored articles (round 3): the English source text in build-content.py stays as it is, so the
# translation hashes built on it do not change. Each (old, new) must be found, or the build stops.
ARTICLE_EDITS = {
    "formula-feeding": [("so you do not need to unlock the phone and search through an app at 3am.",
                         "so you can check the time left without unlocking the phone or opening the app.")],
    "growth-development": [("The example above is a real app report: <strong>7.4 kg at the 49th weight percentile</strong> and <strong>66.3 cm at the 50th height percentile</strong>.",
                            "As an example, a baby who weighs <strong>16 lb 5 oz</strong> can sit at the 49th weight percentile, and one who measures <strong>26 in</strong> long at the 50th height percentile.")],
    "sleep-tracker": [("between 19:00 and 06:00", "between 7:00 PM and 6:00 AM")],
    "solids-allergens": [("<time>Yesterday · 12:10</time>", "<time>Yesterday · 12:10 PM</time>"), ("<time>Today · 08:40</time>", "<time>Today · 8:40 AM</time>")],
}


def store_link(slug, ppid=""):
    # ppid stays empty until Apple assigns the custom product page id; the link works without it.
    return f"{STORE_BASE}&ct={slug}&mt=8&ppid={ppid}"


def comment(text):
    return f"<!-- UNVERIFIED: {text.replace('--', '- -')} -->"


def img_tag(base, alt, first, h=780):
    prio = 'fetchpriority="high"' if first else 'loading="lazy"'
    return (f'<img src="{base}-360.webp" srcset="{base}-360.webp 1x, {base}-720.webp 2x" width="360" height="{h}" style="aspect-ratio:360/{h}{';margin-top:auto' if h < 780 else ''}" '
            f'{prio} decoding="async" alt="{escape(alt, quote=True)}">')


def note_comment(text):
    return f"<!-- {text.replace('--', '- -')} -->"


def shot(slug, i, frame):
    note = comment(frame["unv"]) if frame.get("unv") else ""
    note += note_comment(frame["note"]) if frame.get("note") else ""
    if frame.get("img"):
        media = img_tag(frame["img"], frame["alt"], i == 0, frame.get("h", 780))
    else:
        # A deliberate placeholder until the frame is captured from the app: no file path or code on the page.
        name = f"screens/landing/{slug}-{i + 1}"
        media = (f'<div class="lp-ph" role="img" aria-label="Screenshot coming soon: {escape(frame["alt"], quote=True)}">'
                 f'<span class="lp-ph-phone" aria-hidden="true"></span><span class="lp-ph-t">Screenshot coming soon</span>'
                 f'<span class="lp-ph-d">{escape(frame["alt"])}</span></div>')
        note = note_comment(f"OWED SCREENSHOT: /{name}-360.webp and -720.webp. App screen and state: {frame.get('frame', frame['alt'])}") + note
    return f'<li>{note}<figure class="lp-shot">{media}<figcaption>{escape(frame["caption"])}</figcaption></figure></li>'


def article_from(old_html, slug):
    """The long article of the page this landing page replaced (article and aside, as the normal build wrote it a moment ago),
    without its FAQ block: the landing page has its own FAQ and the only FAQ structured data."""
    start = old_html.find('<div class="wrap content-layout">')
    if start == -1:
        raise SystemExit(f"landing {slug}: no article in the freshly built page; the normal build must write it first")
    end = old_html.find("</aside></div>", start)
    layout = old_html[start:end + len("</aside></div>")]
    faq = layout.find('<section id="faq">')
    if faq != -1:
        layout = layout[:faq] + layout[layout.find("</section>", faq) + len("</section>"):]
    # US spelling on the US landing pages; the English source text (and the translation hashes built on it) stays as it is.
    for uk, us in US_SPELLING.items():
        layout = layout.replace(uk, us)
    for old, new in ARTICLE_EDITS.get(slug, []):
        if old not in layout:
            raise SystemExit(f"landing {slug}: article edit not found: {old[:50]}")
        layout = layout.replace(old, new)
    return layout


def render(page, h):
    """h: helpers from build-content.py (header, footer, icon, L, schema, twins/hreflang of the existing page)."""
    t = h["L"]["en"]
    slug = page["slug"]
    url = "https://tryfeedflow.app/" + slug
    link = store_link(slug, h["ppid"].get(slug, ""))
    btn = lambda: f'<a class="btn btn-primary" href="{link}" data-keep-ct>{h["icon"]("apple", "apple")}{t["download"]}</a>'
    hero_img = next((f["img"] for f in page["heroes"] if f.get("img")), None)
    schema_page = {"slug": slug, "title": page["title"], "description": page["description"], "image": (hero_img + "-720.webp") if hero_img else "/og.png",
                   "eyebrow": page["eyebrow"], "faqs": [(f["q"], f["a"]) for f in page["faqs"]], "related": page["related"], "date": DATE}
    shots = "".join(shot(slug, i, f) for i, f in enumerate(page["heroes"]))
    benefits = "".join(
        f'<div class="lp-benefit">{comment(b["unv"]) if b.get("unv") else ""}<span class="lp-num" aria-hidden="true">{i + 1}</span><h3>{escape(b["h"])}</h3><p>{escape(b["p"])}</p></div>'
        for i, b in enumerate(page["benefits"]))
    faqs = "".join(f'<details>{comment(f["unv"]) if f.get("unv") else ""}<summary>{escape(f["q"])}</summary><div>{escape(f["a"])}</div></details>' for f in page["faqs"])
    related = "".join(f'<a class="resource-card" href="{u}"><span class="tag">{t["explore"]}</span><h3>{escape(l)}</h3>{h["icon"]("arrow")}</a>' for u, l in page["related"])
    page_notes = "".join(comment(n) for n in [page.get("page_unv", "")] if n) + (f"<!-- NOTE: {page['h1_note']} -->" if page.get("h1_note") else "")
    hreflang = "".join(f'<link rel="alternate" hreflang="{c}" href="{u}">' for c, u in h.get("hreflang", []))
    header = h["header"](page["active"], "en", "/")
    # The header store buttons belong to this page's campaign too.
    header = re.sub(r'href="https://apps\.apple\.com/[^"]*"', f'href="{link}" data-keep-ct', header)
    article = ""
    if h.get("article"):
        article = (f'<section class="lp-article" aria-labelledby="lp-article-h"><div class="wrap"><h2 class="lp-article-h" id="lp-article-h">'
                   f'{escape(page["article_h"])}</h2></div>{h["article"]}</section>')
    og = "https://tryfeedflow.app" + ((hero_img + "-720.webp") if hero_img else "/og.png")
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="apple-itunes-app" content="app-id=6782075454">
<title>{escape(page['title'])}</title><meta name="description" content="{escape(page['description'], quote=True)}"><meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#2F7886">
<link rel="canonical" href="{url}">{hreflang}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&amp;display=swap"><link rel="stylesheet" href="/site.css">
{h["head_scripts"]}
<link rel="icon" href="{h["favicon"]}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{escape(page['title'], quote=True)}"><meta property="og:description" content="{escape(page['description'], quote=True)}"><meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{h["schema"](schema_page)}</script></head><body><a class="skip-link" href="#main">{t['skip']}</a>{header}
{page_notes}<main id="main"><section class="content-hero lp-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="{t.get('breadcrumb', 'Breadcrumb')}"><a href="/">Feed Flow</a><span>/</span><span>{escape(page['eyebrow'])}</span></nav><p class="eyebrow">{escape(page['eyebrow'])}</p><h1>{escape(page['h1'])}</h1><p class="intro">{escape(page['hero'])}</p><div class="hero-cta">{btn()}</div><p class="meta">{t["meta"]}</p></div></section>
<section class="lp-shots" aria-label="Feed Flow! screens"><div class="wrap"><ul class="lp-shot-row">{shots}</ul></div></section>
<section class="lp-benefits"><div class="wrap"><div class="lp-benefit-grid">{benefits}</div></div></section>
<section class="lp-faq"><div class="wrap"><h2>{t['faq']}</h2><div class="faq-list">{faqs}</div></div></section>
{article}
<section class="related-section related-compact lp-related"><div class="wrap"><h2>{t['more']}</h2><div class="resource-grid">{related}</div></div></section>
<section class="cta"><div class="wrap"><div class="cta-banner"><p class="lead">{t['lead']}</p>{btn()}</div></div></section></main>{h["footer"]("en", None)}<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token":"066ad3912fc4436c8f31f2f912b89230"}}'></script></body></html>'''


def build(helpers, existing):
    """Write every landing page. existing: slug -> the generated page dict (for hreflang), if there is one."""
    data = json.loads((ROOT / "content" / "landing-pages.json").read_text(encoding="utf-8"))
    ref = (ROOT / "baby-report.html").read_text(encoding="utf-8")  # a freshly generated page: reuse its head script line and favicon
    head_scripts = re.search(r"<script defer data-domain=.*", ref).group(0)
    favicon = re.search(r'<link rel="icon" href="([^"]*)">', ref).group(1)
    helpers = dict(helpers, ppid=data.get("ppid", {}), head_scripts=head_scripts, favicon=favicon)
    written = []
    moved_to = {new: old for old, new in EN_MOVED.items()}
    for page in data["pages"]:
        slug = page["slug"]
        # A new page that takes over a moved English page also takes over its language versions (hreflang).
        old = existing.get(slug) or existing.get(moved_to.get(slug, ""), {})
        out = ROOT / (slug + ".html")
        article = article_from(out.read_text(encoding="utf-8"), slug) if slug in existing and page.get("article_h") else ""
        out.write_text(render(page, dict(helpers, hreflang=old.get("hreflang", []), article=article)), encoding="utf-8")
        written.append(page["slug"])
        print(f"Built landing {out.name}")
    # New slugs need sitemap and llms.txt lines (sync_article_discovery leaves unknown lines alone).
    sitemap = ROOT / "sitemap.xml"
    text = sitemap.read_text(encoding="utf-8")
    for p in data["pages"]:
        loc = f"<loc>https://tryfeedflow.app/{p['slug']}</loc>"
        if loc not in text:
            anchor = "<loc>https://tryfeedflow.app/formula-feeding</loc>"
            line = f"  <url>{loc}<lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n"
            at = text.find(anchor)
            at = text.rfind("\n", 0, at) + 1 if at != -1 else text.rfind("</urlset>")
            text = text[:at] + line + text[at:]
    for old_slug in EN_MOVED:  # a moved page is a redirect now: not in the sitemap
        text = re.sub(rf"  <url><loc>https://tryfeedflow\.app/{re.escape(old_slug)}</loc>.*\n", "", text)
    sitemap.write_text(text, encoding="utf-8")
    llms = ROOT / "llms.txt"
    lines = llms.read_text(encoding="utf-8").split("\n")
    for p in data["pages"]:
        if not any(l.endswith(f"tryfeedflow.app/{p['slug']}") for l in lines):
            at = next(i for i, l in enumerate(lines) if l.startswith("- Formula feeding and brands:")) + 1
            lines.insert(at, f"- {p['title'].rsplit(' | ', 1)[0]}: https://tryfeedflow.app/{p['slug']}")
    lines = [l for l in lines if not any(l.endswith(f"tryfeedflow.app/{old_slug}") for old_slug in EN_MOVED)]
    llms.write_text("\n".join(lines), encoding="utf-8")
    return written
