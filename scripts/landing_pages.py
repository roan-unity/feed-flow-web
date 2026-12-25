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
    "formula-feeding": [
        ("so you do not need to unlock the phone and search through an app at 3am.",
         "so you can check the time left without unlocking the phone or opening the app."),
        # Round 4: only what a frame or the fact check supports; US words.
        ("<ul><li>Record prepared and consumed amounts in <strong>ml or oz</strong>.</li><li>See formula and expressed-milk bottles alongside nursing and pumping.</li><li>Keep a history of the formula or brand used and your baby's response.</li><li>After a few bottles, Feed Flow offers the amounts you usually pour as one-tap buttons. You can turn this off in Settings.</li></ul>",
         "<p>Log what you made and what your baby took, in ounces or ml. Formula and pumped milk bottles sit next to nursing and pumping, and the formula you picked is named on each bottle. The slider moves in tidy steps, and one tap sets your baby's usual amount.</p>"),
        ("<h2>A bottle countdown that stays on your lock screen</h2>", "<h2>A bottle countdown on your Lock Screen</h2>"),
        ("The remaining time stays visible on your iPhone lock screen,", "The time left stays on your iPhone Lock Screen,"),
        ("Set and interpret timers using the formula label and guidance from your local health authority.",
         "Set the window by the formula label and your pediatrician."),
    ],
    "growth-development": [
        ("The example above is a real app report: <strong>7.4 kg at the 49th weight percentile</strong> and <strong>66.3 cm at the 50th height percentile</strong>.",
         "As an example, a baby who weighs <strong>16 lb 5 oz</strong> can sit at the 49th weight percentile, and one who measures <strong>26 in</strong> long at the 50th height percentile."),
        ("Log weight, height and head circumference and see them against the WHO band, with the percentile named.",
         "Log weight, height and head circumference. Weight sits on the WHO band with its percentile; height and head on the curve come with Premium."),
        ("Feed Flow compares the measurements with WHO growth references and keeps them beside your child's broader development history.</p><ul><li><strong>Weight-for-age:</strong> follow the recorded weight pattern and percentile.</li><li><strong>Length or height:</strong> keep growth measurements together over time.</li><li><strong>Head circumference:</strong> retain another important check-up measurement in context.</li><li><strong>Growth curves:</strong> explore longer history and trends beyond everyday logging.</li></ul>",
         "Mark each one as taken at home or at the clinic. With Premium, height and head get their own WHO curves, and every weigh-in keeps its percentile.</p>"),
        ("Your health professional may use a different national reference or interpret measurements alongside examination and history.",
         "Your pediatrician may use a different chart, and reads a measurement alongside an exam and your baby's history."),
        ("bring questions to your health nurse or pediatrician.", "bring questions to your pediatrician."),
        ("<p>A Baby Report turns your own logged information into a clear PDF that can be printed or shared before a visit.</p>",
         "<p>With Premium, the Baby Report turns what you logged into a clear PDF to print or share before a visit.</p>"),
        ("Contact your pediatrician or local child health service if you are worried", "Call your pediatrician's office if you are worried"),
    ],
    "sleep-tracker": [
        ("between 19:00 and 06:00", "between 7:00 PM and 6:00 AM"),
        ("Open the log menu on the home screen and choose <strong>Sleep</strong>. It has a fixed place in the top row, next to Diaper and Health.</p>",
         "Open the log menu and choose <strong>Sleep</strong>.</p>"),
        ("<li><strong>Awake</strong> when they wake. The button is also on the Lock Screen and in the Dynamic Island, so you do not have to open the app with a baby on your arm.</li>",
         "<li><strong>Woke up</strong> when they wake. On the Lock Screen the button says <strong>Awake</strong>, so you do not have to open the app with a baby on your arm.</li>"),
        ("<li><strong>A feed and a sleep can run at the same time.</strong> A baby who falls asleep at the breast does not force you to choose.</li>", ""),
        ("Since version 1.68.0 a night does not have to be cut into pieces. Tap <strong>Woke up</strong>",
         "A night does not have to be cut into pieces. In Session mode (Settings, Sleep), tap <strong>Woke up</strong>"),
        # Round 6 fact check against build 393: the "Track falling asleep" switch became Quick / Session; the avatar dims with Zs.
        ("switch on <strong>Track falling asleep</strong> in Settings. Start then begins",
         "choose <strong>Session</strong> under Settings, Sleep (Quick is the default). Start then begins"),
        ("an Awake button, and the baby's avatar dozes.</li>",
         "an Awake button (Woke up in Session mode), and the baby's avatar dims while three small Zs drift off it.</li>"),
        ("The night stays one sleep until you end it,", "The night stays one sleep until you tap <strong>End</strong>,"),
        ('a "Naps and nights" section for the person who follows up your baby.', 'a "Naps and nights" section to bring to your pediatrician.'),
        (" Many parents told us they wanted one app instead of two, and a plain, honest sleep log beside the feeds was the part they were missing.", ""),
    ],
    "solids-allergens": [
        ("<time>Yesterday · 12:10</time>", "<time>Yesterday · 12:10 PM</time>"), ("<time>Today · 08:40</time>", "<time>Today · 8:40 AM</time>"),
        ("The allergen journey gives you an at-a-glance record of introductions across nine major allergen groups. The allergen ring shows how many of nine you have tried. Each allergen opens with its meals, last attempt and reaction flags, so a food tried last week does not disappear into a daily feed list.</p><ul><li>Keep egg, peanut, tree nut, cow's milk, soy, wheat, fish, shellfish and sesame records together.</li><li>See which foods have been tried and which have not.</li><li>Add a reaction marker and your own observation notes.</li><li>Bring the food and reaction timeline to a qualified health professional.</li></ul>",
         "The allergen ring shows how many of the nine major allergens your baby has had: egg, peanut, tree nut, cow's milk, soy, wheat, fish, shellfish and sesame. With Premium, each allergen opens with its meals, when it was last tried and any reaction, so a food from last week does not get lost in the day's feeds.</p>"),
        ("Follow local guidance and individualized advice, especially if", "Follow your pediatrician's advice, especially if"),
        ("contact your pediatrician or local health service.", "contact your pediatrician."),
        (" Guidance for families varies by country and individual circumstance.", ""),
    ],
    "diaper-tracker": [
        ("<h2>Why midwives and lactation consultants ask about diapers</h2>", "<h2>Why wet diapers are the first thing asked about</h2>"),
        ('In the first weeks, midwives and lactation consultants often follow "how is feeding going?" with "how many wet diapers a day?". Professionals we talk with told us the same thing: feeds without diapers is half the picture.',
         'In the first weeks, "how is feeding going?" is often followed by "how many wet diapers a day?". Feeds without diapers are half the picture.'),
        ("and your midwife, health nurse or pediatrician is the one to judge. If you log a pale, white or red stool, or blood, the app shows one calm line that it is worth showing to your doctor or midwife.",
         "and your pediatrician is the one to judge. If you log a pale, white or red poop, blood, or a black poop after the first days, the app shows one calm line saying it is worth showing to your doctor or midwife."),
        ("<li><strong>Baby, Health:</strong> today and the last seven days. The history shows the days as charts,",
         "<li><strong>Baby, Health:</strong> today, and with Premium the last seven days as charts,"),
        ("<li><strong>The report:</strong> a Diapers section,", "<li><strong>The report (Premium):</strong> a Diapers section,"),
        ("on the first page, where a professional looks first.", "on the first page, where your pediatrician looks first."),
    ],
    "baby-health": [
        ("<h2>Medicine records without dosing guesswork</h2>", "<h2>Medicine records: what was given, and when</h2>"),
        ("This is especially useful when caregivers share responsibility or a clinician later asks what happened and when.",
         "It helps when two caregivers share the doses, or when your pediatrician asks what was given and when."),
        ("use your national program and health professional for that guidance.", "your pediatrician is the guide for that."),
        ("and retain both events with their actual times.", "and keep both with their real times."),
        ("<h2>Vitamin D drops and formula-label contributions</h2>", "<h2>Vitamin D from drops and from formula</h2>"),
        ("with a health visitor, pharmacist or pediatrician.", "with your pediatrician or pharmacist."),
        ("<p>Reports include feeding, diapers, sleep, growth, milestones, allergens and reactions.", "<p>The report, part of Premium, includes feeding, diapers, sleep, growth, milestones, allergens, reactions and your flags."),
    ],
}

