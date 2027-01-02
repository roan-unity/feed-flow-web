"""Website tools (2026-11-29, spec feedflow-318-uke/specs/WEBSITE_TOOLS.md): the milk timer, plus the QR codes
that sit beside App Store buttons on wide screens.

The milk timer's numbers live in ONE file, scripts/tools/milk-times.json. Every row names the line of the
sources file (or the guide section) it came from. A milk and place with no row is not offered. The page,
the table under it and the script's data are all built from that file, so they cannot drift apart.
"""
from html import escape
from pathlib import Path
import json
import re

from qr import svg as qr_svg

HERE = Path(__file__).resolve().parent
SITE = "https://tryfeedflow.app"
APP_STORE = "https://apps.apple.com/app/apple-store/id6782075454?pt=126898045&ct={ct}&mt=8"
DATE = "2026-11-29"
DATA = json.loads((HERE / "tools" / "milk-times.json").read_text(encoding="utf-8"))
for _r in DATA["rows"]:  # Spanish pages print metric units only: "77°F (25°C)" becomes "25 °C"
    _r["label"]["es"] = re.sub(r"-?\d+(?: y -?\d+)?°F \((-?\d+(?: y -?\d+)?)°C\)", r"\1 °C", _r["label"]["es"])
EN_SLUG, ES_SLUG = "tools/milk-timer", "es/herramientas/cuanto-dura-la-leche"


def store(ct):
    return APP_STORE.format(ct=ct)


_QR_CACHE = {}


def qr_block(ct, lang="en"):
    """A small static QR code for the App Store link tagged ct, shown only at 900 px and wider (site.css)."""
    label, caption = {"es": ("Código QR de Feed Flow en la App Store", "Escanea con tu iPhone"),
                      "fr": ("Code QR de Feed Flow dans l'App Store", "Scannez avec votre iPhone"),
                      "da": ("QR-kode til Feed Flow i App Store", "Scan med din iPhone"), "nb": ("QR-kode til Feed Flow i App Store", "Skann med iPhonen"),
                      "sv": ("QR-kod till Feed Flow i App Store", "Skanna med din iPhone"), "fi": ("Feed Flow'n QR-koodi App Storeen", "Skannaa iPhonella"),
                      "it": ("Codice QR di Feed Flow sull'App Store", "Inquadralo con il tuo iPhone"),
                      "pt": ("QR code do Feed Flow na App Store", "Escaneie com seu iPhone"),
                      "de": ("QR-Code für Feed Flow im App Store", "Mit dem iPhone scannen"),
                      "nl": ("QR-code voor Feed Flow in de App Store", "Scan met je iPhone"),
                      "pl": ("Kod QR do Feed Flow w App Store", "Zeskanuj iPhonem")}.get(lang.split("-")[0], ("QR code for Feed Flow on the App Store", "Scan with your iPhone"))
    if (ct, lang) not in _QR_CACHE:
        _QR_CACHE[(ct, lang)] = qr_svg(store(ct), label)
    return f'<div class="store-qr">{_QR_CACHE[(ct, lang)]}<p>{caption}</p></div>'


MILKS = {
    "en": [("fresh", "Fresh breast milk"), ("thawed", "Thawed breast milk"), ("formula", "Formula you prepared"), ("started", "A bottle the baby has started")],
    "es": [("fresh", "Leche materna recién extraída"), ("thawed", "Leche materna descongelada"), ("formula", "Fórmula que preparaste"), ("started", "Un biberón que el bebé ya empezó")],
}
PLACES = {
    "en": [("counter", "On the counter"), ("fridge", "In the fridge"), ("freezer", "In the freezer"), ("cooler", "In a cooler with ice packs"), ("breast", "Breast milk"), ("formula", "Formula")],
    "es": [("counter", "A temperatura ambiente"), ("fridge", "En el refrigerador"), ("freezer", "En el congelador"), ("cooler", "En una hielera con bolsas de hielo"), ("breast", "Leche materna"), ("formula", "Fórmula")],
}

