"""Translations of the site, one file per language (2026-12-12).

content/i18n/<lang>.json holds everything that is not English. The English side stays the one source:
  - content/questions.json          every question and answer, by id
  - roadmap.json                    what is coming, by id
  - the page dicts in build-content.py / knowledge_pages.py / question_pages.py   feature pages, by English slug

A translation entry carries "src", a short hash of the English text it was translated from. The build FAILS, naming
every id, when an English entry has no translation or when the English changed after it was translated (stale).
The builder is scripts/lang_pages.py, one for every language; settings per language are in scripts/lang_config.py.
Adding a language: TRANSLATING.md.

Commands (run from the repo root):
  FF_I18N_CMD=status python3 scripts/build-content.py        list what is missing or stale for every language
  FF_I18N_CMD=stamp:es:sleep-tracker,android python3 scripts/build-content.py
        record that those ids now match the current English (do this only after translating them)
  FF_I18N_CMD=stamp:es:all    stamp everything (only to adopt a file you have read through)
  FF_I18N_CMD=status:pt       the same list for a language that is not enabled yet (while its file is being written)
FF_I18N_ALLOW_STALE=1 turns "stale" from an error into a warning (missing stays an error).
"""
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "content" / "i18n"
LANGS = ("es", "de", "fr", "pl", "pt", "it", "sv", "nl", "nb", "da", "fi")  # ENABLED languages: built from DIR/<lang>.json, and the build fails until each is complete
TARGETS = ("es", "pt", "fr", "de", "it", "nl", "pl", "sv", "nb", "da", "fi")  # the app's own languages; enable one by moving it into LANGS

# English pages that have no translated twin on purpose, or not yet. Exempt = never expected. Backlog = expected, warned about.
# The landing pages (content/landing-pages.json) exist in these languages only so far; their translations are the "landing" table of content/i18n/<lang>.json.
LANDING_LANGS = ("es", "fr", "de", "pt")  # a page can add more with "extra_langs" in content/landing-pages.json
EXEMPT_PREFIXES = ("tools/", "no/", "resources")  # tools live in tool_pages; /resources is the guides index each language builds itself
EXEMPT_SLUGS = {"sv", "da", "de", "es", "fi", "fr", "it", "nl", "pl", "pt"}
BACKLOG = {}  # {lang: {English slugs}}: pages expected but not blocking the build yet (empty is the goal)


def digest(*parts):
    return hashlib.sha256("␟".join(str(p) for p in parts).encode("utf-8")).hexdigest()[:10]


