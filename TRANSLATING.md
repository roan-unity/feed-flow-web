# Translating the site

English is the one source. Every other language is a file, `content/i18n/<lang>.json`, built by one engine
(`scripts/lang_pages.py`, settings per language in `scripts/lang_config.py`, completeness check in `scripts/i18n.py`).
Run everything with Python 3.12: `~/.local/bin/python3.12 scripts/build-content.py`, then `scripts/stamp-assets.py`.

## What is translated

Everything the engine builds, keyed by the English page slug: feature pages, **every guide** (`guides/...`), **every comparison**
(`compare`, `compare/...`), the questions page and its Q&A (`questions`, `groups`, `qa_ui`), and the roadmap. The English side:
`scripts/build-content.py` (PAGES), `scripts/articles/` (guides), `scripts/compare_pages.py`, `scripts/knowledge_pages.py`,
`content/questions.json`, `roadmap.json`. Not covered yet: tools (`tool_pages.py`, `percentile_pages.py`) and the per-country landing pages
(`intl_pages.py`, `nordic_pages.py`); those keep their own builders.

## Languages

`i18n.TARGETS` lists the app's languages: es, pt (Brazilian, `pt-BR`, path `/pt`), fr, de, it, nl, pl, sv, nb (path `/no`), da, fi.
`i18n.LANGS` lists the **enabled** ones. Only enabled languages can fail the build, so a language can be written over several
sessions and switched on when complete.

## See what is missing or stale

```
FF_I18N_CMD=status python3 scripts/build-content.py          # every enabled language
FF_I18N_CMD=status:pt python3 scripts/build-content.py       # a language that is not enabled yet
```
MISSING = an English page/question/roadmap item with no entry. STALE = the English changed after it was translated
(each entry stores `src`, a hash of the English it came from). A new English guide or comparison shows up as MISSING for every
enabled language and **stops the build** until it is translated.

## Add a language (example: pt)

1. Copy the `es` block in `scripts/lang_config.py` to `pt`: `hreflang` (`pt-BR`), `html`, `ui` (the key in `L`, same as the code), `home` (`/pt`),
   `en_mark`, nav, menu, footer, `guide_meta`, `guides` (slug + copy of the guides index), `compare_slug`, `url_extra`, date format.
2. Create `content/i18n/pt.json`: `{"lang": "pt", "months": [...12 names...], "questions": {}, "groups": {}, "qa_ui": {}, "guide_ui": {}, "pages": {}, "roadmap": {}}`
   and fill it from the English, using `content/i18n/es.json` as the shape. A page entry has its **own translated `slug`**
   (for example `pt/guias/agua-para-bebes`; English slugs are also fine), `title`, `description`, `eyebrow`, `h1`, `intro`, `alt`, `body`,
   `faqs` (same count as English), `related` (a map `{English link: translated label}` with exactly the English links), `queries`,
   and for guides `hero_alt`. Write links in the body with English paths; the build remaps them to the translated page, and marks links
   that still lead to English pages with `en_mark`.
3. Stamp what you translated, once you have read it through: `FF_I18N_CMD=stamp:pt:<id,id,...>` (ids are the English slugs, `questions`, `roadmap`,
   question ids...) or `stamp:pt:all`.
4. Add the code to `LANGS` in `scripts/i18n.py`. Build. The engine writes `/pt/...` pages, hreflang on every version of every page
   (each page lists every language version that exists plus `x-default` = English), the language switcher, the sitemap entries and the `llms.txt` block.
5. Run `scripts/stamp-assets.py`, commit the generated HTML with the sources.

## The words around every guide

`guide_ui` in `content/i18n/<lang>.json` holds the help block ("When to get help"), its folded list of pages, the app line and the note at the end of
the Sources section. The English is `GUIDE_UI_EN` in `scripts/build-content.py`; a missing string stops the build, a changed English one shows as STALE
(`stamp:<lang>:guide_ui`). The linked pages are the English ones in every language. The emergency
numbers are not: a translation never says 911 or 999 to a reader elsewhere. It says "your local emergency number" and names a country with its number only when
someone has read that number on the country's official page (or the European Commission's page on 112). US services such as 988 are marked as US services. `sources_note` is legal text: a new or
changed translation needs the founder's approval before it goes live. A guide's `faqs` follow the questions the English page shows (`en_only.faqs` where it exists).

## When English changes

Edit the English source, build: the entries that no longer match are listed as STALE. Update the translation, then
`FF_I18N_CMD=stamp:<lang>:<id>`. `FF_I18N_ALLOW_STALE=1` turns stale into a warning for a local preview (missing stays an error).

## Guide illustrations

A guide shows its drawing when `images/guides/<slug>-1200.webp` exists (`-800.webp` is used for small screens when present), for the
English page and every translation, with no code change. Alt text: `images/guides/alts.json`, `{"<slug>": {"en": "...", "es": "..."}}`
(or `hero_alt` in a translation); without one the image is treated as decorative.

## House rules for the text

Facts, numbers and named sources stay exactly as in English. No Free/Premium tier lists in feature copy, no user counts, no features the app does not have
(`releases.json`, `not_in_app`). No em dash, no "3 a.m.", plain warm language in the reader's own register. Spanish is Mexican, with tú.

## Norwegian (nb, path /no) and the older landing pages

Norwegian runs on the engine like the others (config key `nb`, pages `/no/...`, ui `nb`). The older hand-made pages keep their URLs and are not engine pages:
`no.html` (derived from index.html by `scripts/make-no-home.py`), `/no/matingslogg` (nordic_pages.py), `/no/hjelp/...`; the landing pages `/fr /pl /sv /da` come from intl_pages.py / nordic_pages.py. They get the engine's header and footer
and a grid of the translated pages (`home_section`). `no.html` is not in PAGES, so build-content.py writes that grid into it between `<!--ff:engine-grid-->` markers; re-run the build after `make-no-home.py`.
Accessibility labels for engine languages that have no UI block of their own live in `EXTRA_UI` (intl_pages.py).

## Glossary (one word per concept per language)

`content/i18n/glossary.json` is the term list. English is the master and the app decides every key term: the canon is
`specs/GLOSSARY.md` in the app repo and the app String Catalog (`MilkLogger/Localizable.xcstrings`, ff-167). Each concept has
`terms` (the word per language, from the app), `wrong` (variants the build warns about), `site_chosen` (languages where the app has no
word or its word is not right for the market) and `registers` (du, tu, vous and so on, as the app uses them). `long_forms` lists
accepted longer words in running text, for example Norwegian "morsmelkerstatning" for the label "Erstatning".

- Translating or editing a language file: look every key term up in the glossary first, never choose a second word.
- The build prints `glossary[lang] warning: ...` for a recorded wrong variant. It only warns (`scripts/i18n.py`, `glossary_warnings`).
- Found a new drifting word? Add it to the concept's `wrong` list for that language and fix the text. A concept the app lacks: add it with the
  site-chosen word and tell the app team so the app can adopt it.
- Site-chosen so far: pt nap = soneca, pt poop = cocô, pt asleep = dormindo (the app has the European sesta, cocó, a dormir) and da poop = afføring
  (the app section says "Lort", which means dirt).
