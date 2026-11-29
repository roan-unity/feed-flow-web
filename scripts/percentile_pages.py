"""The growth percentile calculator (2026-11-29, spec feedflow-318-uke/specs/WEBSITE_TOOLS.md section 9).

The numbers come from ONE file, scripts/tools/who-growth.json: the WHO's L, M and S values by day of age, copied
by scripts/tools/fetch_who_growth.py from the WHO's own expanded tables. The page carries a thinned copy (every
day for the first 8 weeks, then every week, and day 730), and tools/growth-percentile.js interpolates between those
rows; scripts/tools/who-growth.test.mjs measures what that thinning costs against the full daily table.

Corrected age follows the app exactly (ff-167 MilkLogger/Services/CorrectedAge.swift): 21 days or more before the
due date, until 730 days from birth; no percentile more than 21 days before the due date; within 21 days of it the
measurement is read at day 0.
"""
from html import escape
from pathlib import Path
import json

from tool_pages import store, qr_block, SITE, _arrow

HERE = Path(__file__).resolve().parent
WHO = json.loads((HERE / "tools" / "who-growth.json").read_text(encoding="utf-8"))
DATE = "2026-11-29"
EN_SLUG, ES_SLUG = "tools/baby-growth-percentile-calculator", "es/herramientas/calculadora-de-percentiles-del-bebe"
STANDARDS = WHO["standards_page"]
INSTRUCTIONS = "https://cdn.who.int/media/docs/default-source/child-growth/child-growth-standards/indicators/instructions-en.pdf"
CDC_WHO_CHARTS = "https://www.cdc.gov/growthcharts/who-charts.html"
RCPCH_UK_WHO = "https://www.rcpch.ac.uk/resources/uk-who-growth-charts-0-4-years"
GUIDE = "/guides/who-growth-percentiles"
NODES = list(range(0, 56)) + list(range(56, 730, 7)) + [730]


def _client_tables():
    """The page's copy of the WHO rows: L (a single 1 for length and head, where the WHO's L is 1 throughout), M, S."""
    out = {}
    for key, table in WHO["tables"].items():
        rows = {r[0]: r for r in table["rows"]}
        L = [rows[d][1] for d in NODES]
        out[key] = {"L": 1 if all(v == 1 for v in L) else L, "M": [rows[d][2] for d in NODES], "S": [rows[d][3] for d in NODES]}
    return out


TABLE_NAMES = {
    "en": {"weight": "Weight for age", "length": "Length for age", "head": "Head circumference for age", "boys": "boys", "girls": "girls"},
    "es": {"weight": "Peso para la edad", "length": "Longitud para la edad", "head": "Perímetro cefálico para la edad", "boys": "niños", "girls": "niñas"},
}