def load(lang):
    path = DIR / f"{lang}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save(lang, data):
    (DIR / f"{lang}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# The "en_only" replacements the translations must follow. "alt", "related" and the picture fields are left out: a
# translated page keeps its own picture and links (scripts/build-content.py, where en_only is merged).
EN_ONLY_TEXT = ("title", "description", "eyebrow", "h1", "intro", "body", "faqs", "meta", "tiers")


def page_source(page):
    """Hash of the English text of one feature page. 'hash_body' replaces the body when it embeds generated lists.
    A page's "en_only" text replaces its base text on the English page, so it is hashed in its place."""
    page = {**page, **{k: v for k, v in (page.get("en_only") or {}).items() if k in EN_ONLY_TEXT}}
    body = page["hash_body"] if "hash_body" in page else page["body"]
    faqs = [] if page.get("hash_body") == "" else page["faqs"]  # the questions page: its Q&A are hashed one by one
    return digest(page["title"], page["description"], page["eyebrow"], page["h1"], page["intro"], page["alt"], body,
                  json.dumps(faqs, ensure_ascii=False), json.dumps(page["related"], ensure_ascii=False))


def question_source(row):
    return digest(row["q"], row["a"], row["group_name"])


def roadmap_source(item):
    return digest(item["title"], item.get("detail", ""), item.get("link_label", ""))


def ui_source(ui):
    return digest(json.dumps(ui, ensure_ascii=False, sort_keys=True))


def landing_source(page, family_alt=""):
    """Hash of the English text of one landing page (working notes and frame ids left out), plus its family photo alt text."""
    skip = {"unv", "note", "frame", "page_unv", "use", "slides", "extra_langs"}

    def clean(obj):
        if isinstance(obj, dict):
            return {k: clean(v) for k, v in obj.items() if k not in skip}
        if isinstance(obj, list):
            return [clean(v) for v in obj]
        return obj
    return digest(json.dumps(clean(page), ensure_ascii=False, sort_keys=True), family_alt)


def extra_landing_langs(slug):
    data = json.loads((ROOT / "content" / "landing-pages.json").read_text(encoding="utf-8"))
    return next((p.get("extra_langs", []) for p in data["pages"] if p["slug"] == slug), [])


def english_landing_sources():
    data = json.loads((ROOT / "content" / "landing-pages.json").read_text(encoding="utf-8"))
    family = json.loads((ROOT / "content" / "landing-images.json").read_text(encoding="utf-8")).get("family", {})
    return {p["slug"]: landing_source(p, family.get(p["slug"], {}).get("alt", "")) for p in data["pages"]}


def english_sources(pages_en, questions, roadmap_items, qa_ui, guide_ui):
    """{kind: {id: hash}} for everything translatable."""
    pages = {}
    for page in pages_en:
        if page.get("lang", "en") != "en" or page["slug"].startswith(EXEMPT_PREFIXES) or page["slug"] in EXEMPT_SLUGS:
            continue
        pages[page["slug"]] = page_source(page)
    return {
        "pages": pages,
        "questions": {r["id"]: question_source(r) for r in questions},
        "roadmap": {c["id"]: roadmap_source(c) for c in roadmap_items},
        "qa_ui": {"all": ui_source(qa_ui)},
        "guide_ui": {"all": ui_source(guide_ui)},
        "landing": english_landing_sources(),
    }


_UI_NAME = {"qa_ui": "qa_ui (the strings around the question list)", "guide_ui": "guide_ui (the help block, app line and sources note of every guide)"}
_KIND_NAME = {"roadmap": "roadmap item", "landing": "landing page"}


def problems(lang, sources):
    """(missing, stale) lists of 'kind id' strings for one language."""
    data = load(lang)
    missing, stale = [], []
    for kind, ids in sources.items():
        have = data.get(kind, {})
        for ident, src in ids.items():
            if kind == "landing" and lang not in LANDING_LANGS and lang not in extra_landing_langs(ident):
                continue
            if kind == "pages" and ident in BACKLOG.get(lang, ()):
                continue
            if kind in _UI_NAME:
                entry = data.get(kind)
                if not entry:
                    missing.append(_UI_NAME[kind])
                elif entry.get("src") != src:
                    stale.append(_UI_NAME[kind])
                continue
            entry = have.get(ident)
            if not entry:
                missing.append(f"{_KIND_NAME.get(kind, kind[:-1])} {ident}")
            elif entry.get("src") != src:
                stale.append(f"{_KIND_NAME.get(kind, kind[:-1])} {ident}")
    return missing, stale


def check(sources):
    """Called by the build. Exits with a clear message when a language is incomplete."""
    failed = False
    for lang in LANGS:
        missing, stale = problems(lang, sources)
        if os.environ.get("FF_I18N_ALLOW_STALE"):
            for item in stale:
                print(f"i18n[{lang}] warning, English changed after translation: {item}")
            stale = []
        if missing or stale:
            failed = True
            print(f"\ni18n[{lang}]: the build stops, the {lang} site would be out of step with the English one.", file=sys.stderr)
            for item in missing:
                print(f"  MISSING   {item}: no translation in content/i18n/{lang}.json", file=sys.stderr)
            for item in stale:
                print(f"  STALE     {item}: the English changed after it was translated", file=sys.stderr)
            print(f"  Translate these, then record them with: FF_I18N_CMD=stamp:{lang}:<id,id> python3 scripts/build-content.py", file=sys.stderr)
        backlog = sorted(BACKLOG.get(lang, ()))
        if backlog:
            print(f"i18n[{lang}] backlog (English pages without a {lang} twin yet): {', '.join(backlog)}")
    glossary_warnings()
    if failed:
        sys.exit(2)


def _glossary_texts(obj):
    """Every translated string of a language file, tags removed (slugs and hashes skipped)."""
    import re
    if isinstance(obj, str):
        yield re.sub(r"<[^>]+>", " ", obj)
    elif isinstance(obj, dict):
        for key, value in obj.items():
            if key not in ("src", "slug", "lang", "months"):
                yield from _glossary_texts(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from _glossary_texts(value)


def glossary_warnings():
    """content/i18n/glossary.json lists one word per concept per language plus known wrong variants.
    Prints a WARNING (never fails the build) for each wrong variant found in an enabled language's file."""
    import re
    path = DIR / "glossary.json"
    if not path.exists():
        return
    glossary = json.loads(path.read_text(encoding="utf-8"))
    for lang in LANGS:
        file = DIR / f"{lang}.json"
        if not file.exists():
            continue
        text = "\n".join(_glossary_texts(json.loads(file.read_text(encoding="utf-8")))).lower()
        for cid, concept in glossary["concepts"].items():
            for wrong in concept.get("wrong", {}).get(lang, []):
                hits = len(re.findall(r"(?<![\w-])" + re.escape(wrong.lower()), text))
                if hits:
                    print(f"glossary[{lang}] warning: '{wrong}' x{hits}, use '{concept['terms'][lang]}' ({cid})", file=sys.stderr)


def command(cmd, sources):
    """FF_I18N_CMD handler: status | stamp:<lang>:<id,id|all>."""
    if cmd == "status" or cmd.startswith("status:"):
        for lang in (LANGS if cmd == "status" else cmd.split(":", 1)[1].split(",")):
            missing, stale = problems(lang, sources)
            print(f"[{lang}] missing {len(missing)}, stale {len(stale)}")
            for item in missing:
                print("  MISSING", item)
            for item in stale:
                print("  STALE  ", item)
        return
    if cmd.startswith("stamp:"):
        _, lang, ids = cmd.split(":", 2)
        data = load(lang)
        wanted = None if ids == "all" else set(ids.split(","))
        done = 0
        for kind, table in sources.items():
            if kind in _UI_NAME:
                if data.get(kind) and (wanted is None or kind in wanted):
                    data[kind]["src"] = table["all"]
                    done += 1
                continue
            for ident, src in table.items():
                entry = data.get(kind, {}).get(ident)
                if entry and (wanted is None or ident in wanted):
                    entry["src"] = src
                    done += 1
        save(lang, data)
        print(f"stamped {done} entries in content/i18n/{lang}.json")
        return
    sys.exit(f"unknown FF_I18N_CMD: {cmd}")
