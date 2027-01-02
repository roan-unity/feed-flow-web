"""The translation engine: builds every page of one language from content/i18n/<lang>.json (2026-12-12).

One builder for every language in i18n.LANGS. The English page dicts (build-content.py PAGES, knowledge_pages, article_pages,
compare_pages) are the one source; a translation is an entry in content/i18n/<lang>.json under "pages", keyed by the English
slug, carrying its own translated "slug", the text fields, "body", "faqs" and a "related" map {English link: translated label}.
Guides and comparison pages are pages like any other, so a new English guide or comparison fails the build for every enabled
language until it is translated (scripts/i18n.py). Per-language settings (navigation, footer, date format, ...) are in
scripts/lang_config.py. How to add a language: TRANSLATING.md.

Links inside a translated body may be written with the English paths; they are remapped here to the translated page when one
exists. A link that still leads to an English page is marked (config "en_mark").
"""
from collections import defaultdict
from pathlib import Path
import json
import os
import re
import sys

import i18n
import lang_config
import landing_uk

SITE = "https://tryfeedflow.app"
DATE = "2026-11-27"
_SVG = '<svg class="icon"'
ROOT = Path(__file__).resolve().parents[1]


# English pages that moved (a 301 in _redirects): their language versions point their English alternate at the new page.
EN_MOVED = {"breastfeeding-pumping": "nursing-tracker"}

_MANIFESTS = {}
_SIZES = {}
SCREEN_STATS = defaultdict(lambda: [0, 0])  # lang slug -> [localized refs, English fallbacks]
_SCREEN_REF = re.compile(r'/screens/([^"\'\s,)?#]+?\.webp)')
_IMG_TAG = re.compile(r'<img\b[^>]*>')


def _manifest(slug):
    if slug not in _MANIFESTS:
        path = ROOT / "screens" / slug / "manifest.json"
        _MANIFESTS[slug] = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return _MANIFESTS[slug]