UI = {
    "en": {
        "lang": "en", "locale": "en-US", "imperial": ["US", "LR", "MM"],
        "ord": "en", "lines": ["3rd", "15th", "50th", "85th", "97th"],
        "metric": {"weight": "weight", "length": "length", "head": "head size"},
        "tab": {"weight": "Weight", "length": "Length", "head": "Head"},
        "sexWord": {"girls": "girls", "boys": "boys"},
        "inside": {"weight": "Of 100 {sex} this age, about {p} weigh less and about {q} weigh more.",
                   "length": "Of 100 {sex} this age, about {p} are shorter and about {q} are longer.",
                   "head": "Of 100 {sex} this age, about {p} have a smaller head and about {q} a larger one."},
        "pctFor": "{ord} percentile for {m}.",
        "below": "{M}: below the 3rd percentile line.", "above": "{M}: above the 97th percentile line.",
        "belowWhy": "The line is drawn so that 3 in 100 babies in the WHO's reference fall below it. A measurement out here is one to show your health professional.",
        "aboveWhy": "The line is drawn so that 3 in 100 babies in the WHO's reference fall above it. A measurement out here is one to show your health professional.",
        "chartTitle": "{t}, {sex}", "chartTitleEmpty": "{t}, girls (the boys' table shows when you choose Boy)",
        "units": {"kg": "kg", "lb": "lb", "cm": "cm", "in": "in", "oz": "oz"},
        "age": {"d": "{n} days", "w": "{w} wk", "wd": "{w} wk {d} d", "m": "{m} mo"},
        "ageLong": {"w": "{w} weeks", "wd": "{w} weeks {d} days", "d": "{d} days"},
        "axisBirth": "Birth", "axisMo": "{m} mo",
        "need": "Choose boy or girl, add the age and one measurement, and the dot appears on the curve.",
        "needSex": "Choose boy or girl to see a percentile.", "needAge": "Add the age to see a percentile.",
        "needValue": "Add a weight, length or head measurement.",
        "badDates": "The measuring date is before the birth date. Check the two dates.",
        "past": "This calculator stops at 24 months. At 2 years the WHO's length table changes from lying length to standing height, and Feed Flow's growth curves also cover birth to 24 months.",
        "pastLink": "WHO instructions for its tables",
        "corrected": "Compared at corrected age: {c} from the due date, not {k} since birth. Born {e} early, and corrected age counts until 24 months from birth.",
        "atBirth": "Born {e} early and {t} before the due date, so this is compared at birth, day 0 on the curve.",
        "corrShort": "corrected",
        "beforeTerm": "Born {e} early, so the due date is still {t} away. The curves start at day 0, which in corrected age is the due date, so there is no percentile to draw until then.",
        "notCorrected": "Born {e} early: under 3 weeks, so the calculator uses age from birth, as Feed Flow does.",
        "check": "Double-check this measurement?",
        "checkWhy": "{v} is far outside the usual range for this age. It might be a units slip, like pounds instead of kilograms, or grams instead of kilograms.",
        "showAnyway": "Show it anyway",
        "aria": "Growth curve with the WHO's 3rd, 15th, 50th, 85th and 97th percentile lines",
        "dotAria": "Your baby: {v} at {a}, {p}.",
        "outLow": "below the 3rd percentile line", "outHigh": "above the 97th percentile line",
    },
    "es": {
        "lang": "es", "locale": "es", "imperial": ["US", "LR", "MM"],
        "ord": "es", "lines": ["P3", "P15", "P50", "P85", "P97"],
        "metric": {"weight": "peso", "length": "longitud", "head": "perímetro cefálico"},
        "tab": {"weight": "Peso", "length": "Longitud", "head": "Cabeza"},
        "sexWord": {"girls": "niñas", "boys": "niños"},
        "inside": {"weight": "De 100 {sex} de esta edad, unos {p} pesan menos y unos {q} pesan más.",
                   "length": "De 100 {sex} de esta edad, unos {p} miden menos y unos {q} miden más.",
                   "head": "De 100 {sex} de esta edad, unos {p} tienen la cabeza más pequeña y unos {q} más grande."},
        "pctFor": "Percentil {n} de {m}.",
        "below": "{M}: por debajo de la línea del percentil 3.", "above": "{M}: por encima de la línea del percentil 97.",
        "belowWhy": "La línea está trazada para que 3 de cada 100 bebés de la referencia de la OMS queden por debajo. Una medida aquí es una para enseñar a tu profesional de salud.",
        "aboveWhy": "La línea está trazada para que 3 de cada 100 bebés de la referencia de la OMS queden por encima. Una medida aquí es una para enseñar a tu profesional de salud.",
        "chartTitle": "{t}, {sex}", "chartTitleEmpty": "{t}, niñas (la tabla de niños aparece al elegir Niño)",
        "units": {"kg": "kg", "lb": "lb", "cm": "cm", "in": "in", "oz": "oz"},
        "age": {"d": "{n} días", "w": "{w} sem", "wd": "{w} sem {d} d", "m": "{m} m"},
        "ageLong": {"w": "{w} semanas", "wd": "{w} semanas y {d} días", "d": "{d} días"},
        "axisBirth": "Nacer", "axisMo": "{m} m",
        "need": "Elige niño o niña, añade la edad y una medida, y el punto aparece en la curva.",
        "needSex": "Elige niño o niña para ver un percentil.", "needAge": "Añade la edad para ver un percentil.",
        "needValue": "Añade un peso, una longitud o el perímetro de la cabeza.",
        "badDates": "La fecha de la medida es anterior a la de nacimiento. Revisa las dos fechas.",
        "past": "Esta calculadora llega hasta los 24 meses. A los 2 años la tabla de la OMS pasa de la longitud acostado a la talla de pie, y las curvas de crecimiento de Feed Flow también cubren del nacimiento a los 24 meses.",
        "pastLink": "instrucciones de la OMS para sus tablas (en inglés)",
        "corrected": "Comparado con la edad corregida: {c} desde la fecha prevista de parto, no {k} desde el nacimiento. Nació {e} antes, y la edad corregida se usa hasta los 24 meses desde el nacimiento.",
        "atBirth": "Nació {e} antes y faltan {t} para la fecha prevista de parto, así que se compara con el nacimiento, el día 0 de la curva.",
        "corrShort": "corregida",
        "beforeTerm": "Nació {e} antes y faltan {t} para la fecha prevista de parto. Las curvas empiezan en el día 0, que en edad corregida es la fecha prevista, así que hasta entonces no hay percentil que dibujar.",
        "notCorrected": "Nació {e} antes: menos de 3 semanas, así que la calculadora usa la edad desde el nacimiento, como Feed Flow.",
        "check": "¿Revisas esta medida?",
        "checkWhy": "{v} está muy fuera de lo habitual para esta edad. Puede ser un error de unidades, como libras en vez de kilos, o gramos en vez de kilos.",
        "showAnyway": "Mostrarla igualmente",
        "aria": "Curva de crecimiento con las líneas de los percentiles 3, 15, 50, 85 y 97 de la OMS",
        "dotAria": "Tu bebé: {v} a los {a}, {p}.",
        "outLow": "por debajo de la línea del percentil 3", "outHigh": "por encima de la línea del percentil 97",
    },
}

