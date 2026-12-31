#!/usr/bin/env python3
"""Release of 2027-01-01: the guides, the guide indexes and the question pages (12 languages) from prep/site-cleanup-en.

The texts were written, translated and checked on the preparation branch, which also holds pages that wait for app 1.69.0.
This script takes only the finished pages of this set and puts them in the live site's own frame:

- text, head and structured data: the preparation branch, at the commit in PREP
- header, footer, free-to-log line, closing download box, app screenshots, price answers: the live page at BASE
- sentences that are true only from app 1.69.0: removed whole (REMOVE), or the live answer is kept (KEEP_LIVE)

Nothing is rewritten. content/seo-release-pages.json lists the pages; scripts/build-content.py leaves them alone.
Drop this script, that list and the guard in build-content.py when the preparation branch goes live.
"""
import hashlib, html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREP, BASE = "6acebdc6", "b8c300cd"
GUIDES = {"en": "guides", "da": "da/guider", "de": "de/ratgeber", "es": "es/guias", "fi": "fi/oppaat", "fr": "fr/guides", "it": "it/guide",
          "nl": "nl/gidsen", "nb": "no/guider", "pl": "pl/poradniki", "pt": "pt/guias", "sv": "sv/guider"}
QUESTIONS = {"en": "questions", "da": "da/sporgsmal-og-svar", "de": "de/fragen-und-antworten", "es": "es/preguntas-frecuentes", "fi": "fi/usein-kysytyt-kysymykset",
             "fr": "fr/questions", "it": "it/domande-frequenti", "nl": "nl/veelgestelde-vragen", "nb": "no/sporsmal-og-svar", "pl": "pl/pytania-i-odpowiedzi",
             "pt": "pt/perguntas-e-respostas", "sv": "sv/vanliga-fragor"}

# English guide -> {number of the text block in <main>: sentences to remove}. The translations have the same blocks and sentences;
# SHIFT names the few where a translator split a sentence in two.
REMOVE = {
    "allergen-reaction-diary": {30: [0]},                    # reactions: free for all from 1.69.0, in 1.68.2 only the first
    "baby-spit-up-or-reflux": {43: [1, 3]},                  # tap a log item for comment, tag and flag: 1.69.0
    "how-much-do-babies-sleep": {37: [0, 6]},                # slide to end a sleep; own entries open on every day: 1.69.0
    "how-often-to-pump": {41: [4]},                          # own entries
    "should-you-wake-a-sleeping-baby-to-feed": {49: [2, 4]}, # slide for a waking; own entries
    "why-track-baby-diapers": {67: [2]},                     # own entries
    "why-track-baby-sleep": {38: [0], 39: [0], 60: [0], 66: [2]},  # slide; own entries
}
SHIFT = {("baby-spit-up-or-reflux", "de"): [1, 2, 4], ("baby-spit-up-or-reflux", "nl"): [1, 2, 4], ("should-you-wake-a-sleeping-baby-to-feed", "de"): [3, 5]}
# English questions whose live answer stays: the price and purchase answers, and answers that describe 1.69.0.
KEEP_LIVE = ["free", "restore-purchase", "export", "sleep", "night-wakings"]
DROP_IN_ANSWER = {
    "reinstall": "Download my data in Settings gives you a file with what you typed in, but the app cannot read that file back in.",
    "night-look-back": "Your own entries stay open on every day.",
    "night-wakings": "This arrived in version 1.68.0.",
}
NEW_PICTURE = re.compile(r"/screens/(guides|site)/|/screens/how/vitamin-d-card")  # captured from 1.69.0
NO_PICTURE = "01-safe-bottle"  # the frame prints the word SAFE

BLOCK = re.compile(r"<(p|li|h[1-6]|figcaption|summary|div|td|strong)\b[^>]*>((?:(?!</?(?:p|li|ul|div|h[1-6]|table|section|figure)\b).)*)</\1>", re.S)
log = []


def show(ref, path):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], capture_output=True, check=True).stdout


