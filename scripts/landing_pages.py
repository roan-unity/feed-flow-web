"""Landing pages, one per App Store custom product page (RELEASE_STRATEGY section 10.3). English, and Spanish and French
(i.translations: the "landing" table of content/i18n/<lang>.json, keyed by the English slug, see TRANSLATING.md).

Data: content/landing-pages.json. Template: render() below. build-content.py calls build() after the normal pages are
written; a landing page replaces the generated page of the same slug (its translated twins and hreflang links are kept).

Each page's App Store link carries ct=<slug> and an (empty until it exists) ppid. The link carries data-keep-ct so that
analytics.js does not overwrite the page's own campaign token at click time.
"""
import json
import os
import re
import sys
from html import escape
from pathlib import Path

import i18n
import lang_config
from lang_pages import EN_MOVED

ROOT = Path(__file__).resolve().parents[1]
STORE_BASE = "https://apps.apple.com/app/apple-store/id6782075454?pt=126898045"
DATE = "2026-12-31"


US_SPELLING = {"programme": "program"}  # the only UK spelling left in the six restored articles (checked 2026-12-25)


# US wording for the restored articles (round 3): the English source text in build-content.py stays as it is, so the
# translation hashes built on it do not change. Each (old, new) must be found, or the build stops.
ARTICLE_EDITS = {
    "formula-feeding": [
        ("so you do not need to unlock the phone and search through an app at 3am.",
         "so you can check the time left without unlocking the phone or opening the app."),
        # Round 4: only what a frame or the fact check supports; US words.
        ("<ul><li>Record prepared and consumed amounts in <strong>ml or oz</strong>.</li><li>See formula and expressed-milk bottles alongside nursing and pumping.</li><li>Keep a history of the formula or brand used and your baby's response.</li><li>Once you have logged at least five bottles on at least three days, Feed Flow offers the amounts you usually pour as one-tap buttons. You can turn this off in Settings.</li></ul>",
         "<p>Log what you made and what your baby took, in ounces. Formula and pumped milk bottles sit next to nursing and pumping, and the formula you picked is named on each bottle. The slider moves in tidy steps, and one tap sets your baby's usual amount.</p>"),
        ("<h2>A bottle countdown that stays on your lock screen</h2>", "<h2>A bottle countdown on your Lock Screen</h2>"),
        ("The remaining time stays visible on your iPhone lock screen,", "The time left stays on your iPhone Lock Screen,"),
        ("Set and interpret timers using the formula label and guidance from your local health authority.",
         "Set the window by the formula label and your pediatrician."),
    ],
}

# Whole article sections cut on a landing page (round 4: promises no frame shows; they belong on their own pages). The cut
# section's guide links move to the section named after the arrow, so no guide loses its link.
ARTICLE_CUT_SECTIONS = {"formula-feeding": (["brands", "planning"], "countdown")}


def store_link(slug, ppid=""):
    # ppid is added only once Apple has assigned the custom product page id; the link works without it.
    return f"{STORE_BASE}&ct={slug}&mt=8" + (f"&ppid={ppid}" if ppid else "")


def comment(text):
    # Working notes (the 'unv' fields in the data) never ship: the public HTML carries no comments (round 17 claims review).
    return ""


def img_tag(base, alt, first, h=780, bg=""):
    """Every frame sits in the same phone-shaped box (360:780), so a row never goes ragged. A shorter image is aligned to
    the bottom of the box and fades in at its top over the box colour (bg, sampled from the image's top edge)."""
    prio = 'fetchpriority="high"' if first else 'loading="lazy"'
    short = h < 780
    box = f' lp-frame-short" style="background:{bg}' if short and bg else (" lp-frame-short" if short else "")
    return (f'<div class="lp-frame{box}"><img src="{base}-360.webp" srcset="{base}-360.webp 1x, {base}-720.webp 2x" width="360" height="{h}" '
            f'{prio} decoding="async" alt="{escape(alt, quote=True)}"></div>')


def frame_exists(frame):
    return bool(frame.get("img")) and (ROOT / (frame["img"].lstrip("/") + "-360.webp")).exists()


def note_comment(text):
    return ""


def shot(i, frame):
    note = comment(frame["unv"]) if frame.get("unv") else ""
    note += note_comment(frame["note"]) if frame.get("note") else ""
    media = img_tag(frame["img"], frame["alt"], i == 0, frame.get("h", 780), frame.get("bg", ""))
    return f'<li>{note}<figure class="lp-shot">{media}<figcaption>{escape(frame["caption"])}</figcaption></figure></li>'