UI = {
    "en": {
        "lang": "en", "locale": "en-US",
        "where": "Where is it?", "whatIn": "What is in the bottle?", "when": "When?",
        "whenQ": {"fresh": "When was it pumped?", "thawed": "When was it thawed?", "thawed-fridge": "When was it fully thawed?",
                  "thawed-counter": "When did it reach room temperature or get warmed?", "formula": "When did you make it?",
                  "started": "When did your baby start drinking from it?"},
        "extra": {"formula": "Once your baby starts drinking, the CDC gives 1 hour from when the feed begins. Choose A bottle the baby has started."},
        "whenNote": {"thawed-fridge": "The CDC counts the 24 hours from when the milk is completely thawed, not from when you took it out of the freezer.",
                     "started-breast": "The CDC page does not say when its 2 hours begin. This tool counts from the start of the feed."},
        "placeNote": {"thawed": "Thawed milk does not go back in the freezer. The CDC and the NHS both say never to refreeze it."},
        "fallback": {"fresh-counter": "The NHS page gives no room temperature time, so the CDC time leads here.",
                     "formula-cooler": "The CDC page gives no cooler time for formula, so the NHS time leads here.",
                     "started-formula": "The NHS page gives no number of hours here, so the CDC time leads.",
                     "other": "The other authority gives no time for this, so this one leads here."},
        "verb": {"use": "Use by", "best": "Best by", "acceptable": "Acceptable until"},
        "past": {"CDC": "Past the time the CDC gives", "NHS": "Past the time the NHS gives"},
        "pastBest": "Past the 6 months the CDC calls best. The CDC says up to 12 months is acceptable.",
        "straightAway": "Use right away", "now": "now", "from": "From",
        "hLeft": "{h} h {m} min left", "mLeft": "{m} min left", "tLeft": "{t} left", "timeLeft": "time left", "unit": {"d": ["day", "days"], "w": ["week", "weeks"], "mo": ["month", "months"]},
        "tomorrow": "tomorrow", "yesterday": "yesterday",
        "regions": {"US": "United States", "UK": "United Kingdom"},
        "allTimes": "What each authority says", "oneTime": "Where this time comes from",
        "empty": "Answer the three questions and the time shows here, with the authority that gives it.",
        "pickTime": "Tap Now, or set the time.",
    },
    "es": {
        "lang": "es", "locale": "es",
        "where": "¿Dónde está?", "whatIn": "¿Qué tiene el biberón?", "when": "¿Cuándo?",
        "whenQ": {"fresh": "¿Cuándo se extrajo?", "thawed": "¿Cuándo se descongeló?", "thawed-fridge": "¿Cuándo terminó de descongelarse?",
                  "thawed-counter": "¿Cuándo llegó a temperatura ambiente o se calentó?", "formula": "¿Cuándo la preparaste?",
                  "started": "¿Cuándo empezó a tomar el bebé?"},
        "whenNote": {"thawed-fridge": "Los CDC cuentan las 24 horas desde que la leche está descongelada por completo, no desde que la sacaste del congelador."},
        "placeNote": {"thawed": "La leche descongelada no vuelve al congelador. Los CDC y el NHS dicen que nunca se vuelve a congelar."},
        "fallback": {"fresh-counter": "La página del NHS no da un tiempo a temperatura ambiente, así que aquí manda el tiempo de los CDC.",
                     "formula-cooler": "La página de los CDC no da un tiempo para la fórmula en una hielera, así que aquí manda el tiempo del NHS.",
                     "started-formula": "La página del NHS no da un número de horas para este caso, así que aquí manda el tiempo de los CDC.",
                     "other": "La otra autoridad no da un tiempo para esto, así que aquí manda esta."},
        "verb": {"use": "Úsala antes de", "best": "Lo ideal, antes de", "acceptable": "Aceptable hasta"},
        "past": {"CDC": "Ya pasó el tiempo que dan los CDC", "NHS": "Ya pasó el tiempo que da el NHS"},
        "pastBest": "Ya pasaron los 6 meses que los CDC consideran lo ideal. Los CDC dicen que hasta 12 meses es aceptable.",
        "straightAway": "Úsala de inmediato", "now": "ahora", "from": "Desde",
        "hLeft": "Quedan {h} h {m} min", "mLeft": "Quedan {m} min", "tLeft": "Quedan {t}", "quoteNote": "(texto original en inglés)", "timeLeft": "tiempo restante", "unit": {"d": ["día", "días"], "w": ["semana", "semanas"], "mo": ["mes", "meses"]},
        "tomorrow": "mañana", "yesterday": "ayer",
        "regions": {"US": "Estados Unidos", "UK": "Reino Unido"},
        "allTimes": "Lo que dice cada autoridad", "oneTime": "De dónde viene este tiempo",
        "empty": "Responde las tres preguntas y aquí verás la hora, con la autoridad que la da.",
        "pickTime": "Toca Ahora o elige la hora.",
    },
}

