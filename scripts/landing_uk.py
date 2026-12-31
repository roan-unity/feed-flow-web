"""British English twins of the nine landing pages and of the report and sharing pages (content/landing-pages-en-gb.json), written under /uk/.

Not an i18n language (no whole-site tables): a landing-only copy of the English source. Each entry carries "src", the hash of the
American page it was written from; the build stops when the American page changed afterwards (stamp after reading both:
python3 scripts/landing_uk.py stamp). hreflang: en-GB here, en-US + x-default on the American page (lang_pages.link_versions).
Imports of landing_pages and i18n are lazy: lang_pages imports this module for UK_SLUG.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "content" / "landing-pages-en-gb.json"
DATE = "2026-12-31"


def _load():
    return json.loads(SRC.read_text(encoding="utf-8")) if SRC.exists() else {"pages": []}


UK_SLUG = {p["en_slug"]: p["slug"] for p in _load()["pages"]}  # American slug -> /uk/ slug


def _us_pages():
    """American slug -> its page: the landing pages, and the report and sharing pages redrawn with the landing design."""
    data = json.loads((ROOT / "content" / "landing-pages.json").read_text(encoding="utf-8"))
    return {**{p["slug"]: p for p in data["pages"]}, **data.get("engine_redesign", {})}


# The shared menu, footer and closing line in British words. Labels only: the addresses are swapped in build().
CHROME = [(">Diapers</a>", ">Nappies</a>"), (">Sleep & diapers<", ">Sleep & nappies<"), (">Sleep &amp; diapers<", ">Sleep &amp; nappies<"),
          ("Feeding, sleep, diapers, growth and health", "Feeding, sleep, nappies, growth and health"),
          (">Combo feeding</a>", ">Mixed feeding</a>"), (">Growth percentile calculator</a>", ">Growth centile calculator</a>")]
LEAD = "One calm record for feeding, sleep, nappies, growth and health."


def _twins(url, hreflang, twins):
    """The footer's language list: this page in the other languages where it exists, and the American and the British page of the pair."""
    out = dict(twins or {})
    for code, address in hreflang:
        if code not in ("x-default", "en", "en-US", "en-GB"):
            out.setdefault(code, address.replace("https://tryfeedflow.app", ""))
            out.setdefault({"pt": "pt-BR"}.get(code, code), address.replace("https://tryfeedflow.app", ""))
    return {**out, "en": url, **({"en-GB": "/" + UK_SLUG[url[1:]]} if url[1:] in UK_SLUG else {})}


def stale():
    import i18n
    fam = json.loads((ROOT / "content" / "landing-images.json").read_text(encoding="utf-8")).get("family", {})
    us = _us_pages()
    return [p["slug"] for p in _load()["pages"] if p["src"] != i18n.landing_source(us[p["en_slug"]], fam.get(p["en_slug"], {}).get("alt", ""))] + \
           [s for s in us if s not in UK_SLUG]


def check():
    """Stop the build when a UK page is out of step with its American source. build-content.py calls this before any page is written,
    so a stale UK page leaves nothing half-written."""
    bad = stale()
    if bad:
        sys.exit(f"landing en-GB: out of step with the American page: {bad}; rewrite content/landing-pages-en-gb.json, then: python3 scripts/landing_uk.py stamp")


def build(helpers, hreflang, twins):
    """helpers: as for landing_pages.build; hreflang / twins: {American slug: ...} of the American pages. Returns the slugs written."""
    import landing_pages
    check()
    ui = {"screens": "Feed Flow! screens", "illustrative": "Illustrative image", "og_alt": "{h1}: Feed Flow! screens on iPhone", "offer": "Free to download. Logging feeds, sleep and nappies is free. Optional purchases are available in the App Store.",
          "home": "/", "name": "Feed Flow", "html_lang": "en-GB", "locale": "en_GB", "ct_suffix": "-uk"}
    helpers = dict(helpers, L=dict(helpers["L"], en=dict(helpers["L"]["en"], lead=LEAD, meta=helpers["L"]["en"]["meta"].replace("diapers", "nappies"))))
    swap = {"/" + us: "/" + uk for us, uk in UK_SLUG.items()}
    written = []
    for page in _load()["pages"]:
        html = landing_pages.render(page, dict(helpers, hreflang=hreflang[page["en_slug"]], twins=_twins("/" + page["en_slug"], hreflang[page["en_slug"]], twins.get(page["en_slug"])), article=""), "en", ui)
        # navigation and footer lead to the British twins of the eight pages (the language switcher keeps its own links)
        html = re.sub(r'href="(/[^"]+)"(?! hreflang)', lambda m: f'href="{swap.get(m.group(1), m.group(1))}"', html)
        for us_label, uk_label in (("Diaper tracker", "Nappy tracker"), ("Nursing tracker", "Breastfeeding tracker"), ("Solids &amp; allergens", "Weaning &amp; allergens")):
            html = re.sub(rf'(<a href="/uk/[^"]+">){us_label}</a>', rf'\g<1>{uk_label}</a>', html)
        for us_label, uk_label in CHROME:
            html = html.replace(us_label, uk_label)
        html = html.replace('"priceCurrency": "USD"', '"priceCurrency": "GBP"')
        # Until there is a British start page the logo stays inside the British pages.
        html = html.replace('<a href="/" class="wordmark"', '<a href="/uk/newborn-tracker" class="wordmark"')
        out = ROOT / (page["slug"] + ".html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        written.append(page["slug"])
        print(f"Built landing {out.relative_to(ROOT)}")
    sitemap = ROOT / "sitemap.xml"
    text = sitemap.read_text(encoding="utf-8")
    for slug in written:
        loc = f"<loc>https://tryfeedflow.app/{slug}</loc>"
        text = re.sub(re.escape(loc) + r"<lastmod>[^<]*", loc + "<lastmod>" + DATE, text)
        if loc not in text:
            at = text.rfind("</urlset>")
            text = text[:at] + f"  <url>{loc}<lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n" + text[at:]
    sitemap.write_text(text, encoding="utf-8")
    llms = ROOT / "llms.txt"
    lines = llms.read_text(encoding="utf-8").split("\n")
    for page in _load()["pages"]:
        # the label always follows the title of the page
        label = f"- {page['title'].rsplit(' | ', 1)[0]} (British English): https://tryfeedflow.app/{page['slug']}"
        lines = [label if l.endswith(f"(British English): https://tryfeedflow.app/{page['slug']}") else l for l in lines]
        if not any(l.endswith(f"tryfeedflow.app/{page['slug']}") for l in lines):
            at = next((i for i, l in enumerate(lines) if l.endswith("tryfeedflow.app/" + page["en_slug"])),
                      next((i for i, l in enumerate(lines) if l.startswith("- Formula feeding and brands:")), len(lines) - 1))
            lines.insert(at + 1, f"- {page['title'].rsplit(' | ', 1)[0]} (British English): https://tryfeedflow.app/{page['slug']}")
    llms.write_text("\n".join(lines), encoding="utf-8")
    return written


if __name__ == "__main__" and sys.argv[1:] == ["stamp"]:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import i18n
    fam = json.loads((ROOT / "content" / "landing-images.json").read_text(encoding="utf-8")).get("family", {})
    us = _us_pages()
    data = _load()
    for p in data["pages"]:
        p["src"] = i18n.landing_source(us[p["en_slug"]], fam.get(p["en_slug"], {}).get("alt", ""))
    SRC.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("stamped", len(data["pages"]))
