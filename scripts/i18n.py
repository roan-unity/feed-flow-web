"""Translations of the site, one file per language (2026-12-12).

content/i18n/<lang>.json holds everything that is not English. The English side stays the one source:
  - content/questions.json          every question and answer, by id
  - roadmap.json                    what is coming, by id
  - the page dicts in build-content.py / knowledge_pages.py / question_pages.py   feature pages, by English slug

A translation entry carries "src", a short hash of the English text it was translated from. The build FAILS, naming
every id, when an English entry has no translation or when the English changed after it was translated (stale).
Adding a language is adding content/i18n/<lang>.json and a builder that reads it (es_pages.py is the pattern).

Commands (run from the repo root):
  FF_I18N_CMD=status python3 scripts/build-content.py        list what is missing or stale for every language
  FF_I18N_CMD=stamp:es:sleep-tracker,android python3 scripts/build-content.py
        record that those ids now match the current English (do this only after translating them)
  FF_I18N_CMD=stamp:es:all    stamp everything (only to adopt a file you have read through)
FF_I18N_ALLOW_STALE=1 turns "stale" from an error into a warning (missing stays an error).
"""
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "content" / "i18n"
LANGS = ("es",)  # languages that are built from DIR/<lang>.json and must be complete

# English pages that have no translated twin on purpose, or not yet. Exempt = never expected. Backlog = expected, warned about.
EXEMPT_PREFIXES = ("compare", "tools/", "no/", "resources")  # compare/ has its own builder; tools live in tool_pages; /resources is es/guias
EXEMPT_SLUGS = {"sv", "da", "de", "es", "fi", "fr", "it", "nl", "pl", "pt"}
BACKLOG = {"es": {"guides/formula-safety", "guides/who-growth-percentiles", "guides/allergen-reaction-diary", "guides/vitamin-d-for-babies", "guides/should-you-use-a-feeding-tracker"}}


def digest(*parts):
    return hashlib.sha256("␟".join(str(p) for p in parts).encode("utf-8")).hexdigest()[:10]


def load(lang):
    path = DIR / f"{lang}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save(lang, data):
    (DIR / f"{lang}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def page_source(page):
    """Hash of the English text of one feature page. 'hash_body' replaces the body when it embeds generated lists."""
    body = page["hash_body"] if "hash_body" in page else page["body"]
    faqs = [] if page.get("hash_body") == "" else page["faqs"]  # the questions page: its Q&A are hashed one by one
    return digest(page["title"], page["description"], page["eyebrow"], page["h1"], page["intro"], page["alt"], body,
                  json.dumps(faqs, ensure_ascii=False), json.dumps(page["related"], ensure_ascii=False))


def question_source(row):
    return digest(row["q"], row["a"], row["group_name"])


def roadmap_source(item):
    return digest(item["title"], item.get("detail", ""), item.get("link_label", ""))


def qa_ui_source(ui):
    return digest(json.dumps(ui, ensure_ascii=False, sort_keys=True))


def english_sources(pages_en, questions, roadmap_items, qa_ui):
    """{kind: {id: hash}} for everything translatable."""
    pages = {}
    for page in pages_en:
        if page.get("lang", "en") != "en" or page["slug"].startswith(EXEMPT_PREFIXES) or page["slug"] in EXEMPT_SLUGS:
            continue
        if page.get("es_twin") or any(page["slug"] in later for later in BACKLOG.values()):
            continue  # the long guides have their own Spanish set (article_pages.ES_ARTICLES); five more are on the backlog
        pages[page["slug"]] = page_source(page)
    return {
        "pages": pages,
        "questions": {r["id"]: question_source(r) for r in questions},
        "roadmap": {c["id"]: roadmap_source(c) for c in roadmap_items},
        "qa_ui": {"all": qa_ui_source(qa_ui)},
    }


def problems(lang, sources, legacy_pages=()):
    """(missing, stale) lists of 'kind id' strings for one language. legacy_pages: English slugs translated outside the JSON."""
    data = load(lang)
    missing, stale = [], []
    for kind, ids in sources.items():
        have = data.get(kind, {})
        for ident, src in ids.items():
            if kind == "pages" and ident in legacy_pages:
                continue
            if kind == "qa_ui":
                entry = data.get("qa_ui")
                if not entry:
                    missing.append("qa_ui (the strings around the question list)")
                elif entry.get("src") != src:
                    stale.append("qa_ui (the strings around the question list)")
                continue
            entry = have.get(ident)
            if not entry:
                missing.append(f"{kind[:-1] if kind != 'roadmap' else 'roadmap item'} {ident}")
            elif entry.get("src") != src:
                stale.append(f"{kind[:-1] if kind != 'roadmap' else 'roadmap item'} {ident}")
    return missing, stale


def check(sources, legacy_pages=()):
    """Called by the build. Exits with a clear message when a language is incomplete."""
    failed = False
    for lang in LANGS:
        missing, stale = problems(lang, sources, legacy_pages)
        if os.environ.get("FF_I18N_ALLOW_STALE"):
            for item in stale:
                print(f"i18n[{lang}] warning, English changed after translation: {item}")
            stale = []
        if missing or stale:
            failed = True
            print(f"\ni18n[{lang}]: the build stops, the Spanish site would be out of step with the English one." if lang == "es" else f"\ni18n[{lang}]: the build stops.", file=sys.stderr)
            for item in missing:
                print(f"  MISSING   {item}: no translation in content/i18n/{lang}.json", file=sys.stderr)
            for item in stale:
                print(f"  STALE     {item}: the English changed after it was translated", file=sys.stderr)
            print(f"  Translate these, then record them with: FF_I18N_CMD=stamp:{lang}:<id,id> python3 scripts/build-content.py", file=sys.stderr)
        backlog = sorted(BACKLOG.get(lang, ()))
        if backlog:
            print(f"i18n[{lang}] backlog (English pages without a {lang} twin yet): {', '.join(backlog)}")
    if failed:
        sys.exit(2)


def command(cmd, sources, legacy_pages=()):
    """FF_I18N_CMD handler: status | stamp:<lang>:<id,id|all>."""
    if cmd == "status":
        for lang in LANGS:
            missing, stale = problems(lang, sources, legacy_pages)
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
            if kind == "qa_ui":
                if data.get("qa_ui") and (wanted is None or "qa_ui" in wanted):
                    data["qa_ui"]["src"] = table["all"]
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