COPY = {
    "en": {
        "q1": "What is it?", "q2": "Where is it?", "q3": "When?", "pick_first": "Choose what it is first.", "now": "Now", "or_at": "or at",
        "region": "Show times for", "resp": "These are the times the named authority publishes. Check them against the source and with your own health professional. Your room, your fridge and your baby may differ.",
        "app": "This page does not remind you, and it keeps nothing. When you start the bottle in Feed Flow, a countdown runs on your Lock Screen. It starts at one hour for formula and two hours for pumped milk, and you can change both in Settings. One hour is the time the CDC gives once a formula feed has begun. The countdown in the app is for a bottle in use, not for milk in the fridge or freezer.",
        "download": "Download on the App Store",
        "guides": [("/guides/breast-milk-storage", "Full guide: how long breast milk keeps"), ("/guides/formula-safety", "Full guide: formula preparation and storage")],
        "noscript": "This tool needs JavaScript. The times are in the table below.",
        "aria": "Milk timer",
    },
    "es": {
        "q1": "¿Qué es?", "q2": "¿Dónde está?", "q3": "¿Cuándo?", "pick_first": "Primero elige qué es.", "now": "Ahora", "or_at": "o a las",
        "region": "Mostrar los tiempos de", "resp": "Estos son los tiempos que publica la autoridad nombrada. Compruébalos en la fuente y con tu profesional de salud. Tu habitación, tu refrigerador y tu bebé pueden ser distintos.",
        "app": "Esta página no te avisa y no guarda nada. Feed Flow empieza esta cuenta atrás por sí sola cuando preparas un biberón, y la muestra en la pantalla bloqueada.",
        "download": "Descargar en la App Store",
        "guides": [("/es/guias/cuanto-dura-la-leche-materna", "Guía completa: cuánto dura la leche materna"), ("/guides/formula-safety", "Guía completa: preparar y guardar la fórmula (en inglés)")],
        "noscript": "Esta herramienta necesita JavaScript. Todos los tiempos que usa están en la tabla de abajo.",
        "aria": "Calculadora de la leche",
    },
}


def _arrow():
    return '<svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg>'


# A quote with only Celsius gets our Fahrenheit in square brackets on the US page (the quote itself is not changed).
_QUOTE_F = (("5C to 10C", "5C to 10C [41 to 50°F]"), ("-18C", "-18C [0°F]"), ("at 4C", "at 4C [39°F]"))


def _quote(text, lang):
    if lang == "en" and text:
        for c, f in _QUOTE_F:
            text = text.replace(c, f)
    return text


