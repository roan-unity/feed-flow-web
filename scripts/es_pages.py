"""Spanish feature, compare and FAQ pages under /es/ (2026-11-27, Robin: "Let's add Spanish first").

Where the Spanish lives (2026-12-12): content/i18n/es.json, keyed by the English page slug, question id and roadmap id
(see scripts/i18n.py: the build fails when an English entry has no Spanish or changed after it was translated). The
compare pages are the one exception: scripts/pages-es/<name>.json + <name>.body.html, one pair per page, each a full
translation of one English page ("translation_of" holds the English slug), owned by compare_pages.py's builder.
Facts must stay identical to the English page. Image fields are inherited from the English page unless the translation
names its own (the printable log shows the Spanish sheet).

Links are written with the English paths in the source files and remapped here, so a link always lands on the
Spanish page when one exists. A link that still leads to an English page says so ("en inglés").
"""
from pathlib import Path
import json
import re
import sys

import i18n

DIR = Path(__file__).resolve().parent / "pages-es"
SITE = "https://tryfeedflow.app"
DATE = "2026-11-27"

# The questions page (content/questions.json) and its Spanish twin, generated from content/i18n/es.json.
FAQ_EN, FAQ_ES = "questions", "es/preguntas-frecuentes"
FAQ_TITLE = "Preguntas frecuentes sobre Feed Flow"

# Header and menu for every Spanish page. "{en}" is replaced by the English twin of the page being built.
DESKTOP_NAV_ES = [("feeding", "/es/alimentacion-con-formula", "Alimentación"), ("growth", "/es/crecimiento-y-desarrollo", "Crecimiento"),
                  ("health", "/es/salud-del-bebe", "Salud"), ("resources", "/es/guias", "Guías"), ("faq", "/es/preguntas-frecuentes", "Preguntas"), ("en", "{en}", "English")]
MENU_GROUPS_ES = [
    ("Alimentación", [("/es/alimentacion-con-formula", "Fórmula y biberones"), ("/es/lactancia-y-extraccion", "Lactancia y extracción"), ("/es/solidos-y-alergenos", "Sólidos y alérgenos")]),
    ("Crecimiento y salud", [("/es/crecimiento-y-desarrollo", "Crecimiento y desarrollo"), ("/es/salud-del-bebe", "Salud del bebé"), ("/es/informe-del-bebe", "Informe del bebé")]),
    ("Sueño, pañales y más", [("/es/sueno-del-bebe", "Sueño del bebé"), ("/es/registro-de-panales", "Registro de pañales"), ("/es/flowcast", "FlowCast"), ("/es/vitamina-d", "Vitamina D"), ("/es/cuenta-regresiva-del-biberon", "Cuenta regresiva del biberón")]),
    ("Guías y ayuda", [("/es/guias", "Guías"), ("/es/comparar", "Comparar apps"), ("/es/preguntas-frecuentes", "Preguntas frecuentes"), ("/es/novedades-y-proximamente", "Novedades y lo que viene"), ("/es/para-profesionales", "Para profesionales"), ("/es#printable", "Registro para imprimir")]),
    ("Idioma", [("/es", "Inicio en español"), ("{en}", "English")]),
]
FT_ES_HEADINGS = {"product": "Producto", "learn": "Aprende", "company": "Feed Flow", "languages": "Idiomas"}
# Footer links that have a Spanish page: English path -> (Spanish path, label). The rest keep their English label.
FT_ES = {
    "/formula-feeding": ("/es/alimentacion-con-formula", "Fórmula y biberones"),
    "/breastfeeding-pumping": ("/es/lactancia-y-extraccion", "Lactancia y extracción"),
    "/solids-allergens": ("/es/solidos-y-alergenos", "Sólidos y alérgenos"),
    "/growth-development": ("/es/crecimiento-y-desarrollo", "Crecimiento y desarrollo"),
    "/baby-health": ("/es/salud-del-bebe", "Salud del bebé"),
    "/baby-report": ("/es/informe-del-bebe", "Informe del bebé"),
    "/compare": ("/es/comparar", "Comparar apps"),
    "/questions": ("/es/preguntas-frecuentes", "Preguntas frecuentes"),
    "/tools/milk-timer": ("/es/herramientas/cuanto-dura-la-leche", "Cuánto dura la leche"),
    "/tools/baby-growth-percentile-calculator": ("/es/herramientas/calculadora-de-percentiles-del-bebe", "Calculadora de percentiles"),
}
_SVG = '<svg class="icon"'


