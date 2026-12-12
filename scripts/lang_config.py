"""Per-language settings for the translation engine (scripts/lang_pages.py). One entry per language in i18n.LANGS.

Adding a language (see TRANSLATING.md): copy the "es" block, change every string, add content/i18n/<lang>.json,
and add the code to i18n.LANGS. Everything a page needs that is not its own text lives here:

  hreflang / html   the hreflang code and <html lang> ("pt-BR" / "pt" for Portuguese)
  ui                the key of the UI strings in L (build-content.py): buttons, "Common questions", aside cards
  home              the language's home page path; links that start with it are never marked as English
  en_mark           what a link to a page that only exists in English gets appended
  aria              (main nav label, mobile nav label, dark-theme switch label)
  nav, menu_groups  header: the short desktop bar and the grouped hamburger menu. "{en}" = the English twin of the page
  footer_headings   the four column titles; footer_map = {English path: (translated path, label)}; footer_labels = {English label: label}
  footer_social     (nav label, "Feed Flow on" replacement, Reddit label)
  guide_meta        (updated line, read-time line with {n}, sources line) under a guide's title
  crumb_guides, crumb_compare   breadcrumb labels
  months, date      how a date is written ("{day} de {month} de {year}"); months come from content/i18n/<lang>.json
  guides            the guides index page: slug + copy; it lists every translated guide
  compare_slug      slug of the translated /compare hub (the other compare pages hang under it)
  url_extra         English path -> translated path for pages built elsewhere (tools, resources hub)
  og_alt            alt text of the default social image
  discovery         headings used in llms.txt
Slugs of translated pages are NOT here: each page picks its own in content/i18n/<lang>.json ("slug" field).
"""

