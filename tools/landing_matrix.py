#!/usr/bin/env python3
"""landing_matrix.py: the ONE table of every landing page and language, paired with its App Store product page.

Generated from content/*.json and the built HTML, so it cannot drift from what the site serves. Standard library only.
"Live" is read from the local ref origin/cloudflare (run `git fetch` first). Run after any change:
  python3 tools/landing_matrix.py
Writes LANDING_PAGES_MATRIX.md in the site root and the copy in ~/Developer/feedflow-318-uke/specs/."""
import datetime, json, re, subprocess, sys
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAIRING = ROOT.parent / "feed-flow-design-wt/.review-shots/1690-store-slides/tools/page_web.json"   # read by page_matrix.py
UKE = Path.home() / "Developer/feedflow-318-uke/specs/LANDING_PAGES_MATRIX.md"
LOCAL = ROOT / "LANDING_PAGES_MATRIX.md"
SITE = "https://tryfeedflow.app"
LIVE_REF = "origin/cloudflare"
LANGS = ["en", "en-GB", "es", "de", "fr", "pl", "pt", "it", "sv", "nl", "nb", "da", "fi"]
# product page key (PRODUCT_PAGES_MATRIX.md) -> its name, English landing slug
PAIRS = [("main", "Main", "index"), ("formula", "Formula and bottle", "formula-feeding"), ("nursing", "Nursing", "nursing-tracker"),
         ("pumping", "Pumping", "pumping-tracker"), ("solids", "Starting solids", "solids-allergens"), ("diaper", "Diapers", "diaper-tracker"),
         ("sleep", "Sleep", "sleep-tracker"), ("health", "Health", "baby-health"), ("growth", "Growth", "growth-development"),
         ("doctor-report", "Doctor report", "baby-report"), ("family-sharing", "Family sharing", "share-feeding-log"),
         ("newborn", "Newborn first weeks", "newborn-tracker")]
NAME = {k: n for k, n, _ in PAIRS}


def load(p):
    return json.loads((ROOT / p).read_text())


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout


def expected_paths():
    """(product key, language) -> site path the content files say should exist; absent = the content has no such page."""
    i18n = {l: load(f"content/i18n/{l}.json") for l in LANGS[2:]}
    gb = {p["slug"].split("/", 1)[1]: p["slug"] for p in load("content/landing-pages-en-gb.json")["pages"]}
    gb_us = {"nursing-tracker": "breastfeeding-tracker", "formula-feeding": "formula-feeding-tracker", "solids-allergens": "weaning-tracker",
             "diaper-tracker": "nappy-tracker", "growth-development": "baby-growth-tracker", "baby-health": "baby-health-tracker"}
    out = {}
    for key, _, slug in PAIRS:
        if key == "main":
            out[key, "en"] = "/"
            for l in LANGS[2:]:
                home = "no" if l == "nb" else l
                out[key, l] = "/" + home
            continue
        out[key, "en"] = "/" + slug
        g = gb.get(gb_us.get(slug, slug))
        if g: out[key, "en-GB"] = "/" + g
        for l, d in i18n.items():
            s = d.get("landing", {}).get(slug, {}).get("slug") or d.get("pages", {}).get(slug, {}).get("slug")
            # pl it sv nl nb da fi: the nursing page is still the translated "breastfeeding-pumping" page
            # (the English one redirects to /nursing-tracker, and they link there by hreflang)
            if not s and slug == "nursing-tracker": s = d.get("pages", {}).get("breastfeeding-pumping", {}).get("slug")
            if s: out[key, l] = "/" + s
    return out


def file_of(path):
    return "index.html" if path == "/" else path.lstrip("/") + ".html"


def parse(path, html):
    line = lambda pos: html.count("\n", 0, pos) + 1
    one = lambda rx: (lambda m: unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else "")(re.search(rx, html, re.S))
    attr = lambda tag, a: (lambda m: unescape(m.group(1)) if m else None)(re.search(rf'\s{a}="([^"]*)"', tag))
    pics = []
    for m in re.finditer(r"<img\b[^>]*>", html):
        t = m.group(0)
        src = attr(t, "src") or ""
        files = [src] + [c.split()[0] for c in (attr(t, "srcset") or "").split(",") if c.strip()]
        pics.append({"src": src, "files": files, "alt": attr(t, "alt"), "line": line(m.start())})
    caps = [{"text": unescape(re.sub(r"<[^>]+>", " ", m.group(1))).strip(), "line": line(m.start())}
            for m in re.finditer(r"<figcaption[^>]*>(.*?)</figcaption>", html, re.S) if "review-" not in m.group(1)]
    metas = {}
    for m in re.finditer(r"<meta\b[^>]*>", html):
        t = m.group(0); k = attr(t, "name") or attr(t, "property")
        if k: metas[k] = (attr(t, "content") or "", line(m.start()))
    canon = re.findall(r'<link rel="canonical" href="([^"]*)"', html)
    alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', html))
    links = [unescape(x) for x in re.findall(r'href="(https://apps\.apple\.com/[^"]*)"', html)]
    body = re.sub(r"<(script|style)\b.*?</\1>", lambda m: "<x>" + "\n" * m.group(0).count("\n") + "</x>", html[html.find("<body"):] if "<body" in html else html, flags=re.S)
    offset = html.count("\n", 0, max(html.find("<body"), 0))
    text = [(body.count("\n", 0, m.start()) + 1 + offset, unescape(m.group(1)).strip()) for m in re.finditer(r">([^<]+)<", body) if m.group(1).strip()]
    store = list(dict.fromkeys(x for x in links if "write-review" not in x and "see-all=" not in x))
    return {"path": path, "file": file_of(path), "title": one(r"<title>(.*?)</title>"), "h1": one(r"<h1[^>]*>(.*?)</h1>"),
            "desc": metas.get("description", ("", 0))[0], "canonical": canon, "hreflang": alts, "store": store,
            "pics": pics, "caps": caps, "text": text, "og": metas.get("og:image", ("", 0))[0], "og_alt": metas.get("og:image:alt", ("", 0))}