def shot_row(page):
    """The frames whose files exist, in data order. A slot whose file is not there yet stays in the data and is left out
    of the page (no "coming soon" card); it appears on the next build once the file is in screens/landing/."""
    shown = [f for f in page["heroes"] if frame_exists(f)]
    owed = "".join(note_comment(f"OWED SCREENSHOT, slot left out until the file exists: {f.get('img') or '(no path)'}-360.webp and -720.webp. "
                                f"App screen and state: {f.get('frame', f['alt'])}") for f in page["heroes"] if not frame_exists(f))
    items = "".join(shot(i, f) for i, f in enumerate(shown))
    dots = '<span class="on"></span>' + "<span></span>" * (len(shown) - 1)
    return (f'{owed}<ul class="lp-shot-row lp-n{len(shown)}">{items}</ul>'
            f'<div class="lp-dots" aria-hidden="true">{dots}</div>'), shown


# Moves the dot under the frame row as the parent swipes (phone widths only; the dots are hidden on wide screens).
DOTS_JS = ("<script>document.querySelectorAll('.lp-shot-row').forEach(function(r){var d=r.parentNode.querySelectorAll('.lp-dots span');"
           "if(!d.length)return;r.addEventListener('scroll',function(){var w=r.scrollWidth-r.clientWidth,n=d.length,"
           "k=w>0?Math.round(r.scrollLeft/w*(n-1)):0;d.forEach(function(s,i){s.className=i===k?'on':''})},{passive:true})});</script>")


# Edits applied to every restored article.
ARTICLE_EDITS_ALL = []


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
    if slug in ARTICLE_CUT_SECTIONS:
        cut, keep = ARTICLE_CUT_SECTIONS[slug]
        links = ""
        for sid in cut:
            m = re.search(rf'<section id="{sid}">.*?</section>\n?', layout, flags=re.S)
            if not m:
                raise SystemExit(f"landing {slug}: section to cut not found: {sid}")
            links += "".join("<br>" + l for l in re.findall(r'<a class="text-link".*?</a>', m.group(0), flags=re.S))
            layout = layout[:m.start()] + layout[m.end():]
        m = re.search(rf'(<section id="{keep}">.*?)(</section>)', layout, flags=re.S)
        layout = layout[:m.end(1)] + links + layout[m.end(1):]
    for old, new in ARTICLE_EDITS_ALL + ARTICLE_EDITS.get(slug, []):
        if old not in layout:
            raise SystemExit(f"landing {slug}: article edit not found: {old[:50]}")
        layout = layout.replace(old, new)
    return layout


def short_article(art, arrow, related_info="Related information"):
    """Round 7 (review item 7, long tails): on the health-type pages the long article is replaced by ONE short section
    (at most 150 words, written in content/landing-pages.json) and the one disclaimer card."""
    d = art["disclaimer"]
    body = art["html"].replace(" ARROW", " " + arrow)
    h2 = f'<h2>{escape(art["h"])}</h2>' if art.get("h") else ""  # none when the band heading above already says it
    return (f'<div class="wrap content-layout"><article class="article-body"><section>{h2}{body}</section></article>'
            f'<aside class="article-aside" aria-label="{escape(related_info)}"><div class="aside-card"><h2>{escape(d["h"])}</h2><p>{escape(d["p"])}</p></div></aside></div>')


def with_article_cta(layout, button):
    """One download button after the first section of the long article."""
    first = layout.find("</section>", layout.find('<article class="article-body">'))
    if first == -1:
        raise SystemExit("landing: article has no first section")
    at = first + len("</section>")
    return layout[:at] + f'<div class="lp-article-cta">{button}</div>' + layout[at:]


STYLE = ("<style>.lp-shot-row.lp-n4{grid-template-columns:repeat(4,minmax(0,1fr));max-width:1100px}"
         ".lp-related .resource-grid.lp-r4{grid-template-columns:repeat(4,minmax(0,1fr))}"
         ".lp-family{padding:0 0 56px}.lp-family figure{margin:0 auto;max-width:420px}"
         ".lp-family figcaption{margin-top:10px;text-align:center;font-size:13px;line-height:1.4;color:var(--ink-2)}.lp-family img{display:block;width:100%;height:auto;border-radius:28px;border:1px solid var(--border);box-shadow:var(--shadow-lg)}"
         "@media(max-width:760px){.lp-related .resource-grid.lp-r4{grid-template-columns:1fr}.lp-family figure{max-width:320px}}</style>")