def _read():
    """Legacy page pairs in pages-es/ (the compare pages)."""
    items = []
    for json_path in sorted(DIR.glob("*.json")):
        data = json.loads(json_path.read_text(encoding="utf-8"))
        body_path = json_path.with_name(json_path.name[: -len(".json")] + ".body.html")
        data["_body"] = body_path.read_text(encoding="utf-8").strip()
        items.append(data)
    return items


def legacy_slugs():
    """English slugs translated by a pages-es pair (not by content/i18n/es.json)."""
    return {json.loads(p.read_text(encoding="utf-8"))["translation_of"] for p in DIR.glob("*.json")}


def _spanish_date(iso):
    year, month, day = iso.split("-")
    months = i18n.load("es")["months"]
    return f"{int(day)} de {months[int(month) - 1]} de {year}"


def _i18n_items(by_slug):
    """The pages translated in content/i18n/es.json, in the same shape as a pages-es pair. Checks their structure against the English."""
    import knowledge_pages
    data = i18n.load("es")
    items = []
    for en_slug, tr in data.get("pages", {}).items():
        original = by_slug.get(en_slug)
        if original is None:
            sys.exit(f"i18n[es]: content/i18n/es.json has a page '{en_slug}' that no longer exists in English. Remove it.")
        if len(tr["faqs"]) != len(original["faqs"]):
            sys.exit(f"i18n[es]: page '{en_slug}' has {len(tr['faqs'])} questions in Spanish and {len(original['faqs'])} in English. Translate every one.")
        english_links = [link for link, _ in original["related"]]
        if set(tr["related"]) != set(english_links):
            sys.exit(f"i18n[es]: page '{en_slug}' related links differ from the English ones: {sorted(set(tr['related']) ^ set(english_links))}")
        item = {key: tr[key] for key in ("slug", "title", "description", "eyebrow", "h1", "intro", "alt")}
        item.update(translation_of=en_slug, faqs=tr["faqs"], related=[[link, tr["related"][link]] for link in english_links],
                    queries=tr.get("queries", []), nav=tr.get("nav"), _body=tr["body"].strip())
        for extra in ("image", "srcset", "active"):
            if tr.get(extra):
                item[extra] = tr[extra]
        if en_slug == "questions":
            rows, meta = knowledge_pages.qa_rows()
            missing = [gid for gid in {r["group"] for r in rows} if gid not in data.get("groups", {})]
            if missing:
                sys.exit(f"i18n[es]: topic names missing in content/i18n/es.json groups: {sorted(missing)}")
            body, pairs = knowledge_pages.qa_sections({"items": data["questions"], "groups": data["groups"]}, data["qa_ui"], _spanish_date(meta["updated"]))
            item["_body"] = body
            item["schema_faqs"] = pairs
        if en_slug == "roadmap":
            nxt, later = knowledge_pages.roadmap_lists(data["roadmap"], {"/for-professionals": "/es/para-profesionales"})
            item["_body"] = item["_body"].replace("@@NEXT@@", nxt).replace("@@LATER@@", later)
        items.append(item)
    return items


