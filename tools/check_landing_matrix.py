#!/usr/bin/env python3
"""check_landing_matrix.py: check the landing pages against the rules. Exit 1 on a fault. Changes nothing.
  python3 tools/check_landing_matrix.py             all faults, per kind
  python3 tools/check_landing_matrix.py --self-test  break a copy of the data and prove every check fires"""
import collections, copy, re, sys
sys.dont_write_bytecode = True
import landing_matrix as lm

PRICE = re.compile(r"(?<!\w)(free|gratis|gratuit(?:e|s|es|o|a|i|ement)?|kostenlos\w*|grátis|ilmai(?:nen|set|seksi|sta)|darmow\w*|bezpłatn\w*|za darmo)(?!\w)|[$€£]\s?\d|\d\s?(?:[$€£]|kr\b|zł|USD|NOK|EUR)", re.I)
ORG = re.compile(r"(?<!\w)(WHO|OMS|AAP|CDC|NHS|EFSA)(?!\w)")
ENGLISH = re.compile(r"\b(the|your|and|with|from|when)\b", re.I)
PRICE_TEXT = "price word in title, description or body (the founder's)"
WARN = {"title over 60", "description over 160", PRICE_TEXT}


def is_screen(src):
    return ("/screens/" in src and "/screens/how/" not in src) or "/printables/" in src


def exists(url):
    path = url.replace(lm.SITE, "").split("?")[0]
    return url.startswith("data:") or (url.startswith("http") and not url.startswith(lm.SITE)) or (lm.ROOT / path.lstrip("/")).is_file()


def check(m, matrix_files):
    out = []
    F = lambda kind, p, text, line=None: out.append((kind, (p["file"] + (f":{line}" if line else "")) if p else "-", text))
    pages = m["pages"]
    by_url = {p["url"]: p for p in pages}
    group = collections.defaultdict(set)
    for p in pages: group[p["key"]].add(p["url"])
    en_alts = {pic["alt"] for p in pages if p["lang"].startswith("en") for pic in p["pics"] if pic["alt"]}
    for key, lang in sorted(m["expected"]):
        if not any(p["key"] == key and p["lang"] == lang for p in pages):
            F("in content, not built", None, f"{key} {lang} {m['expected'][key, lang]}")
    seen = collections.Counter(p["url"] for p in pages)
    for p in pages:
        if p["key"] not in lm.NAME or seen[p["url"]] != 1:
            F("product page pairing", p, f"paired {seen[p['url']]} times, key {p['key']}")
        tagged = [u for u in p["store"] if re.search(r"[?&]ct=[^&]+", u)]
        if not tagged or len(tagged) != len(p["store"]):
            F("store link without campaign tag", p, ", ".join(p["store"]) or "no store link")
        if p["key"] != "main":
            want = m["ppid"].get(p["slug"], "")
            suffix = {"en": "", "en-GB": "-uk"}.get(p["lang"], "-" + p["lang"])
            for u in tagged:
                got = (re.search(r"ppid=([^&]*)", u) or [None, ""])[1]
                if got != want: F("store link: wrong product page id", p, f"has '{got}', content says '{want}'")
                ct = re.search(r"ct=([^&]*)", u)[1]
                if ct != p["slug"] + suffix: F("store link: campaign tag not the page's", p, f"ct={ct}, expected {p['slug'] + suffix}")
        for pic in p["pics"]:
            for f in pic["files"]:
                if not exists(f): F("picture file missing", p, f, pic["line"])
            if is_screen(pic["src"]):
                a = pic["alt"] or ""
                if not a.strip(): F("picture without alt text", p, pic["src"], pic["line"])
                elif not p["lang"].startswith("en") and (a in en_alts or len(ENGLISH.findall(a)) >= 2):
                    F("alt text not in page language", p, a, pic["line"])
        if p["og"] and not exists(p["og"]): F("picture file missing", p, p["og"])
        for text, line, where in ([(x["alt"], x["line"], "alt") for x in p["pics"] if x["alt"]] + [(x["text"], x["line"], "caption") for x in p["caps"]]
                                  + ([(p["og_alt"][0], p["og_alt"][1], "social card alt")] if p["og_alt"][0] else [])):
            hit = PRICE.search(text)
            if hit: F("price word by a picture", p, f"{where} '{hit[0]}': {text[:110]}", line)
        for where, line, text in [("title", None, p["title"]), ("description", None, p["desc"])] + [("body", n, t) for n, t in p["text"]]:
            hit = PRICE.search(text)
            if hit:
                a = max(0, hit.start() - 60)
                F(PRICE_TEXT, p, f"{where} '{hit[0]}': {text[a:hit.end() + 40]}", line)
        if len(p["title"]) > 60: F("title over 60", p, f"{len(p['title'])}: {p['title']}")
        if len(p["desc"]) > 160: F("description over 160", p, f"{len(p['desc'])} characters")
        if not p["title"] or not p["desc"] or not p["h1"]: F("empty title, description or h1", p, "")
        for field in ("title", "h1"):
            if ORG.search(p[field]): F("organisation name in title or h1", p, f"{field}: {p[field]}")
        targets = {v for k, v in p["hreflang"].items() if k != "x-default"}
        missing = group[p["key"]] - targets
        if missing: F("hreflang incomplete", p, "lacks " + ", ".join(sorted(u.replace(lm.SITE, "") or "/" for u in missing)))
        if "x-default" not in p["hreflang"]: F("hreflang incomplete", p, "no x-default")
        for u in sorted(targets - {p["url"]}):
            q = by_url.get(u)
            if not q: F("hreflang to a page outside the set", p, u)
            elif q["key"] != p["key"]: F("product page pairing", p, f"hreflang joins {p['key']} to {q['key']} ({u})")
            elif p["url"] not in q["hreflang"].values(): F("hreflang not reciprocal", p, f"{q['file']} does not link back")
        if p["canonical"] != [p["url"]]: F("canonical not self", p, ", ".join(p["canonical"]) or "none")
        if not p["in_sitemap"]: F("not in sitemap", p, p["url"])
    strip = lambda t: re.sub(r"(?m)^(timestamp: |> Generated )\d{4}-\d\d-\d\d", r"\1", t)
    fresh = strip(lm.render(m))
    for name, text in matrix_files.items():
        if text is None or strip(text) != fresh: F("stale or missing matrix", None, name)
    if lm.PAIRING.exists() and lm.PAIRING.read_text() != lm.pairing_text(m):
        F("stale pairing file for the product pages matrix", None, str(lm.PAIRING))
    return out