STYLE_SLIDES = ("<style>.lp-shot-row.lp-n8{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;max-width:1100px;padding:4px 4px 16px;scrollbar-width:thin}"
                ".lp-shot-row.lp-n8>li{flex:0 0 250px;scroll-snap-align:start}@media(max-width:760px){.lp-shot-row.lp-n8{padding:4px 20px 10px;margin-inline:-20px}.lp-shot-row.lp-n8>li{flex:0 0 62%}}")


def slide_row(slides):
    """The composed store slides of one page and language (content/landing-pages.json, "slides"); the slides carry their own captions."""
    items = "".join(
        f'<li><figure class="lp-shot"><div class="lp-frame"><img src="{f["img"]}-430.webp" srcset="{f["img"]}-430.webp 430w, {f["img"]}-860.webp 860w" '
        f'sizes="(max-width: 760px) 62vw, 250px" width="430" height="932" {"fetchpriority=\"high\"" if i == 0 else "loading=\"lazy\""} decoding="async" '
        f'alt="{escape(f["alt"], quote=True)}"></div></figure></li>' for i, f in enumerate(slides["frames"]))
    dots = '<span class="on"></span>' + "<span></span>" * (len(slides["frames"]) - 1)
    return f'<ul class="lp-shot-row lp-n{len(slides["frames"])}">{items}</ul><div class="lp-dots" aria-hidden="true">{dots}</div>'


# Share pictures made from the localized store slide 01 (top crop), where the shared card names an organisation.
SHARE = {
    ("de", "growth-development"): ("/screens/landing/p4-1690-de/og-growth.jpg",
        "Bild zum Baby-Wachstumstracker: „Jedes Gewicht auf der Wachstumskurve“"),
    ("fr", "growth-development"): ("/screens/landing/p4-1690-fr/og-growth.jpg",
        "Image du suivi de croissance : « Chaque pesée sur la courbe de croissance »"),
    ("pt", "growth-development"): ("/screens/landing/p4-1690-pt/og-growth.jpg",
        "Imagem do registro de crescimento: “Cada pesagem na curva de crescimento”"),
}


def add_slides(html, page, url):
    """A feature page built by build-content.render() takes its composed store slides (content/landing-pages.json,
    "engine_slides"): the slide row replaces the single app frame, the social card and structured data follow."""
    slides = _landing_data().get("engine_slides", {}).get(page["slug"])
    if not slides:
        return html
    html, n = re.subn(r'<figure class="shot">.*?</figure>', "", html, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"slides {page['slug']}: no app frame to replace")
    og = "https://tryfeedflow.app" + slides["og"]
    html = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + og, html)
    html = re.sub(r'(<meta (?:property="og:image:alt"|name="twitter:image:alt") content=")[^"]*', lambda m: m.group(1) + escape(slides["og_alt"], quote=True), html)
    html = re.sub(r'(<meta property="og:image:height" content=")\d+', r"\g<1>630", html)
    node = app_node(page, url, slides["frames"], size=("-860.webp", 860, 1864))

    def with_app(m):
        graph = json.loads(m.group(1))
        graph["@graph"].append(node)
        return '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    html = re.sub(r'<script type="application/ld\+json">(.*?)</script>', with_app, html, count=1, flags=re.S)
    html = html.replace("</head>", STYLE.replace("<style>", STYLE_SLIDES) + "<style>.content-hero-grid{grid-template-columns:1fr}</style></head>", 1)
    row = f'<section class="lp-shots" aria-label="Feed Flow! screens"><div class="wrap">{slide_row(slides)}</div></section>\n'
    html = html.replace('<div class="wrap content-layout">', row + '<div class="wrap content-layout">', 1)
    return html.replace("</body>", DOTS_JS + "</body>", 1)


def langs_of(lang, data):
    """The landing pages that exist in one language: all of them, or those whose "extra_langs" names it."""
    return [p for p in data["pages"] if lang in i18n.LANDING_LANGS or lang in p.get("extra_langs", [])]


def family_section(slug, alt=None, caption="Illustrative image"):
    """One generated family photo above the closing call to action. Alt text says what it shows and nothing else."""
    fam = json.loads((ROOT / "content" / "landing-images.json").read_text(encoding="utf-8"))["family"].get(slug)
    if not fam or not (ROOT / "screens" / "landing" / (fam["asset"] + "-480.webp")).exists():
        return ""
    base = "/screens/landing/" + fam["asset"]
    return (f'<section class="lp-family"><div class="wrap"><figure><img src="{base}-480.webp" srcset="{base}-480.webp 1x, {base}-960.webp 2x" '
            f'width="480" height="640" loading="lazy" decoding="async" alt="{escape(alt or fam["alt"], quote=True)}"><figcaption>{escape(caption)}</figcaption></figure></div></section>')