COPY = {
    "en": {
        "q1": "Boy or girl", "girl": "Girl", "boy": "Boy",
        "sexWhy": "The WHO publishes one table for boys and one for girls, so a percentile needs one of the two.",
        "q2": "Age", "byDates": "Dates", "byAge": "Age", "born": "Born", "measured": "Measured", "ageN": "Age", "weeks": "weeks", "months": "months",
        "q3": "Born early?", "early": "Born 3 weeks or more before the due date", "gaLabel": "Weeks of pregnancy at birth", "gaW": "weeks", "gaD": "days",
        "earlyHint": "Corrected age counts from the due date, as Feed Flow does.",
        "q4": "Measurements", "unitsLabel": "Units", "metricUnits": "kg · cm", "usUnits": "lb · in",
        "weight": "Weight", "length": "Length", "head": "Head circumference", "optional": "optional",
        "privacy": "Nothing you enter leaves this page. It is not sent, not saved and not put in the address bar.",
        "orient": "A percentile is a place in a line of 100 babies, not a grade.",
        "source": "Source", "standards": "WHO Child Growth Standards", "tableUsed": "Table used:",
        "tableNote": "the WHO's expanded table, by day of age.",
        "info": "How this is worked out",
        "resp": "This compares one measurement with the WHO's reference tables. It is not an assessment of your baby. Check the measurement and talk to your own health professional.",
        "leadH": "One measurement is one dot.",
        "lead": "Feed Flow keeps every weigh-in on the same curve, next to how much your baby eats and how she grows week by week. You see the line, not only the dot, and you can hand it to your doctor as a report.",
        "download": "Download on the App Store",
        "shotAlt": "Feed Flow's Growth tab: Theo's weight at the 63rd percentile, drawn as a line of five weigh-ins between the WHO's 3rd and 97th percentile lines from birth to 3 months.",
        "noscript": "This calculator needs JavaScript. The WHO tables it uses are linked under Sources.",
        "aria": "Growth percentile calculator",
    },
    "es": {
        "q1": "Niño o niña", "girl": "Niña", "boy": "Niño",
        "sexWhy": "La OMS publica una tabla para niños y otra para niñas, así que un percentil necesita una de las dos.",
        "q2": "Edad", "byDates": "Fechas", "byAge": "Edad", "born": "Fecha de nacimiento", "measured": "Fecha de la medida", "ageN": "Edad", "weeks": "semanas", "months": "meses",
        "q3": "¿Nació antes de tiempo?", "early": "Nació 3 semanas o más antes de la fecha prevista", "gaLabel": "Semanas de embarazo al nacer", "gaW": "semanas", "gaD": "días",
        "earlyHint": "La edad corregida cuenta desde la fecha prevista de parto, como en Feed Flow.",
        "q4": "Medidas", "unitsLabel": "Unidades", "metricUnits": "kg · cm", "usUnits": "lb · in",
        "weight": "Peso", "length": "Longitud", "head": "Perímetro cefálico", "optional": "opcional",
        "privacy": "Nada de lo que escribes sale de esta página. No se envía, no se guarda y no aparece en la dirección.",
        "orient": "Un percentil es un lugar en una fila de 100 bebés, no una nota.",
        "source": "Fuente", "standards": "Patrones de crecimiento infantil de la OMS", "tableUsed": "Tabla usada:",
        "tableNote": "la tabla ampliada de la OMS, por día de edad.",
        "info": "Cómo se calcula",
        "resp": "Esto compara una medida con las tablas de referencia de la OMS. No es una valoración de tu bebé. Revisa la medida y habla con tu profesional de salud.",
        "leadH": "Una medida es un punto.",
        "lead": "Feed Flow guarda cada pesada en la misma curva, junto a cuánto come tu bebé y cómo crece semana a semana. Ves la línea, no solo el punto, y puedes dársela a tu médico como un informe.",
        "download": "Descargar en el App Store",
        "shotAlt": "La pestaña de crecimiento de Feed Flow: el peso de Theo en el percentil 63, una línea de cinco pesadas entre las líneas de los percentiles 3 y 97 de la OMS, del nacimiento a los 3 meses.",
        "noscript": "Esta calculadora necesita JavaScript. Las tablas de la OMS que usa están enlazadas en Fuentes.",
        "aria": "Calculadora de percentiles de crecimiento",
    },
}