def self_test(m, files):
    def first(c, lang="de"):
        return next(p for p in c["pages"] if p["lang"] == lang and p["key"] == "sleep")
    def pic(c):
        return next(x for x in first(c)["pics"] if is_screen(x["src"]))
    breaks = {
        "product page pairing": lambda c: c["pages"].append(copy.deepcopy(first(c))),
        "store link without campaign tag": lambda c: first(c).update(store=["https://apps.apple.com/app/id6782075454"]),
        "store link: wrong product page id": lambda c: c["ppid"].update({"sleep-tracker": "x"}),
        "picture file missing": lambda c: pic(c).update(files=["/screens/no-such.webp"]),
        "alt text not in page language": lambda c: pic(c).update(alt="The night of your baby and the day"),
        "price word by a picture": lambda c: pic(c).update(alt="Kostenlos"),
        PRICE_TEXT: lambda c: first(c)["text"].append((1, "Gratis laden.")),
        "title over 60": lambda c: first(c).update(title="x" * 61),
        "description over 160": lambda c: first(c).update(desc="x" * 161),
        "organisation name in title or h1": lambda c: first(c).update(h1="WHO charts"),
        "hreflang incomplete": lambda c: first(c)["hreflang"].pop("fr"),
        "hreflang not reciprocal": lambda c: first(c, "fr")["hreflang"].pop("de"),
        "canonical not self": lambda c: first(c).update(canonical=[lm.SITE + "/x"]),
        "not in sitemap": lambda c: first(c).update(in_sitemap=False),
        "stale pairing file for the product pages matrix": lambda c: first(c).update(desc="changed"),
        "stale or missing matrix": lambda c: first(c).update(h1="changed"),
    }
    base = collections.Counter(k for k, *_ in check(m, files))
    bad = []
    for kind, brk in breaks.items():
        c = copy.deepcopy(m); brk(c)
        clean = {"matrix": lm.render(m)}
        n = sum(k == kind for k, *_ in check(c, clean if kind == "stale or missing matrix" else files))
        ok = n > (0 if kind == "stale or missing matrix" else base[kind])
        print(f"{'ok  ' if ok else 'FAIL'} {kind}")
        if not ok: bad.append(kind)
    print(f"self-test: {len(breaks) - len(bad)} of {len(breaks)} checks fire")
    return 1 if bad else 0


def main():
    m = lm.model()
    files = {str(p): (p.read_text() if p.exists() else None) for p in (lm.LOCAL, lm.UKE)}
    if "--self-test" in sys.argv: return self_test(m, files)
    found = check(m, files)
    counts = collections.Counter(k for k, *_ in found)
    print(f"{len(m['pages'])} landing pages checked")
    for k, n in counts.most_common(): print(f"  {n:4d}  {'(report) ' if k in WARN else ''}{k}")
    for k in counts:
        print(f"\n== {k}")
        for _, where, text in [f for f in found if f[0] == k]: print(f"  {where}  {text}")
    faults = sum(n for k, n in counts.items() if k not in WARN)
    print(f"\n{faults} faults, {sum(counts.values()) - faults} reported only")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