def app_node(page, url, shown, lang="en", offer="Free to download. Logging feeds, sleep and diapers is free. Optional purchases are available in the App Store.", size=("-720.webp", 720, 1565)):
    """The page's SoftwareApplication, copied from the home page's node (same offer wording), without a rating: a count
    that ages is not stated on these pages. Screenshots are this page's own frames."""
    return {"@type": "SoftwareApplication", "@id": "https://tryfeedflow.app/#app", "name": "Feed Flow! Baby Tracker", "operatingSystem": "iOS 18.0+",
            "applicationCategory": "HealthApplication", "applicationSubCategory": "Baby & Parenting",
            "installUrl": "https://apps.apple.com/app/id6782075454", "downloadUrl": "https://apps.apple.com/app/id6782075454",
            "inLanguage": lang,
            "author": {"@id": "https://tryfeedflow.app/#org"}, "publisher": {"@id": "https://tryfeedflow.app/#org"},
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock",
                       "description": offer},
            "screenshot": [{"@type": "ImageObject", "contentUrl": "https://tryfeedflow.app" + f["img"] + size[0], "caption": f["alt"],
                            "width": size[1], "height": size[2]} for f in shown]}


# The topic on the questions page that belongs to each English landing page.
QA_TOPIC = {"formula-feeding": "#feeding", "nursing-tracker": "#feeding", "pumping-tracker": "#feeding", "solids-allergens": "#solids", "sleep-tracker": "#sleep-diapers", "diaper-tracker": "#sleep-diapers",
            "growth-development": "#growth-health", "baby-health": "#growth-health", "newborn-tracker": "#newborn-family", "share-feeding-log": "#newborn-family", "baby-report": "#report"}