def _client_data(lang):
    rows = [{"m": r["milk"], "p": r["place"], "a": r["authority"], "r": r["region"], "n": r["amount"], "u": r["unit"], "k": r["kind"],
             "l": r["label"][lang], "q": _quote(r["quote"], lang), "url": DATA["sources"][r["source"]]["url"]} for r in DATA["rows"]]
    return json.dumps({"rows": rows, "ui": UI[lang]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def _tool_html(lang):
    c = COPY[lang]
    offered = {}
    for row in DATA["rows"]:
        offered.setdefault(row["place"], set()).add(row["milk"])
    milks = "".join(f'<label class="mt-chip"><input type="radio" name="milk" value="{key}"><span>{escape(label)}</span></label>' for key, label in MILKS[lang])
    places = "".join(f'<label class="mt-chip" data-for="{" ".join(sorted(offered[key]))}" hidden><input type="radio" name="place" value="{key}"><span>{escape(label)}</span></label>'
                     for key, label in PLACES[lang] if key in offered)
    regions = "".join(f'<button type="button" value="{key}" aria-pressed="{str(key == "US").lower()}">{UI[lang]["regions"][key]}</button>' for key in ("US", "UK"))
    guides = "".join(f'<a class="text-link" href="{href}">{escape(label)} {_arrow()}</a>' for href, label in c["guides"])
    return f'''<section class="mt" id="tool" aria-label="{c["aria"]}"><div class="wrap"><div class="mt-grid">
<form class="mt-ask" id="mtForm" action="#" onsubmit="return false">
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">1</span>{c["q1"]}</legend><div class="mt-chips">{milks}</div></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">2</span><span id="mtPlaceLegend">{c["q2"]}</span></legend><p class="mt-hint" id="mtPlaceHint">{c["pick_first"]}</p><div class="mt-chips">{places}</div><p class="mt-note" id="mtPlaceNote" hidden></p></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">3</span><span id="mtWhenLegend">{c["q3"]}</span></legend><div class="mt-when"><button type="button" class="mt-now-btn" id="mtNow" aria-pressed="false">{c["now"]}</button><label class="mt-at"><span>{c["or_at"]}</span><input type="time" id="mtTime"></label></div><p class="mt-note" id="mtWhenNote" hidden></p></fieldset>
</form>
<div class="mt-answer"><div class="mt-region" role="group" aria-label="{c["region"]}">{regions}</div><div class="mt-result" id="mtResult" aria-live="polite"><noscript><p class="mt-empty">{c["noscript"]}</p></noscript></div><p class="mt-resp">{c["resp"]}</p></div>
</div>
<div class="mt-app"><p>{c["app"]}</p><div class="hero-cta"><a class="btn btn-primary" href="{escape(store("website_tool_milk_timer"))}"><svg class="apple" aria-hidden="true"><use href="/assets/icons.svg#apple"/></svg>{c["download"]}</a>{qr_block("website_qr_tool", lang)}</div><div class="mt-guides">{guides}</div></div>
</div><script type="application/json" id="mtData">{_client_data(lang)}</script><script defer src="/tools/milk-timer.js"></script></section>'''


def _table(lang):
    milk_names = dict(MILKS[lang])
    place_names = dict(PLACES[lang])
    if lang == "es":
        milk_names["started"] = "Biberón empezado"
        head = ("Leche", "Dónde", "CDC (EE. UU.)", "NHS (Reino Unido)")
        none = "La página no da un tiempo"
    else:
        milk_names["started"] = "Started bottle"
        head = ("Milk", "Where", "CDC (US)", "NHS (UK)")
        none = "No time on its page"
    combos = []
    for row in DATA["rows"]:
        if (row["milk"], row["place"]) not in combos:
            combos.append((row["milk"], row["place"]))
    body = []
    for milk, place in combos:
        cells = []
        milk_name, place_name = milk_names[milk], place_names[place]
        if lang == "en" and milk == "started":  # "Breast milk" and "Formula" are not places
            milk_name, place_name = f"Started bottle, {place_name.lower()}", "Any place"
        for authority in ("CDC", "NHS"):
            labels = [r["label"][lang] for r in DATA["rows"] if r["milk"] == milk and r["place"] == place and r["authority"] == authority]
            text = "; ".join(labels) if labels else none
            if lang == "en" and (milk, place, authority) == ("started", "breast", "CDC"):
                text += ". The CDC page does not say from when. The tool counts from the start of the feed."
            cells.append(escape(text[:1].upper() + text[1:]))
        body.append("<tr>" + "".join(f'<td data-label="{h}">{v}</td>' for h, v in zip(head, (escape(milk_name), escape(place_name), *cells))) + "</tr>")
    return f'<table class="data-table"><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>{"".join(body)}</tbody></table>'


def _sources(lang):
    s = DATA["sources"]
    if lang == "es":
        return (f'<ul><li>Centros para el Control y la Prevención de Enfermedades (CDC): <a href="{s["cdc_bm"]["url"]}" target="_blank" rel="noopener">{s["cdc_bm"]["title"]}</a> (en inglés), revisada en noviembre de 2026.</li>'
                f'<li>NHS: <a href="{s["nhs_bm"]["url"]}" target="_blank" rel="noopener">{s["nhs_bm"]["title"]}</a> (en inglés), revisada en noviembre de 2026.</li>'
                f'<li>CDC, preparar y guardar la fórmula: <a href="{s["cdc_formula"]["url"]}" target="_blank" rel="noopener">{s["cdc_formula"]["title"]}</a> (en inglés).</li>'
                f'<li>NHS, la fórmula: <a href="{s["nhs_formula"]["url"]}" target="_blank" rel="noopener">{s["nhs_formula"]["title"]}</a> y <a href="{s["nhs_formula_after"]["url"]}" target="_blank" rel="noopener">{s["nhs_formula_after"]["title"]}</a> (en inglés).</li></ul>')
    return (f'<ul><li>Centers for Disease Control and Prevention (CDC): <a href="{s["cdc_bm"]["url"]}" target="_blank" rel="noopener">{s["cdc_bm"]["title"]}</a>.</li>'
            f'<li>NHS: <a href="{s["nhs_bm"]["url"]}" target="_blank" rel="noopener">{s["nhs_bm"]["title"]}</a>.</li>'
            f'<li>CDC on formula preparation and storage: <a href="{s["cdc_formula"]["url"]}" target="_blank" rel="noopener">{s["cdc_formula"]["title"]}</a>.</li>'
            f'<li>NHS on formula: <a href="{s["nhs_formula"]["url"]}" target="_blank" rel="noopener">{s["nhs_formula"]["title"]}</a> and <a href="{s["nhs_formula_after"]["url"]}" target="_blank" rel="noopener">{s["nhs_formula_after"]["title"]}</a>.</li></ul>')


BODY = {
    "en": lambda: f'''<section id="how-it-counts"><h2>How the timer counts</h2>
<p>You tell it what the milk is, where it is and when it was made. It adds the time the authority gives and shows you the clock time, not a number of hours to work out.</p>
<ul><li><strong>Thawed milk in the fridge</strong> counts from when it is fully thawed, as the CDC says.</li><li><strong>Freezer times</strong> are months, so you get a date with the month. The CDC says those times are about quality.</li><li><strong>Where the CDC and the NHS differ</strong>, you see both. The switch only decides which one leads.</li></ul>
<p>The page picks no winner and adds no advice of its own. It does not know how warm your room is or how cold your fridge runs.</p></section>
<section id="all-times"><h2>Where the times come from</h2><p>Each time comes from a page listed under Sources. Beside a CDC time the tool shows that page's own words; the NHS times are in our words. If a place is missing for a milk, the pages we read give no time for it, so the tool does not offer it.</p>{_table("en")}</section>
<section id="left-out"><h2>What this page does not cover</h2><ul><li><strong>Thawed milk back in the freezer.</strong> The CDC and the NHS both say never to refreeze thawed breast milk.</li><li><strong>Formula in the freezer.</strong> The CDC and NHS pages we read give no time for it.</li><li><strong>A started bottle in the fridge.</strong> The CDC and the NHS both say to throw away formula left in the bottle after a feed. For breast milk, both pages say how soon to use what is left, but neither gives a separate time for the fridge.</li></ul><p>The Academy of Breastfeeding Medicine gives its own times too. They are in the <a href="/guides/breast-milk-storage">breast milk storage guide</a>.</p></section>
<section id="sources"><h2>Sources</h2>{_sources("en")}</section>''',
    "es": lambda: f'''<section id="como-cuenta"><h2>Cómo cuenta la calculadora</h2>
<p>Le dices qué leche es, dónde está y cuándo se preparó. Suma el tiempo que da la autoridad y te muestra la hora, no un número de horas que tengas que calcular.</p>
<ul><li><strong>La leche descongelada en el refrigerador</strong> cuenta desde que está descongelada por completo, como dicen los CDC.</li><li><strong>Los tiempos del congelador</strong> son meses, así que ves una fecha con el mes. Los CDC dicen que esos tiempos son de calidad.</li><li><strong>Cuando los CDC y el NHS no coinciden</strong>, ves los dos. El selector solo decide cuál va primero.</li></ul>
<p>La página no elige un ganador ni da consejos propios. No sabe qué tan caliente está tu habitación ni qué tan frío está tu refrigerador.</p></section>
<section id="todos-los-tiempos"><h2>Todos los tiempos que usa</h2><p>Cada tiempo sale de una página que aparece en Fuentes. Junto a un tiempo de los CDC, la calculadora muestra las palabras de esa página, en inglés; los tiempos del NHS van en nuestras palabras. Si falta un lugar para una leche, las fuentes no dan un tiempo para ese caso y la calculadora no lo ofrece.</p>{_table("es")}</section>
<section id="lo-que-no-incluye"><h2>Lo que no incluye, y por qué</h2><ul><li><strong>Volver a congelar la leche descongelada.</strong> Los CDC y el NHS dicen que nunca se vuelve a congelar.</li><li><strong>Fórmula en el congelador.</strong> Las páginas de los CDC y del NHS que leímos no dan un tiempo.</li><li><strong>Un biberón empezado en el refrigerador.</strong> El NHS dice que tires la fórmula que quede en el biberón después de la toma. Para la leche materna, las dos páginas solo dan un tiempo para lo que sobra.</li></ul><p>La Academia de Medicina de la Lactancia Materna también da sus propios tiempos. Están en la <a href="/es/guias/cuanto-dura-la-leche-materna">guía sobre cuánto dura la leche materna</a>.</p></section>
<section id="sources"><h2>Fuentes</h2>{_sources("es")}</section>''',
}

FAQS = {
    "en": [
        ("How long can breast milk sit out?", "The CDC says freshly pumped breast milk can stay at room temperature, 77°F or colder, for up to 4 hours. The NHS page gives no room temperature time."),
        ("Does this page save my times or remind me?", "No. If you want a countdown you can see without opening anything, start the bottle in Feed Flow and it shows on your Lock Screen."),
    ],
    "es": [
        ("¿Cuánto tiempo puede estar fuera la leche materna?", "Según los CDC, la leche materna recién extraída puede estar a temperatura ambiente, a 25 °C o menos, hasta 4 horas. La página del NHS no da un tiempo a temperatura ambiente."),
        ("¿Cuánto dura un biberón del que el bebé ya tomó?", "Para la leche materna, los CDC dicen que uses lo que sobra en 2 horas, y el NHS dice que en 1 hora. Para la fórmula, los CDC dicen que uses el biberón en 1 hora desde que empieza la toma y tires lo que sobre."),
        ("¿Cuánto dura la leche materna descongelada en el refrigerador?", "Los CDC dicen que la uses en 24 horas, contando desde que está descongelada por completo. El NHS dice que uses la leche descongelada de inmediato."),
        ("¿Esta página guarda mis horas o me avisa?", "No. Lo que eliges se queda en tu teléfono y no se guarda nada. La página no pone recordatorios. Feed Flow empieza una cuenta atrás cuando preparas un biberón y la muestra en la pantalla bloqueada."),
    ],
}

_PAIR = [("en", f"{SITE}/{EN_SLUG}"), ("es", f"{SITE}/{ES_SLUG}"), ("x-default", f"{SITE}/{EN_SLUG}")]
_IMAGE = {"image": "/screens/formula/02-lock-screen-360.webp", "srcset": "/screens/formula/02-lock-screen-360.webp 1x, /screens/formula/02-lock-screen-720.webp 2x", "width": 360, "height": 780}

TOOLS = [
    {
        "slug": EN_SLUG, "file": EN_SLUG + ".html", "active": "resources", "guide": True, "tool": True, "date": DATE,
        "title": "Milk Timer: How Long Is This Milk Good For? | Feed Flow",
        "description": "Three taps give you a use-by time for breast milk or formula from official health advice, with a link to each source.",
        "eyebrow": "Milk timer", "h1": "How long is this milk good for?",
        "intro": "Three taps, and you get a use-by time or date from official health advice, with a link to the page it comes from.",
        **_IMAGE, "alt": "An iPhone Lock Screen showing Feed Flow's bottle countdown with 49:48 left, a 6.5 oz bottle, 4.5 oz taken and 2 oz left.",
        "tool_html": _tool_html("en"), "body": BODY["en"](), "faqs": FAQS["en"],
        "related": [("/guides/breast-milk-storage", "How long breast milk keeps"), ("/guides/formula-safety", "Formula preparation & storage"), ("/bottle-countdown", "Bottle countdown on the Lock Screen")],
        "hreflang": _PAIR, "es_twin": "/" + ES_SLUG,
        "citations": [DATA["sources"][k]["url"] for k in ("cdc_bm", "nhs_bm", "cdc_formula", "nhs_formula", "nhs_formula_after")],
    },
    {
        "slug": ES_SLUG, "file": ES_SLUG + ".html", "active": "resources", "lang": "es", "ui": "es", "guide": True, "tool": True, "date": DATE,
        "title": "Cuánto dura la leche: calcula la hora límite | Feed Flow",
        "description": "En tres toques ves hasta qué hora usar la leche materna o la fórmula, según las recomendaciones oficiales de salud, con el enlace a cada fuente.",
        "eyebrow": "Cuánto dura la leche", "h1": "¿Cuánto dura esta leche?",
        "intro": "En tres toques obtienes una hora o fecha límite según las recomendaciones oficiales, con el enlace a la página de donde sale.",
        **_IMAGE, "alt": "La pantalla bloqueada de un iPhone con la cuenta regresiva del biberón de Feed Flow: quedan 49:48.",
        "tool_html": _tool_html("es"), "body": BODY["es"](), "faqs": FAQS["es"],
        "related": [("/es/guias/cuanto-dura-la-leche-materna", "Cuánto dura la leche materna"), ("/es/guias/lactancia-mixta", "Lactancia mixta"), ("/es", "Feed Flow en español")],
        "hreflang": _PAIR, "translation_of": EN_SLUG,
        "citations": [DATA["sources"][k]["url"] for k in ("cdc_bm", "nhs_bm", "cdc_formula", "nhs_formula")],
    },
]

TOOL_QUERIES = {
    EN_SLUG: ["how long is breast milk good for", "breast milk timer", "how long can formula sit out", "how long is a bottle good for after baby drinks from it", "thawed breast milk how long in fridge"],
    ES_SLUG: ["cuánto dura la leche materna", "cuánto dura la fórmula preparada", "cuánto dura un biberón empezado", "cuánto dura la leche materna descongelada"],
}
TOOL_CITATIONS = {page["slug"]: page["citations"] for page in TOOLS}


def tool_card(lang="en"):
    """A card for /resources (en) or /es/guias (es), same markup as the guide cards."""
    page = TOOLS[0] if lang == "en" else TOOLS[1]
    tag = "Tool" if lang == "en" else "Herramienta"
    title = page["title"].rsplit(" | ", 1)[0]
    return f'<a class="resource-card" href="/{page["slug"]}"><span class="tag">{tag}</span><h3>{escape(title)}</h3><p>{escape(page["description"])}</p>{_arrow()}</a>'


# Pages that link to the tool: slug -> link text. Appended once as a text link to the page's last section.
TOOL_LINKS = {
    "bottle-countdown": ("/" + EN_SLUG, "Look up storage times with the milk timer"),
    "combo-feeding": ("/" + EN_SLUG, "How long breast milk and formula keep: the milk timer"),
    "free-baby-feeding-tracker": ("/" + EN_SLUG, "How long is this milk good for? The milk timer"),
}


def inject_tool_links(pages):
    for page in pages:
        if page["slug"] not in TOOL_LINKS:
            continue
        href, label = TOOL_LINKS[page["slug"]]
        if f'href="{href}"' in page["body"]:
            continue
        link = f'<a class="text-link" href="{href}">{label} {_arrow()}</a>'
        head, sep, tail = page["body"].rpartition("</section>")
        page["body"] = head + link + sep + tail if sep else page["body"] + link