INFO = {
    "en": f'''<p>For each day from birth to 24 months, the WHO's tables give three numbers: L, M and S. The calculator takes the row for your baby's age in days and turns the measurement into a z-score with them, then into a percentile. It uses the WHO's <a href="{STANDARDS}" target="_blank" rel="noopener">expanded tables</a>, the precise ones it publishes for <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">reproducing its charts</a>.</p>
<p><strong>Age.</strong> From two dates, the age is counted in days. An age typed in months counts 30.4375 days a month, the conversion the WHO's instructions give.</p>
<p><strong>Born early.</strong> If your baby came 3 weeks or more before the due date (37 weeks and 0 days of pregnancy or earlier, counting from a due date at 40 weeks), the calculator uses corrected age, counted from the due date, until 24 months from birth. For a measurement taken more than 3 weeks before the due date it draws no percentile, because the curves begin at day 0 and the baby has not reached it yet. One taken in the last 3 weeks before the due date is read at day 0. This is the rule Feed Flow uses.</p>
<p><strong>The number.</strong> It is rounded to a whole percentile. Below the 3rd line it never shows more than 2, and above the 97th never less than 98, so a number and the line it sits beside always agree.</p>
<p><strong>Home and clinic.</strong> A home scale, clothes or a feed just before can change a weight. Measuring the same way each time makes two measurements easier to compare.</p>
<p><strong>Your clinic's chart.</strong> In the US, the CDC publishes the <a href="{CDC_WHO_CHARTS}" target="_blank" rel="noopener">WHO growth charts for birth to 24 months</a>. In the UK, the RCPCH publishes <a href="{RCPCH_UK_WHO}" target="_blank" rel="noopener">UK-WHO charts for babies and children up to age 4</a>, which it says also suit moderately preterm babies born at 32 to 36 weeks. A chart on paper can read slightly differently from this page.</p>
<p><a class="text-link" href="{GUIDE}">What a percentile means, in plain words {_arrow()}</a></p>''',
    "es": f'''<p>Para cada día desde el nacimiento hasta los 24 meses, las tablas de la OMS dan tres números: L, M y S. La calculadora toma la fila de la edad de tu bebé en días, convierte la medida en una puntuación z con esos números y después en un percentil. Usa las <a href="{STANDARDS}" target="_blank" rel="noopener">tablas ampliadas</a> de la OMS (en inglés), las precisas que publica para <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">reproducir sus gráficas</a>.</p>
<p><strong>Edad.</strong> Con dos fechas, la edad se cuenta en días. Una edad escrita en meses cuenta 30.4375 días por mes, la conversión que dan las instrucciones de la OMS.</p>
<p><strong>Si nació antes de tiempo.</strong> Si tu bebé nació 3 semanas o más antes de la fecha prevista (37 semanas y 0 días de embarazo o antes, contando la fecha prevista a las 40 semanas), la calculadora usa la edad corregida, contada desde la fecha prevista, hasta los 24 meses desde el nacimiento. Para una medida tomada más de 3 semanas antes de la fecha prevista no dibuja ningún percentil, porque las curvas empiezan en el día 0 y el bebé aún no ha llegado. Una medida tomada en las 3 últimas semanas antes de la fecha prevista se lee en el día 0. Es la misma regla que usa Feed Flow.</p>
<p><strong>El número.</strong> Se redondea a un percentil entero. Por debajo de la línea del 3 nunca muestra más de 2, y por encima de la del 97 nunca menos de 98, así el número y la línea junto a la que queda siempre coinciden.</p>
<p><strong>En casa y en la consulta.</strong> Una báscula de casa, la ropa o una toma justo antes pueden cambiar un peso. Medir siempre de la misma forma hace que dos medidas se comparen mejor.</p>
<p><strong>La gráfica de tu consulta.</strong> En Estados Unidos, los CDC publican las <a href="{CDC_WHO_CHARTS}" target="_blank" rel="noopener">gráficas de crecimiento de la OMS del nacimiento a los 24 meses</a> (en inglés). En el Reino Unido, el RCPCH publica <a href="{RCPCH_UK_WHO}" target="_blank" rel="noopener">gráficas UK-WHO para bebés y niños hasta los 4 años</a> (en inglés), y dice que sirven también para bebés moderadamente prematuros, nacidos entre las 32 y las 36 semanas. Una gráfica en papel puede leerse un poco distinta a esta página.</p>
<p><a class="text-link" href="{GUIDE}">Qué significa un percentil, en palabras sencillas (en inglés) {_arrow()}</a></p>''',
}