def render(page, h, lang="en", ui=None):
    """h: helpers from build-content.py (header, footer, icon, L, schema, twins/hreflang of the existing page).
    lang: "en", or a language of i18n.LANDING_LANGS (page then comes from localize(); ui = that language's landing_ui strings)."""
    t = h["L"][lang]
    ui = ui or {"screens": "Feed Flow! screens", "illustrative": "Illustrative image", "og_alt": "{h1}: Feed Flow! screens on iPhone", "offer": None, "home": "/", "name": "Feed Flow"}
    slug = page["slug"]
    en_slug = page.get("en_slug", slug)
    url = "https://tryfeedflow.app/" + slug
    link = store_link((en_slug + ui.get("ct_suffix", "")) if lang == "en" else f"{en_slug}-{lang}", h["ppid"].get(en_slug, ""))
    btn = lambda: f'<a class="btn btn-primary" href="{link}" data-keep-ct>{h["icon"]("apple", "apple")}{t["download"]}</a>'
    shots, shown = shot_row(page)
    slides = page.get("slides", {}).get(lang)
    style = STYLE
    if slides:
        shots, style = slide_row(slides), STYLE.replace("<style>", STYLE_SLIDES)
    hero_img = shown[0]["img"] if shown else None
    crumb = page.get("crumb", page["eyebrow"])
    schema_page = {"slug": slug, "title": page["title"], "description": page["description"], "image": (hero_img + "-720.webp") if hero_img else "/og.png",
                   "eyebrow": crumb, "faqs": [(f["q"], f["a"]) for f in page["faqs"]], "related": page["related"], "date": DATE}
    if ui.get("html_lang"):  # the British twins (scripts/landing_uk.py)
        schema_page["lang"] = ui["html_lang"]
    if lang != "en":
        schema_page.update(lang=lang, ui=lang, lang_page=lang, translation_of=en_slug)
    if slides:
        schema_page["image"] = page["slides"][lang]["frames"][0]["img"] + "-860.webp"
    graph = json.loads(h["schema"](schema_page))
    extra = {"offer": ui["offer"]} if ui["offer"] else {}
    if slides and lang == "en":  # the structured data shows the same pictures as the page
        shown, extra["size"] = slides["frames"], ("-860.webp", 860, 1864)
    graph["@graph"].append(app_node(page, url, shown, ui.get("html_lang", lang), **extra))
    schema_json = json.dumps(graph, ensure_ascii=False).replace("</", "<\\/")
    has_og = (ROOT / "screens" / "landing" / f"og-{en_slug}.jpg").exists()
    og_img = f"https://tryfeedflow.app/screens/landing/og-{en_slug}.jpg" if has_og else "https://tryfeedflow.app/og.png"
    og_alt = escape(ui["og_alt"].format(h1=page["h1"]), quote=True)
    share = SHARE.get((lang, en_slug))
    if share:
        og_img, og_alt = "https://tryfeedflow.app" + share[0], escape(share[1], quote=True)
    if slides:
        og_img, og_alt = "https://tryfeedflow.app" + slides["og"], escape(slides["og_alt"], quote=True)
    benefits = "".join(
        f'<div class="lp-benefit">{comment(b["unv"]) if b.get("unv") else ""}<span class="lp-num" aria-hidden="true">{i + 1}</span><h2>{escape(b["h"])}</h2><p>{escape(b["p"])}</p></div>'
        for i, b in enumerate(page["benefits"] + (page.get("en_benefits", []) if lang == "en" else [])))
    if lang == "en" and len(page["benefits"]) + len(page.get("en_benefits", [])) == 4:  # two by two instead of three and one
        style += "<style>@media(min-width:761px){.lp-benefit-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}</style>"
    faqs = "".join(f'<details>{comment(f["unv"]) if f.get("unv") else ""}<summary>{escape(f["q"])}</summary><div>{escape(f["a"])}</div></details>' for f in page["faqs"])
    related = "".join(f'<a class="resource-card" href="{u}"><span class="tag">{t["explore"]}</span><h3>{escape(l)}</h3>{h["icon"]("arrow")}</a>' for u, l in ([r for r in page["related"] if lang != "en" or r[0] not in page.get("en_related_drop", [])] + (page.get("en_related", []) if lang == "en" else [])))
    cards = related.count('class="resource-card"') if lang == "en" else 4 * (len(page["related"]) == 4)
    # English: every question block ends with the way to the questions page, at the matching topic where there is one.
    more_questions = f'<p style="margin-top:20px"><a class="text-link" href="/questions{QA_TOPIC.get(en_slug, "")}">More questions and answers {h["icon"]("arrow")}</a></p>' if lang == "en" else ""
    page_notes = "".join(comment(n) for n in [page.get("page_unv", "")] if n) + ""
    hreflang = "".join(f'<link rel="alternate" hreflang="{c}" href="{u}">' for c, u in h.get("hreflang", []))
    # English has its own Sleep and Diapers menu items; other languages keep the key in the content file.
    active = {"sleep-tracker": "sleep", "diaper-tracker": "diapers"}.get(en_slug, page["active"]) if lang == "en" else page["active"]
    header = h["header"](active, lang, "/" + en_slug if lang != "en" else "/")
    # The header store buttons belong to this page's campaign too.
    header = re.sub(r'href="https://apps\.apple\.com/[^"]*"', f'href="{link}" data-keep-ct', header)
    article = ""
    if page.get("article"):
        arrow = '<svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg>'
        article = (f'<section class="lp-article" aria-labelledby="lp-article-h"><div class="wrap"><h2 class="lp-article-h" id="lp-article-h">'
                   f'{escape(page["article_h"])}</h2></div>{short_article(page["article"], arrow, t.get("related_info", "Related information"))}</section>')
    elif h.get("article"):
        article = (f'<section class="lp-article" aria-labelledby="lp-article-h"><div class="wrap"><h2 class="lp-article-h" id="lp-article-h">'
                   f'{escape(page["article_h"])}</h2></div>{with_article_cta(h["article"], btn())}</section>')
    og = "https://tryfeedflow.app" + ((hero_img + "-720.webp") if hero_img else "/og.png")
    return f'''<!DOCTYPE html>
<html lang="{ui.get("html_lang") or (lang_config.get(lang)['html'] if lang != 'en' else 'en')}" data-theme="light"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="apple-itunes-app" content="app-id=6782075454">
<title>{escape(page['title'])}</title><meta name="description" content="{escape(page['description'], quote=True)}"><meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#2F7886">
<link rel="canonical" href="{url}">{hreflang}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&amp;display=swap"><link rel="stylesheet" href="/site.css">
{h["head_scripts"]}
<link rel="icon" href="{h["favicon"]}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Feed Flow!"><meta property="og:locale" content="{ui.get("locale", t["locale"])}"><meta property="og:url" content="{url}"><meta property="og:title" content="{escape(page['title'], quote=True)}"><meta property="og:description" content="{escape(page['description'], quote=True)}"><meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(page['title'], quote=True)}"><meta name="twitter:description" content="{escape(page['description'], quote=True)}"><meta name="twitter:image" content="{og_img}"><meta name="twitter:image:alt" content="{og_alt}">{style}
<script type="application/ld+json">{schema_json}</script></head><body class="lp-page"><a class="skip-link" href="#main">{t['skip']}</a>{header}
{page_notes}<main id="main"><section class="content-hero lp-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="{t.get('breadcrumb', 'Breadcrumb')}"><a href="{ui["home"]}">{ui["name"]}</a><span>/</span><span>{escape(crumb)}</span></nav><p class="eyebrow">{escape(page['eyebrow'])}</p><h1>{escape(page['h1'])}</h1><p class="intro">{escape(page['hero'])}</p><div class="hero-cta">{btn()}</div><p class="meta">{t["meta"]}</p></div></section>
<section class="lp-shots" aria-label="{escape(ui["screens"], quote=True)}"><div class="wrap">{shots}</div></section>
<section class="lp-benefits"><div class="wrap"><div class="lp-benefit-grid">{benefits}</div></div></section>
<section class="lp-faq"><div class="wrap"><h2>{escape(page.get('faq_h', t['faq']))}</h2><div class="faq-list">{faqs}</div>{more_questions}</div></section>
{article}
<section class="related-section related-compact lp-related"><div class="wrap"><h2>{t['more']}</h2><div class="resource-grid{' lp-r4' if cards and cards % 4 == 0 else ''}">{related}</div></div></section>
{family_section(en_slug, page.get("family_alt"), ui["illustrative"])}<section class="cta"><div class="wrap"><div class="cta-banner"><p class="lead">{t['lead']}</p>{btn()}</div></div></section></main>{h["footer"](lang, h.get("twins"))}<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token":"066ad3912fc4436c8f31f2f912b89230"}}'></script>{DOTS_JS}</body></html>'''