def model():
    live = set(git("ls-tree", "-r", "--name-only", LIVE_REF).split("\n"))
    sitemap = set(re.findall(r"<loc>([^<]*)</loc>", (ROOT / "sitemap.xml").read_text()))
    images = load("content/landing-images.json")
    landing = load("content/landing-pages.json")
    pages, exp = [], expected_paths()
    for key, _, slug in PAIRS:
        for l in LANGS:
            path = exp.get((key, l))
            if not path or not (ROOT / file_of(path)).is_file():
                continue
            p = parse(path, (ROOT / file_of(path)).read_text())
            f = p["file"]
            state = "built on prep"
            if f in live:
                same = git("rev-parse", f"{LIVE_REF}:{f}").strip() == git("hash-object", f).strip()
                state = "live" if same else "live, prep differs"
            url = SITE + ("/" if path == "/" else path)
            p.update(key=key, slug=slug, lang=l, url=url, state=state, in_sitemap=url in sitemap)
            pages.append(p)
    return {"pages": pages, "expected": exp, "ppid": landing["ppid"], "manifest": {f["asset"]: f["frame"] for f in images["frames"]},
            "family": {v["asset"]: v["file"] for v in images["family"].values()}}


def what_is(src, m):
    """Which product page slide or app frame a picture file is."""
    base = re.sub(r"-\d+\.(webp|png|jpg)$", "", src.split("?")[0].rsplit("/", 1)[-1])
    s = re.match(r"^(.*)-(\d\d)$", base)
    if "/p4-1690/" in src and s:
        return f"slide: {s.group(1)} {int(s.group(2))}"
    if "/screens/landing/" in src:
        if base in m["manifest"]: return f"app frame {m['manifest'][base]}"
        if base in m["family"]: return f"family photo {m['family'][base]}"
    if "/screens/how/" in src: return "illustration"
    if "/printables/" in src: return "printable sheet"
    if "/screens/" in src: return "app screen, not in landing-images.json"
    return "other"


def cell(x):
    return str(x).replace("|", "/").replace("\n", " ")


def pictures_cell(p, m):
    slides, other = {}, []
    for pic in p["pics"]:
        w = what_is(pic["src"], m)
        f = pic["src"].split("?")[0].replace("/screens/", "")
        if w.startswith("slide: "):
            pg, n = w[7:].rsplit(" ", 1); slides.setdefault(pg, []).append(n)
        elif w != "illustration" and w != "other":
            other.append(f"{f} = {w}")
    out = [f"landing/p4-1690/{pg}-NN = product page {pg} slide {', '.join(n)}" for pg, n in slides.items()] + list(dict.fromkeys(other))
    n = sum(what_is(x["src"], m) in ("illustration", "other") for x in p["pics"])
    if n: out.append(f"{n} illustration(s)/other")
    return "; ".join(out) or "none"


def state_short(st):
    return {"live": "live", "live, prep differs": "live*", "built on prep": "built"}.get(st, "missing")