def _client_data(lang):
    ui = dict(UI[lang])
    ui["tables"] = {k: f'{TABLE_NAMES[lang][k.split("-")[0]]}, {TABLE_NAMES[lang][k.split("-")[1]]}' for k in WHO["tables"]}
    ui["tableName"] = {m: TABLE_NAMES[lang][m] for m in ("weight", "length", "head")}
    ui["tableLinks"] = {k: t["page"] for k, t in WHO["tables"].items()}
    return json.dumps({"d": NODES, "t": _client_tables(), "ui": ui}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def _select(name, values, selected, label):
    opts = "".join(f'<option value="{v}"{" selected" if v == selected else ""}>{v}</option>' for v in values)
    return f'<select id="{name}" aria-label="{label}">{opts}</select>'


def _field(key, label, unit, c, optional=False):
    extra = f' <span class="gp-opt">({c["optional"]})</span>' if optional else ""
    oz = f'<span class="gp-num gp-oz" hidden><input id="gpWoz" type="text" inputmode="decimal" autocomplete="off" aria-label="{c["weight"]}, oz"><span>oz</span></span>' if key == "weight" else ""
    return (f'<div class="gp-field"><label for="gp-{key}">{label}{extra}</label><div class="gp-nums"><span class="gp-num">'
            f'<input id="gp-{key}" type="text" inputmode="decimal" autocomplete="off"><span class="gp-unit" data-unit="{key}">{unit}</span></span>{oz}</div></div>')


def _tool_html(lang):
    c = COPY[lang]
    data = _client_data(lang)
    ga = _select("gpGaW", list(range(22, 38)), 34, c["gaLabel"] + ", " + c["gaW"])
    gad = _select("gpGaD", list(range(0, 7)), 0, c["gaLabel"] + ", " + c["gaD"])
    shot = ('<figure class="gp-shot"><img src="/screens/how/growth-360.webp" srcset="/screens/how/growth-360.webp 1x, /screens/how/growth-720.webp 2x" '
            f'width="360" height="783" loading="lazy" decoding="async" alt="{escape(c["shotAlt"], quote=True)}"></figure>')
    return f'''<section class="gp" id="tool" aria-label="{c["aria"]}"><div class="wrap"><div class="gp-grid">
<form class="gp-ask" id="gpForm" action="#" autocomplete="off" onsubmit="return false">
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">1</span>{c["q1"]}</legend><div class="mt-chips"><label class="mt-chip"><input type="radio" name="sex" value="girls"><span>{c["girl"]}</span></label><label class="mt-chip"><input type="radio" name="sex" value="boys"><span>{c["boy"]}</span></label></div><p class="mt-hint">{c["sexWhy"]}</p></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">2</span>{c["q2"]}</legend><div class="gp-seg" role="group" aria-label="{c["q2"]}"><button type="button" data-mode="dates" aria-pressed="true">{c["byDates"]}</button><button type="button" data-mode="age" aria-pressed="false">{c["byAge"]}</button></div>
<div class="gp-dates" id="gpDates"><label class="gp-date"><span>{c["born"]}</span><input type="date" id="gpBorn"></label><label class="gp-date"><span>{c["measured"]}</span><input type="date" id="gpMeasured"></label></div>
<div class="gp-age" id="gpAge" hidden><span class="gp-num"><input id="gpAgeN" type="text" inputmode="decimal" autocomplete="off" aria-label="{c["ageN"]}"></span><div class="mt-chips"><label class="mt-chip"><input type="radio" name="ageUnit" value="weeks"><span>{c["weeks"]}</span></label><label class="mt-chip"><input type="radio" name="ageUnit" value="months" checked><span>{c["months"]}</span></label></div></div></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">3</span>{c["q3"]}</legend><label class="gp-switch"><input type="checkbox" id="gpEarly" role="switch"><span class="gp-track" aria-hidden="true"></span><span>{c["early"]}</span></label>
<div class="gp-ga" id="gpGa" hidden><p class="gp-ga-label">{c["gaLabel"]}</p><div class="gp-ga-row">{ga}<span>{c["gaW"]}</span>{gad}<span>{c["gaD"]}</span></div><p class="mt-hint">{c["earlyHint"]}</p></div></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">4</span>{c["q4"]}</legend><div class="gp-seg gp-units" role="group" aria-label="{c["unitsLabel"]}"><button type="button" data-units="metric" aria-pressed="true">{c["metricUnits"]}</button><button type="button" data-units="us" aria-pressed="false">{c["usUnits"]}</button></div>
{_field("weight", c["weight"], "kg", c)}{_field("length", c["length"], "cm", c, True)}{_field("head", c["head"], "cm", c, True)}
<p class="gp-private">{c["privacy"]}</p></fieldset>
</form>
<div class="gp-answer"><div class="gp-tabs" id="gpTabs" role="tablist" hidden></div><p class="gp-chart-title" id="gpChartTitle"></p><div class="gp-chart" id="gpChart"></div>
<div class="gp-result" id="gpResult" aria-live="polite"><noscript><p class="mt-empty">{c["noscript"]}</p></noscript></div>
<p class="gp-orient">{c["orient"]}</p>
<p class="gp-source">{c["source"]}: <a href="{STANDARDS}" target="_blank" rel="noopener">{c["standards"]}</a>. {c["tableUsed"]} <a id="gpTableLink" href="{WHO["tables"]["weight-girls"]["page"]}" target="_blank" rel="noopener"><span id="gpTableName"></span></a>, {c["tableNote"]}</p>
<details class="gp-info"><summary><span class="gp-i" aria-hidden="true">i</span>{c["info"]}</summary><div>{INFO[lang]}</div></details>
<p class="mt-resp">{c["resp"]}</p></div>
</div>
<div class="gp-app"><div class="gp-app-text"><p class="gp-app-h">{c["leadH"]}</p><p>{c["lead"]}</p><div class="hero-cta"><a class="btn btn-primary" href="{escape(store("website_tool_percentile"))}"><svg class="apple" aria-hidden="true"><use href="/assets/icons.svg#apple"/></svg>{c["download"]}</a>{qr_block("website_qr_tool", lang)}</div></div>{shot}</div>
</div><script type="application/json" id="gpData">{data}</script><script defer src="/tools/growth-percentile.js"></script></section>'''


def _sources(lang):
    rows = []
    for key, t in WHO["tables"].items():
        metric, sex = key.split("-")
        name = f'{TABLE_NAMES[lang][metric]}, {TABLE_NAMES[lang][sex]}'
        rows.append(f'<li>{escape(name)}: <a href="{t["url"]}" target="_blank" rel="noopener">{t["file"]}</a>'
                    + (f', descargada el {t["fetched"]}.' if lang == "es" else f', downloaded {t["fetched"]}.') + '</li>')
    if lang == "es":
        head = f'<p>Todas las tablas son de los <a href="{STANDARDS}" target="_blank" rel="noopener">Patrones de crecimiento infantil de la OMS</a> (en inglés), del nacimiento a los 730 días.</p>'
        tail = f'<p>Cómo pasar de días a meses: <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">instrucciones de la OMS para las tablas ampliadas</a> (en inglés, PDF).</p>'
    else:
        head = f'<p>Every table is from the <a href="{STANDARDS}" target="_blank" rel="noopener">WHO Child Growth Standards</a>, birth to 730 days.</p>'
        tail = f'<p>Days to months: <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">the WHO\'s instructions for the expanded tables</a> (PDF).</p>'
    return head + "<ul>" + "".join(rows) + "</ul>" + tail


BODY = {
    "en": lambda: f'''<section id="read-the-chart"><h2>How to read the chart</h2>
<p>Each line is one percentile from the WHO's table for your baby's sex. The middle line is the 50th: half the babies in the WHO's reference measure less at that age, half more. The dot is your measurement, at your baby's age. The line nearest the dot is the percentile it is closest to.</p>
<p>One dot is one moment. Growth is read as a line of dots over weeks and months, and that is what a health professional looks at.</p></section>
<section id="what-it-does-not-do"><h2>What the calculator does not do</h2>
<ul><li>It does not say whether a measurement is good or bad, and gives no target weight.</li><li>It does not predict how your baby will grow.</li><li>It does not keep anything. Close the page and the numbers are gone.</li></ul></section>
<section id="sources"><h2>Sources</h2>{_sources("en")}</section>''',
    "es": lambda: f'''<section id="leer-la-grafica"><h2>Cómo leer la gráfica</h2>
<p>Cada línea es un percentil de la tabla de la OMS para el sexo de tu bebé. La línea del medio es el percentil 50: la mitad de los bebés de la referencia de la OMS miden menos a esa edad y la otra mitad más. El punto es tu medida, a la edad de tu bebé. La línea más cercana al punto es el percentil al que más se acerca.</p>
<p>Un punto es un momento. El crecimiento se lee como una línea de puntos a lo largo de semanas y meses, y eso es lo que mira un profesional de salud.</p></section>
<section id="lo-que-no-hace"><h2>Lo que la calculadora no hace</h2>
<ul><li>No dice si una medida es buena o mala, ni da un peso objetivo.</li><li>No predice cómo crecerá tu bebé.</li><li>No guarda nada. Cierra la página y los números desaparecen.</li></ul></section>
<section id="sources"><h2>Fuentes</h2>{_sources("es")}</section>''',
}

FAQS = {
    "en": [
        ("What does the 50th percentile mean?", "Of 100 babies of the same age and sex in the WHO's reference, about 50 measure less and about 50 measure more. It is a place in the line, not a target."),
        ("Does the calculator use corrected age for a baby born early?", "Yes, when the baby came 3 weeks or more before the due date, until 24 months from birth. More than 3 weeks before the due date it draws no percentile. This is the same rule Feed Flow uses."),
        ("Is anything I enter saved or sent?", "No. The calculation happens on your phone or computer. Nothing is sent, saved or put in the address bar."),
        ("Why does it stop at 24 months?", "At 2 years the WHO's length table changes from lying length to standing height, and Feed Flow's growth curves also cover birth to 24 months."),
    ],
    "es": [
        ("¿Qué significa el percentil 50?", "De 100 bebés de la misma edad y sexo en la referencia de la OMS, unos 50 miden menos y unos 50 miden más. Es un lugar en la fila, no un objetivo."),
        ("¿La calculadora usa la edad corregida si nació antes de tiempo?", "Sí, cuando el bebé nació 3 semanas o más antes de la fecha prevista, hasta los 24 meses desde el nacimiento. Si faltan más de 3 semanas para la fecha prevista no dibuja ningún percentil. Es la misma regla que usa Feed Flow."),
        ("¿Se guarda o se envía algo de lo que escribo?", "No. El cálculo se hace en tu teléfono o tu ordenador. No se envía nada, no se guarda nada y nada aparece en la dirección."),
        ("¿Por qué llega solo hasta los 24 meses?", "A los 2 años la tabla de longitud de la OMS pasa de la longitud acostado a la talla de pie, y las curvas de crecimiento de Feed Flow también cubren del nacimiento a los 24 meses."),
    ],
}

_PAIR = [("en", f"{SITE}/{EN_SLUG}"), ("es", f"{SITE}/{ES_SLUG}"), ("x-default", f"{SITE}/{EN_SLUG}")]
_IMAGE = {"image": "/screens/how/growth-360.webp", "srcset": "/screens/how/growth-360.webp 1x, /screens/how/growth-720.webp 2x", "width": 360, "height": 783}
_CITES = [STANDARDS] + [WHO["tables"][k]["page"] for k in ("weight-girls", "length-girls", "head-girls")] + [INSTRUCTIONS, CDC_WHO_CHARTS, RCPCH_UK_WHO]

PERCENTILE_TOOLS = [
    {
        "slug": EN_SLUG, "file": EN_SLUG + ".html", "active": "growth", "guide": True, "tool": True, "no_tiers": True, "date": DATE,
        "title": "Baby Growth Percentile Calculator (WHO, Birth to 24 Months) | Feed Flow",
        "description": "Enter your baby's weight, length or head size and age, and see the WHO percentile as a dot on the curve. Corrected age for babies born early. Nothing you type leaves the page.",
        "eyebrow": "Growth percentile calculator", "h1": "Where does this measurement sit on the WHO curve?",
        "intro": "Weight, length and head size against the WHO Child Growth Standards, from birth to 24 months.",
        **_IMAGE, "alt": COPY["en"]["shotAlt"],
        "tool_html": _tool_html("en"), "body": BODY["en"](), "faqs": FAQS["en"],
        "related": [(GUIDE, "What a growth percentile means"), ("/growth-development", "Growth & development in Feed Flow"), ("/baby-report", "Baby Reports")],
        "hreflang": _PAIR, "es_twin": "/" + ES_SLUG, "citations": _CITES,
    },
    {
        "slug": ES_SLUG, "file": ES_SLUG + ".html", "active": "growth", "lang": "es", "ui": "es", "guide": True, "tool": True, "no_tiers": True, "date": DATE,
        "title": "Calculadora de percentiles del bebé (OMS, 0 a 24 meses) | Feed Flow",
        "description": "Escribe el peso, la longitud o el perímetro cefálico y la edad de tu bebé, y ve el percentil de la OMS como un punto en la curva. Edad corregida si nació antes de tiempo. Nada sale de la página.",
        "eyebrow": "Calculadora de percentiles", "h1": "¿Dónde queda esta medida en la curva de la OMS?",
        "intro": "Peso, longitud y perímetro cefálico frente a los Patrones de crecimiento infantil de la OMS, del nacimiento a los 24 meses.",
        **_IMAGE, "alt": COPY["es"]["shotAlt"],
        "tool_html": _tool_html("es"), "body": BODY["es"](), "faqs": FAQS["es"],
        "related": [("/es/crecimiento-y-desarrollo", "Crecimiento y desarrollo en Feed Flow"), ("/es/informe-del-bebe", "Informe del bebé"), ("/es", "Feed Flow en español")],
        "hreflang": _PAIR, "translation_of": EN_SLUG, "citations": _CITES,
    },
]

PERCENTILE_QUERIES = {
    EN_SLUG: ["baby growth percentile calculator", "baby weight percentile calculator", "WHO growth chart calculator", "baby head circumference percentile", "baby length percentile calculator", "corrected age percentile calculator"],
    ES_SLUG: ["calculadora de percentiles bebé", "percentil de peso del bebé", "curvas de crecimiento OMS calculadora", "percentil perímetro cefálico bebé"],
}

# Short paragraphs that lead to the calculator, placed after the first paragraph of each page's body.
PERCENTILE_LINKS = {
    "guides/who-growth-percentiles": f'<p>To place one measurement on the WHO curve, use the <a href="/{EN_SLUG}">growth percentile calculator</a>. It draws the dot on the WHO lines for weight, length or head size, from birth to 24 months.</p>',
    "growth-development": f'<p>Have a single measurement from a check-up? The <a href="/{EN_SLUG}">growth percentile calculator</a> places it on the WHO curve, with nothing saved or sent.</p>',
    "es/crecimiento-y-desarrollo": f'<p>¿Tienes una sola medida de una revisión? La <a href="/{ES_SLUG}">calculadora de percentiles</a> la sitúa en la curva de la OMS, sin guardar ni enviar nada.</p>',
}


def inject_percentile_links(pages):
    for page in pages:
        para = PERCENTILE_LINKS.get(page["slug"])
        if not para or para in page["body"]:
            continue
        at = page["body"].find("</p>")
        page["body"] = page["body"][: at + 4] + para + page["body"][at + 4:] if at >= 0 else para + page["body"]


def percentile_card(lang="en"):
    """A card for /resources (en) or /es/guias (es), same markup as the guide cards."""
    page = PERCENTILE_TOOLS[0] if lang == "en" else PERCENTILE_TOOLS[1]
    tag = "Tool" if lang == "en" else "Herramienta"
    title = page["title"].rsplit(" | ", 1)[0]
    return f'<a class="resource-card" href="/{page["slug"]}"><span class="tag">{tag}</span><h3>{escape(title)}</h3><p>{escape(page["description"])}</p>{_arrow()}</a>'