def localize(page, lang, tr, link_map):
    """The English landing page dict with every visible text replaced by the translation tr (content/i18n/<lang>.json, "landing").
    Structure, frames, order and counts come from the English page; a translation that does not match it stops the build."""
    slug = page["slug"]

    def same(kind, a, b):
        if len(a) != len(b) and not (kind == "questions" and os.environ.get("FF_I18N_ALLOW_STALE")):
            sys.exit(f"landing[{lang}] {slug}: {len(b)} {kind} in the translation, {len(a)} in English")

    p = dict(page, slug=tr["slug"], en_slug=slug, family_alt=tr["family_alt"])
    for key in ("eyebrow", "title", "description", "h1", "hero", "crumb", "faq_h"):
        p[key] = tr[key]
    if page.get("article_h"):
        p["article_h"] = tr["article_h"]
    same("frames", page["heroes"], tr["heroes"])
    p["heroes"] = [dict(f, caption=t["caption"], alt=t["alt"]) for f, t in zip(page["heroes"], tr["heroes"])]
    same("benefits", page["benefits"], tr["benefits"])
    p["benefits"] = [{"h": t["h"], "p": t["p"]} for t in tr["benefits"]]
    same("questions", page["faqs"], tr["faqs"])
    p["faqs"] = [{"q": t["q"], "a": t["a"]} for t in tr["faqs"]]
    links = [u for u, _ in page["related"]]
    if set(tr["related"]) != set(links):
        sys.exit(f"landing[{lang}] {slug}: related links differ from English: {sorted(set(tr['related']) ^ set(links))}")
    p["related"] = [[link_map(u), tr["related"][u]] for u in links]
    if page.get("article"):
        art = tr["article"]
        html = re.sub(r'href="(/[^"#]*)"', lambda m: f'href="{link_map(m.group(1))}"', art["html"])
        p["article"] = {"h": art["h"], "html": html, "disclaimer": art["disclaimer"]}
    p["queries"] = tr["queries"]
    return p


def _landing_data():
    return json.loads((ROOT / "content" / "landing-pages.json").read_text(encoding="utf-8"))