def render(m):
    today = datetime.date.today().isoformat()
    by = {(p["key"], p["lang"]): p for p in m["pages"]}
    lang_of = {p["url"]: p["lang"] for p in m["pages"]}
    o = []; W = o.append
    W("---\ntype: brief\ntitle: \"Landing pages: the master matrix\"\ndescription: Every website landing page and language with its product page, store link, words, pictures and state; generated\n"
      f"tags: [landing, web, pages, matrix]\ntimestamp: {today}\nstatus: active\n---")
    W("# Landing pages: the master matrix\n")
    W(f"> Generated {today} by `feed-flow-web/tools/landing_matrix.py`. Do not edit by hand: change `content/*.json`, build the site, run `python3 tools/landing_matrix.py`, then `python3 tools/check_landing_matrix.py`. Partner table: `PRODUCT_PAGES_MATRIX.md`.\n")
    W(f"**{len(PAIRS)} product pages x {len(LANGS)} languages.** States: `live` = the same file as on `{LIVE_REF}`; `live*` = live, but prep has changed it; `built` = on prep only; `missing` = no page.\n")
    W("## 1. Coverage: product page x language\n")
    W("| Product page | " + " | ".join(LANGS) + " | live | built only | missing |")
    W("|---|" + "---|" * (len(LANGS) + 3))
    for key, name, _ in PAIRS:
        st = [state_short(by[key, l]["state"]) if (key, l) in by else "missing" for l in LANGS]
        W(f"| **{name}** | " + " | ".join(st) + f" | {sum(s.startswith('live') for s in st)} | {st.count('built')} | {st.count('missing')} |")
    W("")
    W("## 2. Every product page with its landing pages\n")
    W("| Product page | Language | Landing page | State |\n|---|---|---|---|")
    for key, name, _ in PAIRS:
        for l in LANGS:
            p = by.get((key, l))
            W(f"| {name} | {l} | " + (f"`{p['path']}` | {p['state']} |" if p else (f"`{m['expected'][key, l]}` (in content, not built) | missing |" if (key, l) in m["expected"] else "none | missing |")))
    W("")
    W("## 3. Every landing page\n")
    for key, name, slug in PAIRS:
        W(f"### {name} (`{key}`, English page `{slug}`)\n")
        W("| Language | Page slug and URL path | Product page | App Store link (ct, ppid) | Title (chars) | H1 | Meta description (chars) | Pictures shown | hreflang partners | Canonical | Sitemap | State |")
        W("|---|" + "---|" * 11)
        for l in LANGS:
            p = by.get((key, l))
            if not p:
                W(f"| {l} | none | {key} | | | | | | | | | missing |"); continue
            links = []
            for u in p["store"]:
                ct, pp = re.search(r"[?&]ct=([^&]*)", u), re.search(r"[?&]ppid=([^&]*)", u)
                links.append(f"[ct={ct.group(1) if ct else 'NONE'}{', ppid=' + pp.group(1) if pp else ', no ppid'}]({u})")
            partners = [k for k, v in p["hreflang"].items() if k != "x-default" and v != p["url"]]
            canon = "self" if p["canonical"] == [p["url"]] else (", ".join(p["canonical"]) or "none")
            W(f"| {l} | `{p['path']}` | {key} | {'<br>'.join(links) or 'NONE'} | {cell(p['title'])} ({len(p['title'])}) | {cell(p['h1'])} | {cell(p['desc'])} ({len(p['desc'])}) | "
              f"{cell(pictures_cell(p, m))} | {len(partners)}: {', '.join(partners)} | {canon} | {'yes' if p['in_sitemap'] else 'NO'} | {p['state']} |")
        W("")
    return "\n".join(o) + "\n"


def pairing(m, old):
    """page_web.json with its landing columns rewritten from the built pages. Its other keys (App Store page, search
    words, other site pages) are hand-kept and stay."""
    d = json.loads(json.dumps(old))
    primary = {("/" if p["path"] == "/" else p["path"] + ".html") for p in m["pages"]}
    html_path = lambda p: "/" if p["path"] == "/" else p["path"] + ".html"
    for key, _, _ in PAIRS:
        a = d["angles"].setdefault(key, {})
        mine = {p["lang"]: p for p in m["pages"] if p["key"] == key}
        a["landing"] = {l: {"path": html_path(p), "state": "live" if p["state"].startswith("live") else p["state"], "title": p["title"],
                            "meta_description": p["desc"], "h1": p["h1"], "store_link": p["store"][0] if p["store"] else ""} for l, p in mine.items()}
        live = sum(p["state"].startswith("live") for p in mine.values())
        a["landing_summary"] = f"{mine['en']['path'] if 'en' in mine else 'no English page'}: {live} of {len(LANGS)} languages live" + (
            f", {len(mine) - live} built only" if len(mine) > live else "")
        for l, entries in list(a.get("landing_additional", {}).items()):
            if isinstance(entries, list):
                a["landing_additional"][l] = [e for e in entries if e.get("path") not in primary]
    no_ppid = [k for k, _, _ in PAIRS if k != "main" and "ppid=" not in d["angles"][k]["landing"].get("en", {}).get("store_link", "")]
    stale = ("No landing page on the site", "No custom product page in App Store Connect", "Landing page buttons without")
    d["notes"] = [n for n in d.get("notes", []) if not n.startswith(stale)] + [
        "Landing page buttons without a custom product page id (they open the default store page), besides the home pages: " + (", ".join(no_ppid) or "none") + "."]
    d["landing_source"] = "landing columns written by feed-flow-web tools/landing_matrix.py from the preparation branch; a live page's words there may differ from the live site until prep is released"
    d["site_languages"] = [l for l in d.get("site_languages", []) if l in LANGS] or LANGS
    return d


def pairing_text(m):
    d = pairing(m, json.loads(PAIRING.read_text()))
    return json.dumps(d, ensure_ascii=False, indent=1) + "\n"


if __name__ == "__main__":
    m0 = model()
    if PAIRING.exists():
        PAIRING.write_text(pairing_text(m0)); print(f"wrote {PAIRING}")
    text = render(m0)
    LOCAL.write_text(text); UKE.write_text(text)
    print(f"wrote {LOCAL} and {UKE}")