CONFIG = {
    "es": {
        "hreflang": "es", "html": "es", "ui": "es", "home": "/es", "name": "Español", "en_mark": " (en inglés)",
        "aria": ("Navegación principal", "Menú móvil", "Usar tema oscuro"),
        "nav": [("feeding", "/es/alimentacion-con-formula", "Alimentación"), ("growth", "/es/crecimiento-y-desarrollo", "Crecimiento"),
                ("health", "/es/salud-del-bebe", "Salud"), ("resources", "/es/guias", "Guías"), ("faq", "/es/preguntas-frecuentes", "Preguntas"), ("en", "{en}", "English")],
        "menu_groups": [
            ("Alimentación", [("/es/alimentacion-con-formula", "Fórmula y biberones"), ("/es/lactancia-y-extraccion", "Lactancia y extracción"), ("/es/solidos-y-alergenos", "Sólidos y alérgenos")]),
            ("Crecimiento y salud", [("/es/crecimiento-y-desarrollo", "Crecimiento y desarrollo"), ("/es/salud-del-bebe", "Salud del bebé"), ("/es/informe-del-bebe", "Informe del bebé")]),
            ("Sueño, pañales y más", [("/es/sueno-del-bebe", "Sueño del bebé"), ("/es/registro-de-panales", "Registro de pañales"), ("/es/flowcast", "FlowCast"), ("/es/vitamina-d", "Vitamina D"), ("/es/cuenta-regresiva-del-biberon", "Cuenta regresiva del biberón")]),
            ("Guías y ayuda", [("/es/guias", "Guías"), ("/es/comparar", "Comparar apps"), ("/es/preguntas-frecuentes", "Preguntas frecuentes"), ("/es/novedades-y-proximamente", "Novedades y lo que viene"), ("/es/para-profesionales", "Para profesionales"), ("/es#printable", "Registro para imprimir")]),
            ("Idioma", [("/es", "Inicio en español"), ("{en}", "English")]),
        ],
        "footer_headings": {"product": "Producto", "learn": "Aprende", "company": "Feed Flow", "languages": "Idiomas"},
        "footer_map": {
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
        },
        "footer_labels": {},
        "footer_social": ("Feed Flow en redes sociales", "Feed Flow en ", "Feed Flow Parents en Reddit"),
        "guide_meta": ("Actualizado en noviembre de 2026", "{n} min de lectura", "Cada dato enlaza a su fuente"),
        "crumb_guides": "Guías", "crumb_compare": "Comparar apps",
        "date": "{day} de {month} de {year}",
        "guides": {
            "slug": "es/guias", "label": "Guías",
            "title": "Guías para alimentar a tu bebé | Feed Flow",
            "description": "Guías claras sobre lactancia, fórmula, biberón, sólidos y alérgenos, con las fuentes de salud enlazadas y las cifras explicadas paso a paso.",
            "eyebrow": "Guías en español", "h1": "Guías para alimentar a tu bebé",
            "intro": "Respuestas cortas a las dudas de cada toma, con la fuente oficial al lado de cada cifra.",
            "image": "/screens/nordic/es-03-360.webp", "srcset": "/screens/nordic/es-03-360.webp 1x, /screens/nordic/es-03-720.webp 2x", "width": 360, "height": 780,
            "alt": "Feed Flow en español: Tomas, sueño, pañales y salud, desde un solo menú.",
            "related": [("/es", "Feed Flow en español")],
            "card_tag": "Guías", "card_title": "Guías para alimentar a tu bebé", "card_text": "Respuestas cortas a las dudas de cada toma, con la fuente oficial al lado de cada cifra.",
            "tool_label": "Herramienta",
        },
        "compare_slug": "es/comparar",
        "url_extra": {"/resources": "/es/guias", "/tools/milk-timer": "/es/herramientas/cuanto-dura-la-leche",
                      "/tools/baby-growth-percentile-calculator": "/es/herramientas/calculadora-de-percentiles-del-bebe"},
        "og_alt": "Cuatro pantallas reales de Feed Flow: cuenta regresiva del biberón, FlowCast, vitamina D y un informe de alimentación y crecimiento",
        "discovery": ("Guías en español", "Páginas en español"),
        "home_more": ("mas", "Conoce Feed Flow a fondo"),
        "faq_title": "Preguntas frecuentes sobre Feed Flow",
    },
    "de": {'hreflang': 'de',
     'html': 'de',
     'ui': 'de',
     'home': '/de',
     'name': 'Deutsch',
     'en_mark': ' (auf Englisch)',
     'aria': ('Hauptnavigation', 'Mobiles Menü', 'Dunkles Design verwenden'),
     'nav': [('feeding', '/de/flaschennahrung-tracker', 'Ernährung'),
             ('growth', '/de/wachstum-entwicklung', 'Wachstum'),
             ('health', '/de/baby-gesundheit-tracker', 'Gesundheit'),
             ('resources', '/de/ratgeber', 'Ratgeber'),
             ('faq', '/de/fragen-und-antworten', 'Fragen'),
             ('en', '{en}', 'English')],
     'menu_groups': [('Ernährung',
                      [('/de/flaschennahrung-tracker', 'Flaschennahrung & Fläschchen'),
                       ('/de/stillen-abpumpen-tracker', 'Stillen, Abpumpen & Mischernährung'),
                       ('/de/beikost-allergene-tracker', 'Beikost & Allergene')]),
                     ('Wachstum und Gesundheit',
                      [('/de/wachstum-entwicklung', 'Wachstum & Entwicklung'),
                       ('/de/baby-gesundheit-tracker', 'Baby-Gesundheit'),
                       ('/de/baby-bericht', 'Baby-Bericht')]),
                     ('Schlaf, Windeln und mehr',
                      [('/de/baby-schlaf-tracker', 'Schlaf-Tracker'),
                       ('/de/windel-tracker', 'Windel-Tracker'),
                       ('/de/flowcast', 'FlowCast'),
                       ('/de/vitamin-d-tracker', 'Vitamin-D-Tracker'),
                       ('/de/flaschen-countdown', 'Fläschchen-Countdown')]),
                     ('Ratgeber und Hilfe',
                      [('/de/ratgeber', 'Ratgeber'),
                       ('/de/vergleich', 'Apps vergleichen'),
                       ('/de/fragen-und-antworten', 'Fragen und Antworten'),
                       ('/de/roadmap', 'Roadmap'),
                       ('/de/fuer-fachkraefte', 'Für Fachkräfte'),
                       ('/de#printable', 'Trinkprotokoll zum Ausdrucken')]),
                     ('Sprache', [('/de', 'Startseite auf Deutsch'), ('{en}', 'English')])],
     'footer_headings': {'product': 'Produkt', 'learn': 'Lernen', 'company': 'Feed Flow', 'languages': 'Sprachen'},
     'footer_map': {'/formula-feeding': ('/de/flaschennahrung-tracker', 'Flaschennahrung & Fläschchen'),
                    '/breastfeeding-pumping': ('/de/stillen-abpumpen-tracker', 'Stillen, Abpumpen & Mischernährung'),
                    '/solids-allergens': ('/de/beikost-allergene-tracker', 'Beikost & Allergene'),
                    '/growth-development': ('/de/wachstum-entwicklung', 'Wachstum & Entwicklung'),
                    '/baby-health': ('/de/baby-gesundheit-tracker', 'Baby-Gesundheit'),
                    '/baby-report': ('/de/baby-bericht', 'Baby-Bericht'),
                    '/compare': ('/de/vergleich', 'Apps vergleichen'),
                    '/questions': ('/de/fragen-und-antworten', 'Fragen und Antworten'),
                    '/sleep-tracker': ('/de/baby-schlaf-tracker', 'Schlaf-Tracker'),
                    '/diaper-tracker': ('/de/windel-tracker', 'Windel-Tracker'),
                    '/flowcast': ('/de/flowcast', 'FlowCast'),
                    '/vitamin-d-tracker': ('/de/vitamin-d-tracker', 'Vitamin-D-Tracker'),
                    '/bottle-countdown': ('/de/flaschen-countdown', 'Fläschchen-Countdown'),
                    '/combo-feeding': ('/de/stillen-und-flasche-kombinieren', 'Stillen und Fläschchen kombinieren'),
                    '/printable-feeding-log': ('/de/trinkprotokoll-zum-ausdrucken', 'Trinkprotokoll zum Ausdrucken'),
                    '/free-baby-feeding-tracker': ('/de/kostenloser-baby-tracker', 'Kostenloser Baby-Tracker'),
                    '/share-feeding-log': ('/de/babyprotokoll-teilen', 'Protokoll teilen'),
                    '/roadmap': ('/de/roadmap', 'Roadmap'),
                    '/for-professionals': ('/de/fuer-fachkraefte', 'Für Fachkräfte'),
                    '/resources': ('/de/ratgeber', 'Ratgeber')},
     'footer_labels': {},
     'footer_social': ('Feed Flow in den sozialen Medien', 'Feed Flow auf ', 'Feed Flow Parents auf Reddit'),
     'guide_meta': ('Aktualisiert im November 2026', '{n} Min. Lesezeit', 'Jede Zahl verlinkt auf ihre Quelle'),
     'crumb_guides': 'Ratgeber',
     'crumb_compare': 'Apps vergleichen',
     'date': '{day}. {month} {year}',
     'guides': {'slug': 'de/ratgeber',
                'label': 'Ratgeber',
                'title': 'Ratgeber für die Ernährung deines Babys | Feed Flow',
                'description': 'Klare Ratgeber zu Stillen, Milchnahrung, Fläschchen, Beikost und Allergenen, mit verlinkten Gesundheitsquellen und Zahlen, die '
                               'Schritt für Schritt erklärt werden.',
                'eyebrow': 'Ratgeber auf Deutsch',
                'h1': 'Ratgeber für die Ernährung deines Babys',
                'intro': 'Kurze Antworten auf die Fragen rund um jede Mahlzeit, mit der offiziellen Quelle direkt neben jeder Zahl.',
                'image': '/screens/nordic/de-03-360.webp',
                'srcset': '/screens/nordic/de-03-360.webp 1x, /screens/nordic/de-03-720.webp 2x',
                'width': 360,
                'height': 780,
                'alt': 'Feed Flow auf Deutsch: Mahlzeiten, Schlaf, Windeln und Gesundheit in einem Menü.',
                'related': [('/de', 'Feed Flow auf Deutsch')],
                'card_tag': 'Ratgeber',
                'card_title': 'Ratgeber für die Ernährung deines Babys',
                'card_text': 'Kurze Antworten auf die Fragen rund um jede Mahlzeit, mit der offiziellen Quelle direkt neben jeder Zahl.',
                'tool_label': 'Werkzeug'},
     'compare_slug': 'de/vergleich',
     'url_extra': {'/resources': '/de/ratgeber'},
     'og_alt': 'Vier echte Bildschirme von Feed Flow: Fläschchen-Countdown, FlowCast, Vitamin D und ein Bericht zu Ernährung und Wachstum',
     'discovery': ('Ratgeber auf Deutsch', 'Seiten auf Deutsch'),
     'home_more': ('mehr', 'Feed Flow im Detail kennenlernen'),
     'faq_title': 'Häufige Fragen zu Feed Flow'},
}


def get(lang):
    if lang not in CONFIG:
        raise SystemExit(f"lang_config: '{lang}' is enabled in i18n.LANGS but has no entry in scripts/lang_config.py (copy the 'es' block, see TRANSLATING.md)")
    return CONFIG[lang]