def _webp_size(head):
    """(width, height) of a WebP from its first bytes (lossy VP8, lossless VP8L or extended VP8X), no imaging library needed."""
    kind = head[12:16]
    if kind == b"VP8X":
        return int.from_bytes(head[24:27], "little") + 1, int.from_bytes(head[27:30], "little") + 1
    if kind == b"VP8L":
        bits = int.from_bytes(head[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    return int.from_bytes(head[26:28], "little") & 0x3FFF, int.from_bytes(head[28:30], "little") & 0x3FFF


def _size(rel):
    if rel not in _SIZES:
        _SIZES[rel] = _webp_size((ROOT / rel).read_bytes()[:40])
    return _SIZES[rel]


def localize_screens(html, lang):
    """Rewrites every /screens/<english file> in a language page's HTML to screens/<slug>/... from that language's manifest.
    Null or missing entries (and files that are not on disk) keep the English file. When the localized frame has another
    aspect ratio than the English one, the <img> height is recomputed from the real file so nothing jumps while loading.
    Called once per page by build-content.render(); the English pages never pass through here."""
    slug = "no" if lang == "nb" else lang
    manifest = _manifest(slug)
    if not manifest:
        return html
    stats = SCREEN_STATS[slug]

    def swap(match):
        english = "screens/" + match.group(1)
        if english.startswith(f"screens/{slug}/") or english.startswith("screens/nordic/"):
            return match.group(0)
        target = manifest.get(english)
        if target and (ROOT / target).is_file():
            stats[0] += 1
            return "/" + target
        stats[1] += 1
        return match.group(0)

    def fix_img(match):
        tag = _SCREEN_REF.sub(swap, match.group(0))
        if tag == match.group(0):
            return tag
        src = re.search(r'\ssrc="/(screens/' + re.escape(slug) + r'/[^"?]+)', tag)
        width = re.search(r'\swidth="(\d+)"', tag)
        if src and width and (ROOT / src.group(1)).is_file():
            w, h = _size(src.group(1))
            old = int(width.group(1))
            tag = re.sub(r'\sheight="\d+"', f' height="{round(old * h / w)}"', tag, count=1)
        return tag

    html = _IMG_TAG.sub(fix_img, html)
    return _SCREEN_REF.sub(swap, html)  # anything outside an <img> (JSON-LD, preloads)


def cfg(lang):
    return lang_config.get(lang)


def format_date(lang, iso):
    year, month, day = iso.split("-")
    months = i18n.load(lang)["months"]
    return cfg(lang)["date"].format(day=int(day), month=months[int(month) - 1], year=year)


def _alts():
    """Optional images/guides/alts.json: {"<guide slug>": {"en": "...", "es": "..."}}, the alt text of a guide's illustration per language."""
    path = ROOT / "images" / "guides" / "alts.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def auto_hero(pages_en):
    """A guide gets its illustration as soon as images/guides/<slug>-1200.webp exists (and -800.webp for small screens).
    Its alt text comes from the page's hero_alt or images/guides/alts.json (empty = decorative until one is written)."""
    alts = _alts()
    for page in pages_en:
        if page.get("hero") or not page["slug"].startswith("guides/") or not page.get("guide"):
            continue
        hero = "/images/guides/" + page["slug"].split("/", 1)[1] + "-1200.webp"
        if (ROOT / hero.lstrip("/")).is_file():
            page["hero"] = hero
            page["hero_alt"] = page.get("hero_alt") or alts.get(page["slug"].split("/", 1)[1], {}).get("en", "")


def live_faqs(original):
    """The questions the English page shows: a page's "en_only" list replaces its older base list."""
    return (original.get("en_only") or {}).get("faqs", original["faqs"])


def _items(lang, by_slug, qa):
    """The pages translated in content/i18n/<lang>.json, validated against their English source."""
    import knowledge_pages
    data = i18n.load(lang)
    items = []
    for en_slug, tr in data.get("pages", {}).items():
        original = by_slug.get(en_slug)
        if original is None:
            sys.exit(f"i18n[{lang}]: content/i18n/{lang}.json has a page '{en_slug}' that no longer exists in English. Remove it.")
        if len(tr["faqs"]) != len(live_faqs(original)) and not os.environ.get("FF_I18N_ALLOW_STALE"):  # the English page may shorten first
            sys.exit(f"i18n[{lang}]: page '{en_slug}' has {len(tr['faqs'])} questions in {lang} and {len(live_faqs(original))} in English. Translate every one.")
        english_links = [link for link, _ in original["related"]]
        if set(tr["related"]) != set(english_links):
            sys.exit(f"i18n[{lang}]: page '{en_slug}' related links differ from the English ones: {sorted(set(tr['related']) ^ set(english_links))}")
        item = {key: tr[key] for key in ("slug", "title", "description", "eyebrow", "h1", "intro", "alt")}
        item.update({key: tr[key] for key in ("meta", "tiers") if key in tr})  # per-page badge and closing line
        item.update(translation_of=en_slug, faqs=tr["faqs"], related=[[link, tr["related"][link]] for link in english_links],
                    queries=tr.get("queries", []), nav=tr.get("nav"), _body=tr["body"].strip())
        for extra in ("image", "srcset", "active", "hero_alt", "citations", "og_alt"):
            if tr.get(extra):
                item[extra] = tr[extra]
        if en_slug == "questions":
            rows, meta = knowledge_pages.qa_rows()
            missing = [gid for gid in {r["group"] for r in rows} if gid not in data.get("groups", {})]
            if missing:
                sys.exit(f"i18n[{lang}]: topic names missing in content/i18n/{lang}.json groups: {sorted(missing)}")
            body, pairs = knowledge_pages.qa_sections({"items": data["questions"], "groups": data["groups"]}, data["qa_ui"], format_date(lang, meta["updated"]))
            item["_body"] = body
            item["schema_faqs"] = pairs
        items.append(item)
    return items


def build(lang, pages_en):
    """Returns (pages, queries, url map) for one language."""
    import knowledge_pages
    conf = cfg(lang)
    by_slug = {page["slug"]: page for page in pages_en}
    items = _items(lang, by_slug, None)
    url_map = {"/" + d["translation_of"]: "/" + d["slug"] for d in items}
    url_map.update(conf["url_extra"])
    url_map["/" + conf["guides"]["slug"]] = "/" + conf["guides"]["slug"]

    def local(path):
        return url_map.get(path)

    def remap_anchor(match):
        head, path, frag, rest, text = match.group(1), match.group(2), match.group(3) or "", match.group(4), match.group(5)
        if local(path):
            return f'{head}{local(path)}{frag}{rest}{text}</a>'
        if path.startswith(("/printables/", "/examples/", conf["home"])):
            return match.group(0)
        at = text.find(_SVG)
        text = (text[:at].rstrip() + conf["en_mark"] + " " + text[at:]) if at >= 0 else text.rstrip() + conf["en_mark"]
        return f'{head}{path}{frag}{rest}{text}</a>'

    pages, queries = [], {}
    data = i18n.load(lang)
    for item in items:
        original = by_slug[item["translation_of"]]
        if original.get("article"):
            import article_pages
            item["_body"] = article_pages.wrap_tables(item["_body"])
        body = re.sub(r'(<a\b[^>]*?href=")(/[^"#]*)(#[^"]*)?("[^>]*>)(.*?)</a>', remap_anchor, item["_body"], flags=re.S)
        if item["translation_of"] == "roadmap":
            nxt, later = knowledge_pages.roadmap_lists(data["roadmap"], {k: v for k, v in url_map.items() if k.startswith("/") and k.count("/") == 1})
            body = body.replace("@@NEXT@@", nxt).replace("@@LATER@@", later)
        related = [(local(link) or link, label if (local(link) or link.startswith(conf["home"])) else f"{label}{conf['en_mark']}") for link, label in item["related"]]
        page = {
            "slug": item["slug"], "file": item["slug"] + ".html", "lang": conf["html"], "ui": conf["ui"], "lang_page": lang, "date": (original.get("guide") and (original.get("en_only") or {}).get("date")) or original.get("date") or DATE,
            "active": item.get("active") or original["active"], "translation_of": original["slug"],
            "title": item["title"], "description": item["description"], "eyebrow": item["eyebrow"], "h1": item["h1"], "intro": item["intro"],
            "image": item.get("image") or original["image"], "srcset": item.get("srcset") or original["srcset"], "width": original["width"], "height": original["height"], "alt": item["alt"],
            "body": body, "faqs": [tuple(pair) for pair in item["faqs"]], "related": related,
        }
        for flag in ("compare", "guide", "article"):
            if original.get(flag):
                page[flag] = True
        if original.get("hero"):
            page["hero"] = original["hero"]
            page["hero_alt"] = item.get("hero_alt") or _alts().get(original["slug"].split("/", 1)[1], {}).get(lang, "")
            if not page["hero_alt"] and original.get("hero_alt"):
                print(f"lang_pages: warning: {item['slug']} has a hero image but no hero_alt in content/i18n/{lang}.json", file=sys.stderr)
        for key in ("citations", "og_alt", "schema_faqs"):
            if item.get(key):
                page[key] = item[key]
        if item.get("nav"):
            conf["footer_map"]["/" + original["slug"]] = ("/" + item["slug"], item["nav"])
        queries[item["slug"]] = item.get("queries", [])
        page.update({key: item[key] for key in ("meta", "tiers") if key in item})
        pages.append(page)
    return pages, queries, url_map


def guides_index(lang, pages, tool_cards=""):
    """The translated guides index (config 'guides'), listing every translated guide of that language."""
    import article_pages
    conf = cfg(lang)
    g = conf["guides"]
    guides = [p for p in pages if p.get("guide")]
    if not guides:
        return None
    cards = article_pages.resource_cards(guides)
    return {
        "slug": g["slug"], "file": g["slug"] + ".html", "active": "resources", "lang": conf["html"], "ui": conf["ui"], "lang_page": lang, "guide": False, "lang_index": True,
        "date": max(p["date"] for p in guides), "title": g["title"], "description": g["description"], "eyebrow": g["eyebrow"], "h1": g["h1"], "intro": g["intro"],
        "image": g["image"], "srcset": g["srcset"], "width": g["width"], "height": g["height"], "alt": g["alt"],
        "body": f'<section id="guias"><div class="resource-grid">{tool_cards}{cards}</div></section>', "faqs": [], "related": list(g["related"]),
        "translation_of": "resources",
    }


def home_section(lang, pages):
    """A grid on the language's home page that links every translated feature page and the guides index."""
    conf = cfg(lang)
    cards = []
    for page in sorted(pages, key=lambda p: p["slug"] != conf["compare_slug"]):  # the compare hub first, then the file's order
        if page.get("guide") or page.get("lang_index") or (page.get("compare") and page["slug"] != conf["compare_slug"]):
            continue
        title = page["title"].rsplit(" | ", 1)[0]
        cards.append(f'<a class="resource-card" href="/{page["slug"]}"><span class="tag">{page["eyebrow"]}</span><h3>{title}</h3><p>{page["description"]}</p>{_SVG} aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a>')
    g = conf["guides"]
    cards.append(f'<a class="resource-card" href="/{g["slug"]}"><span class="tag">{g["card_tag"]}</span><h3>{g["card_title"]}</h3><p>{g["card_text"]}</p>{_SVG} aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a>')
    anchor, heading = conf["home_more"]
    return f'<section id="{anchor}"><h2>{heading}</h2><div class="resource-grid">{"".join(cards)}</div></section>'


def link_versions(pages_en, builds):
    """hreflang + language switcher for every page that has translations: each lists every version that exists, plus x-default = English."""
    by_slug = {page["slug"]: page for page in pages_en}
    versions = defaultdict(dict)  # English slug -> {lang: translated page}
    for lang, pages in builds.items():
        for page in pages:
            versions[page["translation_of"]][lang] = page
    order = list(i18n.LANGS)
    for en_slug, langs in versions.items():
        en = by_slug.get(en_slug)
        en_url = EN_MOVED.get(en_slug, en_slug)
        uk = landing_uk.UK_SLUG.get(en_url)  # a British twin: en-US + en-GB instead of en
        marks = ([("en-US", f"{SITE}/{en_url}"), ("en-GB", f"{SITE}/{uk}")] if uk else [("en", f"{SITE}/{en_url}")]) + [(cfg(l)["hreflang"], f"{SITE}/{langs[l]['slug']}") for l in order if l in langs] + [("x-default", f"{SITE}/{en_url}")]
        twins = {"en": "/" + en_url, **{cfg(l)["hreflang"]: "/" + langs[l]["slug"] for l in order if l in langs}}
        if en is not None:
            en["hreflang"], en["twins"] = marks, twins
        for page in langs.values():
            page["hreflang"], page["twins"] = marks, twins