def build(pages_en, es_articles):
    """Returns (Spanish pages, queries, url map). Also sets the hreflang pair on each English twin."""
    by_slug = {page["slug"]: page for page in pages_en}
    items = _read() + _i18n_items(by_slug)
    url_map = {"/" + d["translation_of"]: "/" + d["slug"] for d in items}
    url_map["/" + FAQ_EN] = "/" + FAQ_ES
    url_map["/resources"] = "/es/guias"
    url_map["/tools/milk-timer"] = "/es/herramientas/cuanto-dura-la-leche"
    url_map["/tools/baby-growth-percentile-calculator"] = "/es/herramientas/calculadora-de-percentiles-del-bebe"
    for article in es_articles:
        if article.get("translation_of"):
            url_map["/" + article["translation_of"]] = "/" + article["slug"]

    def spanish(path):
        return url_map.get(path)

    def remap_anchor(match):
        head, path, frag, rest, text = match.group(1), match.group(2), match.group(3) or "", match.group(4), match.group(5)
        if spanish(path):
            return f'{head}{spanish(path)}{frag}{rest}{text}</a>'
        if path.startswith(("/printables/", "/examples/", "/es")):
            return match.group(0)
        mark = " (en inglés)"
        at = text.find(_SVG)
        text = (text[:at].rstrip() + mark + " " + text[at:]) if at >= 0 else text.rstrip() + mark
        return f'{head}{path}{frag}{rest}{text}</a>'

    pages, queries = [], {}
    for data in items:
        original = by_slug[data["translation_of"]]
        body = re.sub(r'(<a\b[^>]*?href=")(/[^"#]*)(#[^"]*)?("[^>]*>)(.*?)</a>', remap_anchor, data["_body"], flags=re.S)
        related = [(spanish(link) or link, label if (spanish(link) or link.startswith("/es")) else f"{label} (en inglés)") for link, label in data["related"]]
        pair = [("en", f"{SITE}/{original['slug']}"), ("es", f"{SITE}/{data['slug']}"), ("x-default", f"{SITE}/{original['slug']}")]
        page = {
            "slug": data["slug"], "file": data["slug"] + ".html", "lang": "es", "ui": "es", "es_page": True, "date": original.get("date") or DATE,
            "active": data.get("active") or original["active"], "translation_of": original["slug"], "hreflang": pair,
            "title": data["title"], "description": data["description"], "eyebrow": data["eyebrow"], "h1": data["h1"], "intro": data["intro"],
            "image": data.get("image") or original["image"], "srcset": data.get("srcset") or original["srcset"], "width": original["width"], "height": original["height"], "alt": data["alt"],
            "body": body, "faqs": [tuple(item) for item in data["faqs"]], "related": related,
        }
        if original.get("compare"):
            page["compare"] = True
        if data.get("schema_faqs"):
            page["schema_faqs"] = data["schema_faqs"]
        if data.get("nav"):
            FT_ES["/" + original["slug"]] = ("/" + data["slug"], data["nav"])
        original["hreflang"] = pair
        original["es_twin"] = "/" + data["slug"]
        queries[data["slug"]] = data.get("queries", [])
        pages.append(page)
    return pages, queries, url_map


def home_section(pages):
    """A grid on /es that links every Spanish feature page, the FAQ and the compare hub."""
    cards = []
    for page in pages:
        if page.get("compare") and page["slug"] != "es/comparar":
            continue
        title = page["title"].rsplit(" | ", 1)[0]
        cards.append(f'<a class="resource-card" href="/{page["slug"]}"><span class="tag">{page["eyebrow"]}</span><h3>{title}</h3><p>{page["description"]}</p>{_SVG} aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a>')
    cards.append(f'<a class="resource-card" href="/es/guias"><span class="tag">Guías</span><h3>Guías para alimentar a tu bebé</h3><p>Respuestas cortas a las dudas de cada toma, con la fuente oficial al lado de cada cifra.</p>{_SVG} aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a>')
    return f'<section id="mas"><h2>Conoce Feed Flow a fondo</h2><div class="resource-grid">{"".join(cards)}</div></section>'