def extend_lang(lang, pages):
    """Called by build-content.py right after lang_pages.build(): the language's engine pages take the landing titles (so the home grid,
    sitemap, llms.txt and the content map carry them), and a landing page that has no engine page (the pumping page) gets one
    that is only listed, never rendered by the engine (landing_only). Returns {translated slug: queries}."""
    wanted = langs_of(lang, _landing_data())
    if not wanted:
        return {}
    table = i18n.load(lang).get("landing", {})
    conf = lang_config.get(lang)
    moved_to = {new: old for old, new in EN_MOVED.items()}
    by_en = {p["translation_of"]: p for p in pages}
    queries = {}
    for en in wanted:
        slug = en["slug"]
        tr = table.get(slug)
        if tr is None:
            continue  # reported as MISSING by i18n.check
        entry = by_en.get(moved_to.get(slug, slug))
        if entry is None:
            entry = {"slug": tr["slug"], "file": tr["slug"] + ".html", "lang": conf["html"], "ui": conf["ui"], "lang_page": lang, "active": en["active"],
                     "translation_of": slug, "image": en["heroes"][0]["img"] + "-720.webp", "srcset": "", "width": 720, "height": 1565, "alt": tr["heroes"][0]["alt"],
                     "body": "", "faqs": [], "related": [(u, l) for u, l in tr["related"].items()], "landing_only": True}
            pages.append(entry)
        entry.update(date=DATE, title=tr["title"], description=tr["description"], eyebrow=tr["eyebrow"], h1=tr["h1"], intro=tr["hero"])
        queries[entry["slug"]] = tr["queries"]
    return queries


def link_newborn():
    """The newborn page is reached from the guides index and the nursing, diaper and sharing pages of its own language."""
    data = _landing_data()
    newborn = next(p for p in data["pages"] if p["slug"] == "newborn-tracker")
    gb = {p["en_slug"]: p for p in json.loads((ROOT / "content" / "landing-pages-en-gb.json").read_text(encoding="utf-8"))["pages"]}
    groups = [(["resources", "nursing-tracker", "diaper-tracker", "share-feeding-log"], "newborn-tracker", newborn["crumb"], "Explore", newborn["crumb"]),
              ([gb["nursing-tracker"]["slug"], gb["diaper-tracker"]["slug"], "uk/share-feeding-log"], gb["newborn-tracker"]["slug"], gb["newborn-tracker"]["crumb"], "Explore", gb["newborn-tracker"]["crumb"])]
    for lang in newborn["extra_langs"] + list(i18n.LANDING_LANGS):
        table = i18n.load(lang)
        slugs = {k: v["slug"] for k, v in table["pages"].items()}
        page = table["landing"]["newborn-tracker"]
        groups.append(([lang_config.get(lang)["guides"]["slug"], slugs["breastfeeding-pumping"], slugs["diaper-tracker"], slugs["share-feeding-log"]],
                       page["slug"], page["crumb"], None, page["title"].rsplit(" | ", 1)[0]))
    for sources, target, label, tag, headline in groups:
        for source in sources:
            path = ROOT / (source + ".html")
            text = path.read_text(encoding="utf-8")
            if f'class="resource-card" href="/{target}"' in text:
                continue
            found = re.search(r'<span class="tag">([^<]*)</span>', text[text.find('class="related-section'):]) if 'class="related-section' in text else None
            card = (f'<a class="resource-card" href="/{target}"><span class="tag">{tag or (found.group(1) if found else escape(label))}</span><h3>{escape(label if tag or found else headline)}</h3>'
                    '<svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a>')
            at = text.find('class="related-section')
            at = text.find('<div class="resource-grid', at if at != -1 else text.find("<main"))
            if at == -1:
                sys.exit(f"newborn link: no card grid on {source}")
            at = text.index(">", at) + 1
            text = text[:at] + card + text[at:]
            if source in ("nursing-tracker", "diaper-tracker") or "lp-page" in text:
                text = text.replace('<div class="resource-grid">' + card, '<div class="resource-grid lp-r4">' + card)
            if "lp-page" in text and re.match(r'<!DOCTYPE html>\s*<html lang="en', text):  # four in a row only when the rows come out even
                at = text.find('<div class="resource-grid')
                cards = text.count('class="resource-card"', at)
                text = text[:at] + re.sub(r'^<div class="resource-grid[^"]*">', f'<div class="resource-grid{" lp-r4" if cards % 4 == 0 else ""}">', text[at:])
            path.write_text(text, encoding="utf-8")