def files(ref, folder):
    out = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "--name-only", ref, folder + "/"], capture_output=True, text=True, check=True).stdout
    return [f for f in out.split() if f.endswith(".html")]


def sub1(pattern, text, new, where, flags=re.S):
    text, n = re.subn(pattern, lambda m: new, text, flags=flags)
    if n != 1:
        sys.exit(f"{where}: {n} matches for {pattern[:60]}")
    return text


def grab(pattern, text, where):
    found = re.findall(pattern, text, re.S)
    if len(found) != 1:
        sys.exit(f"{where}: {len(found)} matches for {pattern[:60]}")
    return found[0]


def walk(node, change):
    if isinstance(node, dict):
        return {k: walk(v, change) for k, v in node.items()}
    if isinstance(node, list):
        return [walk(v, change) for v in node]
    return change(node) if isinstance(node, str) else node


def ld(text, change):
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', text, re.S)
    return text[:m.start(2)] + json.dumps(walk(json.loads(m[2]), change), ensure_ascii=False) + text[m.end(2):]


def plain(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def drop_sentences(text, blocks, page, shifted):
    found = list(BLOCK.finditer(text, text.index("<main")))
    for number, wanted in sorted(blocks.items(), reverse=True):
        m = found[number]
        parts = re.split(r"((?<=[.?!])\s+(?=[^\s]))", m[2].strip())
        for i in sorted(shifted or wanted, reverse=True):
            sentence = parts[2 * i]
            if "<" in sentence:
                sys.exit(f"{page}: a tag in the sentence {sentence[:80]}")
            log.append((page, plain(sentence)))
            del parts[2 * i:2 * i + 2]
            text_ld = plain(sentence)
            text = ld(text, lambda s: s.replace(text_ld + " ", "").replace(" " + text_ld, ""))
            found = list(BLOCK.finditer(text, text.index("<main")))
            m = found[number]
        text = text[:m.start(2)] + "".join(parts) + text[m.end(2):]
    return text


def answer(text, qid, where):
    m = re.search(rf'<details id="{qid}"[^>]*>\s*<summary>.*?</summary>\s*<div>(.*?)</div>\s*</details>', text, re.S)
    if not m:
        sys.exit(f"{where}: no answer {qid}")
    return m


def build(lang, page, css):
    live, text = show(BASE, page).decode(), show(PREP, page).decode()
    slug = Path(page).stem
    for pattern in (r"<header\b.*?</header>", r"<footer\b.*?</footer>", r'<div class="cta-banner">.*?</div>\s*(?=</div>\s*</section>\s*</main>)'):
        text = sub1(pattern, text, grab(f"({pattern})", live, page), page)
    pattern = r'<link rel="stylesheet" href="/site\.css[^"]*">'
    text = sub1(pattern, text, grab(f"({pattern})", live, page) + f'<link rel="stylesheet" href="/guides.css?v={css}">', page)
    # the free-to-log line under the first button
    live_line = re.search(r'<p class="meta">.*?</p>', live[live.index('class="hero-cta"'):], re.S)[0]
    at = text.index('class="hero-cta"')
    text = text[:at] + re.sub(r'<p class="meta">.*?</p>', lambda m: live_line, text[at:], count=1, flags=re.S)
    # app pictures: the ones the live page already shows, or none
    figure = r'<figure class="shot(?: guide-shot)?"[^>]*>.*?</figure>'
    mine, theirs = re.search(figure, text, re.S), re.search(figure, live, re.S)
    if mine:
        lead = "guide-shot" not in mine[0]
        keep = theirs[0] if theirs and NO_PICTURE not in theirs[0] else ""
        if lead:  # the picture beside the title: only the picture itself changes
            if not keep:
                sys.exit(f"{page}: no live picture for the top of the page")
            keep = re.sub(r"<img [^>]*>", lambda m: re.search(r"<img [^>]*>", keep)[0].replace('loading="lazy"', 'fetchpriority="high"'), mine[0])
        old, new = ((re.findall(r'src="([^"?]+)', x) or ["none"])[0] for x in (mine[0], keep))
        if old != new:
            log.append((page, f"PICTURE {old} -> {new}"))
        text = text.replace(mine[0], keep)
    live_image = {n["@id"]: n.get("image") for n in json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', live, re.S)[1])["@graph"] if "@id" in n}
    text = ld(text, lambda s: live_image.get(f"https://tryfeedflow.app/{page.removesuffix('.html')}#page") if NEW_PICTURE.search(s) and s.startswith("https://") else s)
    shared = re.search(r'<meta property="og:image" content="([^"]+)">', text)[1]
    text = ld(text, lambda s: shared if s.startswith("https://") and NO_PICTURE in s else s)
    if "tryfeedflow.app/og.png" in text:  # the shared picture stays the live one, so its description does too
        source = live if "tryfeedflow.app/og.png" in live else show(BASE, QUESTIONS[lang] + ".html").decode()
        for pattern in (r'<meta property="og:image:alt" content="[^"]*">', r'<meta name="twitter:image:alt" content="[^"]*">'):
            text = sub1(pattern, text, grab(f"({pattern})", source, page), page)
    en = slug if lang == "en" else re.search(r'hreflang="en" href="https://tryfeedflow\.app/([^"]+)"', text)[1].split("/")[-1]
    if en in REMOVE:
        text = drop_sentences(text, REMOVE[en], page, SHIFT.get((en, lang)))
    if page == "questions.html":
        for qid in KEEP_LIVE:
            a, b = answer(text, qid, page), answer(live, qid, page)
            old, new = plain(a[1]), plain(b[1])
            text = text[:a.start(1)] + b[1] + text[a.end(1):]
            text = ld(text, lambda s: new if plain(s) == old else s)
            log.append((page, f"LIVE ANSWER KEPT: {qid}"))
        for qid, sentence in DROP_IN_ANSWER.items():
            a = answer(text, qid, page)
            raw = html.escape(sentence)
            if raw not in a[1]:
                sys.exit(f"{page}: {qid} has no such sentence")
            text = text[:a.start(1)] + a[1].replace(" " + raw, "") + text[a.end(1):]
            text = ld(text, lambda s: s.replace(" " + sentence, ""))
            log.append((page, sentence))
    if page == "resources.html":  # the list in the structured data names the live pages as the live pages name themselves
        def library(graph):
            for node in graph["@graph"]:
                if node.get("@type") == "ItemList":
                    items = []
                    for item in node["itemListElement"]:
                        path = ROOT / (item["url"].split("tryfeedflow.app/")[1] + ".html")
                        if path.is_file():
                            title = html.unescape(re.search(r"<title>(.*?)</title>", path.read_text(encoding="utf-8"), re.S)[1])
                            items.append({**item, "position": len(items) + 1, "name": title.rsplit(" | ", 1)[0]})
                    node["itemListElement"] = items
            return graph
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', text, re.S)
        text = text[:m.start(2)] + json.dumps(library(json.loads(m[2])), ensure_ascii=False) + text[m.end(2):]
    (ROOT / page).write_text(text, encoding="utf-8")


def main():
    css = hashlib.sha1((ROOT / "guides.css").read_bytes()).hexdigest()[:8]
    pages = []
    for lang, folder in GUIDES.items():
        for page in files(PREP, folder):
            build(lang, page, css); pages.append(page)
    for lang, folder in GUIDES.items():
        for page in ("resources.html" if lang == "en" else folder + ".html", QUESTIONS[lang] + ".html"):
            build(lang, page, css); pages.append(page)
    (ROOT / "content" / "seo-release-pages.json").write_text(json.dumps({"from": PREP, "pages": sorted(pages)}, indent=1) + "\n", encoding="utf-8")
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text("\n".join(f"{p}\t{w}" for p, w in log) + "\n", encoding="utf-8")
    print(f"{len(pages)} pages, {len(log)} notes")


main()