# Whole article sections cut on a landing page (round 4: promises no frame shows; they belong on their own pages). The cut
# section's guide links move to the section named after the arrow, so no guide loses its link.
ARTICLE_CUT_SECTIONS = {"formula-feeding": (["brands", "planning"], "countdown")}


def store_link(slug, ppid=""):
    # ppid is added only once Apple has assigned the custom product page id; the link works without it.
    return f"{STORE_BASE}&ct={slug}&mt=8" + (f"&ppid={ppid}" if ppid else "")


def comment(text):
    return f"<!-- UNVERIFIED: {text.replace('--', '- -')} -->"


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
    return f"<!-- {text.replace('--', '- -')} -->"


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


# Said once on every restored article (aside box): US words, no midwife or health nurse.
ARTICLE_EDITS_ALL = [("replace your pediatrician, midwife, health nurse or lactation professional.",
                      "replace your pediatrician, nurse or lactation consultant.")]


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


def with_article_cta(layout, button):
    """One download button after the first section of the long article."""
    first = layout.find("</section>", layout.find('<article class="article-body">'))
    if first == -1:
        raise SystemExit("landing: article has no first section")
    at = first + len("</section>")
    return layout[:at] + f'<div class="lp-article-cta">{button}</div>' + layout[at:]


def render(page, h):
    """h: helpers from build-content.py (header, footer, icon, L, schema, twins/hreflang of the existing page)."""
    t = h["L"]["en"]
    slug = page["slug"]
    url = "https://tryfeedflow.app/" + slug
    link = store_link(slug, h["ppid"].get(slug, ""))
    btn = lambda: f'<a class="btn btn-primary" href="{link}" data-keep-ct>{h["icon"]("apple", "apple")}{t["download"]}</a>'
    shots, shown = shot_row(page)
    hero_img = shown[0]["img"] if shown else None
    crumb = page.get("crumb", page["eyebrow"])
    schema_page = {"slug": slug, "title": page["title"], "description": page["description"], "image": (hero_img + "-720.webp") if hero_img else "/og.png",
                   "eyebrow": crumb, "faqs": [(f["q"], f["a"]) for f in page["faqs"]], "related": page["related"], "date": DATE}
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
                   f'{escape(page["article_h"])}</h2></div>{with_article_cta(h["article"], btn())}</section>')
    og = "https://tryfeedflow.app" + ((hero_img + "-720.webp") if hero_img else "/og.png")
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="apple-itunes-app" content="app-id=6782075454">
<title>{escape(page['title'])}</title><meta name="description" content="{escape(page['description'], quote=True)}"><meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#2F7886">
<link rel="canonical" href="{url}">{hreflang}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&amp;display=swap"><link rel="stylesheet" href="/site.css">
{h["head_scripts"]}
<link rel="icon" href="{h["favicon"]}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{escape(page['title'], quote=True)}"><meta property="og:description" content="{escape(page['description'], quote=True)}"><meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{h["schema"](schema_page)}</script></head><body class="lp-page"><a class="skip-link" href="#main">{t['skip']}</a>{header}
{page_notes}<main id="main"><section class="content-hero lp-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="{t.get('breadcrumb', 'Breadcrumb')}"><a href="/">Feed Flow</a><span>/</span><span>{escape(crumb)}</span></nav><p class="eyebrow">{escape(page['eyebrow'])}</p><h1>{escape(page['h1'])}</h1><p class="intro">{escape(page['hero'])}</p><div class="hero-cta">{btn()}</div><p class="meta">{t["meta"]}</p></div></section>
<section class="lp-shots" aria-label="Feed Flow! screens"><div class="wrap">{shots}</div></section>
<section class="lp-benefits"><div class="wrap"><div class="lp-benefit-grid">{benefits}</div></div></section>
<section class="lp-faq"><div class="wrap"><h2>{t['faq']}</h2><div class="faq-list">{faqs}</div></div></section>
{article}
<section class="related-section related-compact lp-related"><div class="wrap"><h2>{t['more']}</h2><div class="resource-grid">{related}</div></div></section>
<section class="cta"><div class="wrap"><div class="cta-banner"><p class="lead">{t['lead']}</p>{btn()}</div></div></section></main>{h["footer"]("en", None)}<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token":"066ad3912fc4436c8f31f2f912b89230"}}'></script>{DOTS_JS}</body></html>'''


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