def build(helpers, existing, lang_builds=None):
    """Write every landing page. existing: slug -> the generated page dict (for hreflang), if there is one.
    lang_builds: language -> its engine pages (build-content.LANG_BUILDS), for the translated landing pages."""
    data = _landing_data()
    ref = (ROOT / "baby-report.html").read_text(encoding="utf-8")  # a freshly generated page: reuse its head script line and favicon
    head_scripts = re.search(r"<script defer data-domain=.*", ref).group(0)
    favicon = re.search(r'<link rel="icon" href="([^"]*)">', ref).group(1)
    helpers = dict(helpers, ppid=data.get("ppid", {}), head_scripts=head_scripts, favicon=favicon)
    import landing_uk
    written = []
    us_hreflang, us_twins = {}, {}
    lang_builds = lang_builds or {}
    moved_to = {new: old for old, new in EN_MOVED.items()}
    for page in data["pages"]:
        slug = page["slug"]
        # A new page that takes over a moved English page also takes over its language versions (hreflang).
        old = existing.get(slug) or existing.get(moved_to.get(slug, ""), {})
        hreflang = old.get("hreflang") or next((q["hreflang"] for pages in lang_builds.values() for q in pages
                                                if q.get("translation_of") == slug and q.get("hreflang")), [])
        out = ROOT / (slug + ".html")
        us_hreflang[slug], us_twins[slug] = hreflang, old.get("twins")
        article = article_from(out.read_text(encoding="utf-8"), slug) if slug in existing and page.get("article_h") and not page.get("article") else ""
        out.write_text(render(page, dict(helpers, hreflang=hreflang, article=article, twins=landing_uk._twins("/" + slug, hreflang, old.get("twins")))), encoding="utf-8")
        written.append(page["slug"])
        print(f"Built landing {out.name}")
    # Feature pages first built by the normal build, redrawn in English with the landing design (same slides as the store).
    for slug, page in data.get("engine_redesign", {}).items():
        page = dict(page, slides={"en": data["engine_slides"][slug]})
        old = existing[slug]
        us_hreflang[slug], us_twins[slug] = old.get("hreflang", []), old.get("twins")
        (ROOT / (slug + ".html")).write_text(render(page, dict(helpers, hreflang=old.get("hreflang", []), twins=landing_uk._twins("/" + slug, old.get("hreflang", []), old.get("twins")))), encoding="utf-8")
        print(f"Built landing {slug}.html")
    for lang, pages in lang_builds.items():
        wanted = langs_of(lang, data)
        if not wanted:
            continue
        conf = lang_config.get(lang)
        lang_data = i18n.load(lang)
        table, ui = lang_data["landing"], dict(lang_data["landing_ui"], home=conf["home"], name="Feed Flow")
        by_en = {q["translation_of"]: q for q in pages}
        urls = {"/" + q["translation_of"]: "/" + q["slug"] for q in pages}
        urls.update(conf["url_extra"])
        for old_slug, new_slug in EN_MOVED.items():  # a language without the new landing page links its older one
            if "/" + old_slug in urls:
                urls.setdefault("/" + new_slug, urls["/" + old_slug])
        urls.update({"/" + en["slug"]: "/" + table[en["slug"]]["slug"] for en in wanted})

        def link_map(path, urls=urls, lang=lang):
            if path not in urls and path.startswith("/tools/"):
                return path  # a tool page that exists in English only: the translation marks the link text (in English)
            if path not in urls:
                sys.exit(f"landing[{lang}]: no {lang} page for the link {path}")
            return urls[path]
        for en in wanted:
            slug = en["slug"]
            engine = by_en[moved_to.get(slug, slug)]
            tr = table[slug]
            if engine["slug"] != tr["slug"]:
                sys.exit(f"landing[{lang}] {slug}: the slug in content/i18n/{lang}.json ({engine['slug']}) and in its landing entry ({tr['slug']}) differ")
            page = localize(en, lang, tr, link_map)
            out = ROOT / (tr["slug"] + ".html")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render(page, dict(helpers, hreflang=engine.get("hreflang", []), twins=engine.get("twins"), article=""), lang, ui), encoding="utf-8")
            written.append(tr["slug"])
            print(f"Built landing {out.relative_to(ROOT)}")
    written += landing_uk.build(helpers, us_hreflang, us_twins)  # the British twins under /uk/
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
            at = next((i for i, l in enumerate(lines) if l.startswith("- Formula feeding and brands:")), len(lines) - 1) + 1
            lines.insert(at, f"- {p['title'].rsplit(' | ', 1)[0]}: https://tryfeedflow.app/{p['slug']}")
    lines = [l for l in lines if not any(l.endswith(f"tryfeedflow.app/{old_slug}") for old_slug in EN_MOVED)]
    llms.write_text("\n".join(lines), encoding="utf-8")
    return written
