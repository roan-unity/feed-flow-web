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
FR_SLUG = "fr/outils/calculateur-de-percentiles-bebe"
STANDARDS = WHO["standards_page"]
INSTRUCTIONS = "https://cdn.who.int/media/docs/default-source/child-growth/child-growth-standards/indicators/instructions-en.pdf"
CDC_WHO_CHARTS = "https://www.cdc.gov/growthcharts/who-charts.html"
RCPCH_UK_WHO = "https://www.rcpch.ac.uk/resources/uk-who-growth-charts-0-4-years"
GUIDE = "/guides/who-growth-percentiles"
# France: the carnet de santé has carried French reference curves (AFPA-Inserm/CRESS-CompuGroup Medical 2018) since
# 1 April 2018 (Inserm press release, 6 March 2018). Canada: the CPS and three other national bodies recommend the WHO
# charts (2010 collaborative statement, still current). 125 countries had adopted the WHO standards by April 2011.
INSERM_FR_2018 = "https://presse.inserm.fr/de-nouvelles-courbes-de-croissance-de-reference-francaises/30775/"
CPS_WHO_FR = "https://cps.ca/fr/media/courbes-de-croissance-oms"
WHO_ADOPTION = "https://pubmed.ncbi.nlm.nih.gov/22717390/"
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
    "fr": {"weight": "Poids selon l'âge", "length": "Taille selon l'âge", "head": "Périmètre crânien selon l'âge", "boys": "garçons", "girls": "filles"},
}


def _fr(v):
    """French typography for every French string: a non-breaking space before : ; ? ! and inside « »."""
    if isinstance(v, dict):
        return {k: _fr(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return type(v)(_fr(x) for x in v)
    if not isinstance(v, str):
        return v
    for a in (" :", " ;", " ?", " !"):
        v = v.replace(a, "\u00a0" + a[1])
    return v.replace("« ", "«\u00a0").replace(" »", "\u00a0»")

UI = {
    "en": {
        "lang": "en", "locale": "en-US", "imperial": ["US", "LR", "MM"], "defaultUnits": "us",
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
        "birth": ["At birth", "birth"], "age": {"d": "{n} {n|day|days}", "w": "{w} wk", "wd": "{w} wk {d} d", "m": "{m} mo"},
        "ageLong": {"w": "{w} {w|week|weeks}", "wd": "{w} {w|week|weeks} {d} {d|day|days}", "d": "{d} {d|day|days}"},
        "pctWord": "{ord} percentile",
        "axisUnit": "mo",
        "need": "Choose boy or girl, add the age and one measurement, and the dot appears on the curve.",
        "needSex": "Choose boy or girl to see a percentile.", "needAge": "Add the age to see a percentile.",
        "needValue": "Add a weight, length or head measurement.",
        "badDates": "The measuring date is before the birth date. Check the two dates.",
        "futureDate": "The measuring date is in the future. Check the date.",
        "notNumber": "That does not look like a number. Check what you typed.",
        "past": "This calculator stops at 24 months. After 2 years the WHO measures length standing up, so these tables no longer apply.",
        "pastLink": "How the WHO says to use its growth tables (PDF, in English)",
        "corrected": "Compared at corrected age: {c} from the due date, not {k} since birth. Born {e} early, and corrected age counts until 24 months from birth.",
        "atBirth": "Born {e} early and measured {t} before the due date, so this is compared at birth, day 0 on the curve.",
        "corrShort": "corrected",
        "beforeTerm": "Born {e} early, so the due date is still {t} away. The curves start at day 0, which in corrected age is the due date, so there is no percentile to draw this early.",
        "notCorrected": "Born {e} early: 3 weeks or less, so the calculator uses age from birth, as Feed Flow does.",
        "check": "Double-check this measurement?",
        "checkWhy": "{v} is far outside the usual range for this age. It might be a slip in the units, like kilograms typed as pounds.",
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
        "age": {"d": "{n} {n|día|días}", "w": "{w} sem", "wd": "{w} sem {d} d", "m": "{m} m"},
        "ageLong": {"w": "{w} {w|semana|semanas}", "wd": "{w} {w|semana|semanas} y {d} {d|día|días}", "d": "{d} {d|día|días}"},
        "pctWord": "percentil {n}",
        "axisUnit": "meses",
        "need": "Elige niño o niña, añade la edad y una medida, y el punto aparece en la curva.",
        "needSex": "Elige niño o niña para ver un percentil.", "needAge": "Añade la edad para ver un percentil.",
        "needValue": "Añade un peso, una longitud o el perímetro de la cabeza.",
        "badDates": "La fecha de la medida es anterior a la de nacimiento. Revisa las dos fechas.",
        "past": "Esta calculadora llega hasta los 24 meses. Después de los 2 años la OMS mide la talla de pie, y estas tablas ya no sirven.",
        "pastLink": "Cómo indica la OMS usar sus tablas de crecimiento (PDF, en inglés)",
        "corrected": "Comparado con la edad corregida: {c} desde la fecha prevista de parto, no {k} desde el nacimiento. Nació {e} antes, y la edad corregida se usa hasta los 24 meses desde el nacimiento.",
        "atBirth": "Nació {e} antes y faltan {t} para la fecha prevista de parto, así que se compara con el nacimiento, el día 0 de la curva.",
        "corrShort": "corregida",
        "beforeTerm": "Nació {e} antes y faltan {t} para la fecha prevista de parto. Las curvas empiezan en el día 0, que en edad corregida es la fecha prevista, así que hasta entonces no hay percentil que dibujar.",
        "notCorrected": "Nació {e} antes: 3 semanas o menos, así que la calculadora usa la edad desde el nacimiento, como Feed Flow.",
        "check": "¿Revisas esta medida?",
        "checkWhy": "{v} está muy fuera de lo habitual para esta edad. Puede ser un error de unidades, como libras en vez de kilos, o gramos en vez de kilos.",
        "showAnyway": "Mostrarla igualmente",
        "aria": "Curva de crecimiento con las líneas de los percentiles 3, 15, 50, 85 y 97 de la OMS",
        "dotAria": "Tu bebé: {v} a los {a}, {p}.",
        "outLow": "por debajo de la línea del percentil 3", "outHigh": "por encima de la línea del percentil 97",
    },
    "fr": _fr({
        "lang": "fr", "locale": "fr-FR", "imperial": ["US", "LR", "MM"],
        "ord": "fr", "lines": ["3e", "15e", "50e", "85e", "97e"],
        "metric": {"weight": "poids", "length": "taille", "head": "périmètre crânien"},
        "metricCap": {"weight": "Poids", "length": "Taille", "head": "Périmètre crânien"},
        "tab": {"weight": "Poids", "length": "Taille", "head": "Tête"},
        "sexWord": {"girls": "filles", "boys": "garçons"},
        "inside": {"weight": "Sur 100 {sex} de cet âge, environ {p} pèsent moins et environ {q} pèsent plus.",
                   "length": "Sur 100 {sex} de cet âge, environ {p} mesurent moins et environ {q} mesurent plus.",
                   "head": "Sur 100 {sex} de cet âge, environ {p} ont une tête plus petite et environ {q} une tête plus grande."},
        "pctFor": "{M} au {ord} percentile.",
        "below": "{M} : sous la ligne du 3e percentile.", "above": "{M} : au-dessus de la ligne du 97e percentile.",
        "belowWhy": "Cette ligne est tracée pour que 3 bébés sur 100 de la référence de l'OMS se trouvent en dessous. Montrez cette mesure à votre médecin ou à votre pédiatre, avec l'âge et les conditions de la mesure.",
        "aboveWhy": "Cette ligne est tracée pour que 3 bébés sur 100 de la référence de l'OMS se trouvent au-dessus. Montrez cette mesure à votre médecin ou à votre pédiatre, avec l'âge et les conditions de la mesure.",
        "chartTitle": "{t}, {sex}", "chartTitleEmpty": "{t} (choisissez Fille ou Garçon)",
        "units": {"kg": "kg", "lb": "lb", "cm": "cm", "in": "po", "oz": "oz"},
        "age": {"d": "{n} {n|jour|jours}", "w": "{w} sem", "wd": "{w} sem {d} j", "m": "{m} mois"},
        "ageLong": {"w": "{w} {w|semaine|semaines}", "wd": "{w} {w|semaine|semaines} et {d} {d|jour|jours}", "d": "{d} {d|jour|jours}"},
        "pctWord": "{ord} percentile",
        "axisUnit": "mois",
        "need": "Choisissez fille ou garçon, indiquez l'âge et une mesure : le point apparaît sur la courbe.",
        "needSex": "Choisissez fille ou garçon pour voir un percentile.", "needAge": "Indiquez l'âge pour voir un percentile.",
        "needValue": "Indiquez un poids, une taille ou un périmètre crânien.",
        "badDates": "La date de la mesure est avant la date de naissance. Vérifiez les deux dates.",
        "past": "Ce calculateur s'arrête à 24 mois. Après 2 ans, l'OMS mesure la taille debout, et ces tables ne s'appliquent plus.",
        "pastLink": "Comment l'OMS indique d'utiliser ses tables de croissance (PDF, en anglais)",
        "corrected": "Comparaison à l'âge corrigé : {c} depuis 40\u00a0SA, et non {k} depuis la naissance. Votre bébé est né {e} avant 40\u00a0SA, et l'âge corrigé s'applique jusqu'à 24 mois après la naissance.",
        "atBirth": "Votre bébé est né {e} avant 40\u00a0SA, et la mesure a été prise {t} avant 40\u00a0SA : elle est donc comparée à la naissance, au jour 0 de la courbe.",
        "corrShort": "d'âge corrigé",
        "beforeTerm": "Votre bébé est né {e} avant 40\u00a0SA, et ces 40\u00a0SA n'arrivent que dans {t}. Les courbes commencent au jour 0, qui correspond en âge corrigé à 40\u00a0SA : il n'y a donc pas encore de percentile à tracer.",
        "notCorrected": "Votre bébé est né {e} avant 40\u00a0SA : 3 semaines ou moins, donc le calculateur utilise l'âge depuis la naissance, comme Feed Flow.",
        "check": "Vérifier cette mesure ?",
        "checkWhy": "{v} est très loin des valeurs habituelles à cet âge. C'est peut-être une erreur d'unité, par exemple des lb (livres anglaises) au lieu de kg, ou des grammes au lieu de kilos.",
        "showAnyway": "L'afficher quand même",
        "aria": "Courbe de croissance avec les lignes des 3e, 15e, 50e, 85e et 97e percentiles de l'OMS",
        "dotAria": "Votre bébé : {v} à {a}, {p}.",
        "outLow": "sous la ligne du 3e percentile", "outHigh": "au-dessus de la ligne du 97e percentile",
    }),
}

COPY = {
    "en": {
        "q1": "Boy or girl", "girl": "Girl", "boy": "Boy",
        "sexWhy": "The WHO publishes one table for boys and one for girls, so a percentile needs one of the two.",
        "q2": "Age", "byDates": "Dates", "byAge": "Age", "born": "Born", "measured": "Measured", "ageN": "Age", "weeks": "weeks", "months": "months",
        "q3": "Born early?", "early": "Born more than 3 weeks before the due date", "gaLabel": "Weeks of pregnancy at birth", "gaW": "weeks", "gaD": "days",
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
        "lead": "Feed Flow keeps every weigh-in on the same curve, next to how much your baby eats and how your baby grows week by week. You see the line, not only the dot. The weight curve is free. Length and head on the WHO curve are part of Premium, and so is the report you can hand to your doctor.",
        "download": "Download on the App Store",
        "shotAlt": "Feed Flow's Growth tab: Maya's weight at the 54th percentile, drawn as a line of weigh-ins inside the WHO range from the 3rd to the 97th percentile, birth to 6 months.",
        "noscript": "This calculator needs JavaScript. The WHO tables it uses are linked under Sources.",
        "aria": "Growth percentile calculator",
    },
    "es": {
        "q1": "Niño o niña", "girl": "Niña", "boy": "Niño",
        "sexWhy": "La OMS publica una tabla para niños y otra para niñas, así que un percentil necesita una de las dos.",
        "q2": "Edad", "byDates": "Fechas", "byAge": "Edad", "born": "Fecha de nacimiento", "measured": "Fecha de la medida", "ageN": "Edad", "weeks": "semanas", "months": "meses",
        "q3": "¿Nació antes de tiempo?", "early": "Nació más de 3 semanas antes de la fecha prevista", "gaLabel": "Semanas de embarazo al nacer", "gaW": "semanas", "gaD": "días",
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
        "download": "Descargar en la App Store",
        "shotAlt": "La pestaña de crecimiento de Feed Flow, en inglés: el peso de Maya en el percentil 54, una línea de pesadas dentro del rango de la OMS entre los percentiles 3 y 97, del nacimiento a los 6 meses.",
        "noscript": "Esta calculadora necesita JavaScript. Las tablas de la OMS que usa están enlazadas en Fuentes.",
        "aria": "Calculadora de percentiles de crecimiento",
    },
    "fr": _fr({
        "q1": "Fille ou garçon", "girl": "Fille", "boy": "Garçon",
        "sexWhy": "L'OMS publie une courbe pour les filles et une pour les garçons : il faut choisir l'une des deux pour obtenir un percentile.",
        "q2": "Âge", "byDates": "Dates", "byAge": "Âge", "born": "Date de naissance", "measured": "Date de la mesure", "ageN": "Âge", "weeks": "semaines", "months": "mois",
        "q3": "Né avant terme ?", "early": "Né avant 37\u00a0SA", "gaLabel": "Semaines d'aménorrhée (SA) à la naissance", "gaW": "SA", "gaD": "jours",
        "earlyHint": "L'âge corrigé est compté ici à partir de 40\u00a0SA, comme dans les courbes de l'OMS. En France, la date prévue d'accouchement est fixée à 41\u00a0SA (<a href=\"https://www.sante.fr/node/1068443\" target=\"_blank\" rel=\"noopener\">source</a>) : votre équipe médicale peut donc compter une semaine de moins.",
        "q4": "Mesures", "unitsLabel": "Unités", "metricUnits": "kg · cm", "usUnits": "lb · po",
        "weight": "Poids", "length": "Taille", "head": "Périmètre crânien", "optional": "facultatif",
        "privacy": "Rien de ce que vous saisissez ne quitte cette page : rien n'est envoyé, rien n'est enregistré, rien n'apparaît dans l'adresse.",
        "orient": "Un percentile, c'est une place parmi 100 bébés, pas une note.",
        "source": "Source", "standards": "Normes de croissance de l'enfant de l'OMS", "tableUsed": "Table utilisée :",
        "tableNote": "la table détaillée de l'OMS, jour par jour (en anglais).",
        "localNote": f'En France, le carnet de santé utilise depuis 2018 des <a href="{INSERM_FR_2018}" target="_blank" rel="noopener">courbes françaises</a> : le percentile affiché ici peut donc différer de celui du carnet. Au Canada, la Société canadienne de pédiatrie recommande les <a href="{CPS_WHO_FR}" target="_blank" rel="noopener">courbes de l\'OMS</a>, comme de nombreux pays.',
        "info": "Comment c'est calculé",
        "resp": "Ce calcul compare une mesure aux tables de référence de l'OMS. Ce n'est pas une évaluation de votre bébé. Vérifiez la mesure et parlez-en avec votre médecin ou votre pédiatre.",
        "leadH": "Une mesure, c'est un point.",
        "lead": "Feed Flow garde chaque pesée sur la même courbe, à côté de ce que mange votre bébé et de sa croissance semaine après semaine. Vous voyez la ligne, pas seulement le point, et vous pouvez la montrer à votre médecin sous forme de rapport.",
        "download": "Télécharger dans l'App\u00a0Store",
        "shotNote": "Capture de l'application en anglais.",
        "shotAlt": "Capture de l'application Feed Flow, en anglais. L'onglet Croissance montre le poids de Maya au 54e percentile, une ligne de pesées dans la plage de l'OMS entre le 3e et le 97e percentile, de la naissance à 6 mois.",
        "noscript": "Ce calculateur a besoin de JavaScript. Les tables de l'OMS qu'il utilise sont en lien dans la partie Sources.",
        "aria": "Calculateur de percentiles de croissance",
    }),
}
STORE_TAG = {"en": "website_tool_percentile", "es": "website_tool_percentile", "fr": "website_tool_percentile_fr"}

INFO = {
    "en": f'''<p>The WHO publishes a table for each day of age, from birth to 24 months. We find your baby's day in the table and see where the measurement falls. The calculator uses the WHO's <a href="{STANDARDS}" target="_blank" rel="noopener">expanded tables</a>, the precise ones it publishes for <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">reproducing its charts</a>.</p>
<p><strong>Age.</strong> From two dates, the age is counted in days. An age typed in months is turned into days the way the WHO's instructions say.</p>
<p><strong>Born early.</strong> If your baby came more than 3 weeks before the due date (before 37 weeks of pregnancy, counting from a due date at 40 weeks), the calculator uses corrected age, counted from the due date, until 24 months from birth. For a measurement taken more than 3 weeks before the due date it draws no percentile, because the curves begin at day 0 and the baby has not reached it yet. One taken in the last 3 weeks before the due date is read at day 0. This is the rule Feed Flow uses.</p>
<p><strong>The number.</strong> It is rounded to a whole percentile. Below the 3rd line it never shows more than 2, and above the 97th never less than 98, so a number and the line it sits beside always agree.</p>
<p><strong>Home and clinic.</strong> A home scale, clothes or a feed just before can change a weight. Measuring the same way each time makes two measurements easier to compare.</p>
<p><strong>Your clinic's chart.</strong> In the US, the CDC publishes the <a href="{CDC_WHO_CHARTS}" target="_blank" rel="noopener">WHO growth charts for birth to 24 months</a>. In the UK, the RCPCH publishes <a href="{RCPCH_UK_WHO}" target="_blank" rel="noopener">UK-WHO charts for babies and children up to age 4</a>, which it says also suit moderately preterm babies born at 32 to 36 weeks. A chart on paper can read slightly differently from this page.</p>
<p><a class="text-link" href="{GUIDE}">What a percentile means, in plain words {_arrow()}</a></p>''',
    "es": f'''<p>Para cada día desde el nacimiento hasta los 24 meses, las tablas de la OMS dan tres números: L, M y S. La calculadora toma la fila de la edad de tu bebé en días, convierte la medida en una puntuación z con esos números y después en un percentil. Usa las <a href="{STANDARDS}" target="_blank" rel="noopener">tablas ampliadas</a> de la OMS (en inglés), las precisas que publica para <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">reproducir sus gráficas</a>.</p>
<p><strong>Edad.</strong> Con dos fechas, la edad se cuenta en días. Una edad escrita en meses cuenta 30.4375 días por mes, la conversión que dan las instrucciones de la OMS.</p>
<p><strong>Si nació antes de tiempo.</strong> Si tu bebé nació más de 3 semanas antes de la fecha prevista (antes de las 37 semanas de embarazo, contando la fecha prevista a las 40 semanas), la calculadora usa la edad corregida, contada desde la fecha prevista, hasta los 24 meses desde el nacimiento. Para una medida tomada más de 3 semanas antes de la fecha prevista no dibuja ningún percentil, porque las curvas empiezan en el día 0 y el bebé aún no ha llegado. Una medida tomada en las 3 últimas semanas antes de la fecha prevista se lee en el día 0. Es la misma regla que usa Feed Flow.</p>
<p><strong>El número.</strong> Se redondea a un percentil entero. Por debajo de la línea del 3 nunca muestra más de 2, y por encima de la del 97 nunca menos de 98, así el número y la línea junto a la que queda siempre coinciden.</p>
<p><strong>En casa y en la consulta.</strong> Una báscula de casa, la ropa o una toma justo antes pueden cambiar un peso. Medir siempre de la misma forma hace que dos medidas se comparen mejor.</p>
<p><strong>La gráfica de tu consulta.</strong> En Estados Unidos, los CDC publican las <a href="{CDC_WHO_CHARTS}" target="_blank" rel="noopener">gráficas de crecimiento de la OMS del nacimiento a los 24 meses</a> (en inglés). En el Reino Unido, el RCPCH publica <a href="{RCPCH_UK_WHO}" target="_blank" rel="noopener">gráficas UK-WHO para bebés y niños hasta los 4 años</a> (en inglés), y dice que sirven también para bebés moderadamente prematuros, nacidos entre las 32 y las 36 semanas. Una gráfica en papel puede leerse un poco distinta a esta página.</p>
<p><a class="text-link" href="{GUIDE}">Qué significa un percentil, en palabras sencillas (en inglés) {_arrow()}</a></p>''',
    "fr": _fr(f'''<p>Pour chaque jour de la naissance à 24 mois, les tables de l'OMS donnent trois nombres : L, M et S. Le calculateur prend la ligne qui correspond à l'âge de votre bébé en jours, transforme la mesure en score z avec ces trois nombres, puis en percentile. Il utilise les <a href="{STANDARDS}" target="_blank" rel="noopener">tables détaillées</a> de l'OMS (en anglais), celles qu'elle publie pour <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">reproduire ses courbes</a>.</p>
<p><strong>L'âge.</strong> Avec deux dates, l'âge se compte en jours. Un âge saisi en mois compte 30,4375 jours par mois, la conversion donnée dans les instructions de l'OMS.</p>
<p><strong>Si votre bébé est né avant terme.</strong> S'il est né avant 37\u00a0SA (plus de 3 semaines avant 40\u00a0SA), le calculateur utilise l'âge corrigé, compté à partir de 40\u00a0SA, jusqu'à 24 mois après la naissance. Pour une mesure prise plus de 3 semaines avant 40\u00a0SA, il ne trace aucun percentile, car les courbes commencent au jour 0 et votre bébé n'y est pas encore arrivé. Une mesure prise dans les 3 dernières semaines avant 40\u00a0SA est lue au jour 0. C'est la règle qu'utilise Feed Flow, avec 40\u00a0SA comme référence, comme dans les courbes de l'OMS. En France, la date prévue d'accouchement est fixée à 41\u00a0SA : votre équipe médicale peut donc compter une semaine de moins.</p>
<p><strong>Le nombre.</strong> Il est arrondi au percentile entier. Sous la ligne du 3e, il n'affiche jamais plus de 2, et au-dessus de celle du 97e, jamais moins de 98 : le nombre et la ligne près de laquelle il se trouve disent toujours la même chose.</p>
<p><strong>À la maison et chez le médecin.</strong> Un pèse-bébé à la maison, les vêtements ou un repas juste avant peuvent changer un poids. Toujours mesurer de la même façon permet de mieux comparer deux mesures.</p>
<p><a class="text-link" href="{GUIDE}">Ce que veut dire un percentile, en mots simples (en anglais) {_arrow()}</a></p>'''),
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
    oz = f'<span class="gp-num gp-oz"{"" if unit == "lb" else " hidden"}><input id="gpWoz" type="text" inputmode="decimal" autocomplete="off" aria-label="{c["weight"]}, oz"><span>oz</span></span>' if key == "weight" else ""
    return (f'<div class="gp-field"><label for="gp-{key}">{label}{extra}</label><div class="gp-nums"><span class="gp-num">'
            f'<input id="gp-{key}" type="text" inputmode="decimal" autocomplete="off"><span class="gp-unit" data-unit="{key}">{unit}</span></span>{oz}</div></div>')


def _tool_html(lang):
    c = COPY[lang]
    colon = "\u00a0:" if lang == "fr" else ":"
    data = _client_data(lang)
    us = UI[lang].get("defaultUnits") == "us"  # the English page starts in pounds and inches; the script switches to metric for a region that uses it
    uw, ul = ("lb", "in") if us else ("kg", "cm")
    order = [("us", c["usUnits"]), ("metric", c["metricUnits"])] if us else [("metric", c["metricUnits"]), ("us", c["usUnits"])]
    units = "".join(f'<button type="button" data-units="{k}" aria-pressed="{str(i == 0).lower()}">{label}</button>' for i, (k, label) in enumerate(order))
    table_name = f'{TABLE_NAMES[lang]["weight"]}, {TABLE_NAMES[lang]["girls"]}'
    local = f'<p class="gp-source">{c["localNote"]}</p>' if c.get("localNote") else ""
    ga = _select("gpGaW", list(range(22, 38)), 34, c["gaLabel"] + ", " + c["gaW"])
    gad = _select("gpGaD", list(range(0, 7)), 0, c["gaLabel"] + ", " + c["gaD"])
    shot = ('<figure class="gp-shot"><img src="/screens/how/growth-360.webp" srcset="/screens/how/growth-360.webp 1x, /screens/how/growth-720.webp 2x" '
            f'width="360" height="783" loading="lazy" decoding="async" alt="{escape(c["shotAlt"], quote=True)}">' + (f'<figcaption>{c["shotNote"]}</figcaption>' if c.get("shotNote") else "") + '</figure>')
    return f'''<section class="gp" id="tool" aria-label="{c["aria"]}"><div class="wrap"><div class="gp-grid">
<form class="gp-ask" id="gpForm" action="#" autocomplete="off" onsubmit="return false">
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">1</span>{c["q1"]}</legend><div class="mt-chips"><label class="mt-chip"><input type="radio" name="sex" value="girls"><span>{c["girl"]}</span></label><label class="mt-chip"><input type="radio" name="sex" value="boys"><span>{c["boy"]}</span></label></div><p class="mt-hint">{c["sexWhy"]}</p></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">2</span>{c["q2"]}</legend><div class="gp-seg" role="group" aria-label="{c["q2"]}"><button type="button" data-mode="dates" aria-pressed="true">{c["byDates"]}</button><button type="button" data-mode="age" aria-pressed="false">{c["byAge"]}</button></div>
<div class="gp-dates" id="gpDates"><label class="gp-date"><span>{c["born"]}</span><input type="date" id="gpBorn"></label><label class="gp-date"><span>{c["measured"]}</span><input type="date" id="gpMeasured"></label></div>
<div class="gp-age" id="gpAge" hidden><span class="gp-num"><input id="gpAgeN" type="text" inputmode="decimal" autocomplete="off" aria-label="{c["ageN"]}"></span><div class="mt-chips"><label class="mt-chip"><input type="radio" name="ageUnit" value="weeks"><span>{c["weeks"]}</span></label><label class="mt-chip"><input type="radio" name="ageUnit" value="months" checked><span>{c["months"]}</span></label></div></div></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">3</span>{c["q3"]}</legend><label class="gp-switch"><input type="checkbox" id="gpEarly" role="switch"><span class="gp-track" aria-hidden="true"></span><span>{c["early"]}</span></label>
<div class="gp-ga" id="gpGa" hidden><p class="gp-ga-label">{c["gaLabel"]}</p><div class="gp-ga-row">{ga}<span>{c["gaW"]}</span>{gad}<span>{c["gaD"]}</span></div><p class="mt-hint">{c["earlyHint"]}</p></div></fieldset>
<fieldset class="mt-q"><legend><span class="mt-n" aria-hidden="true">4</span>{c["q4"]}</legend><div class="gp-seg gp-units" role="group" aria-label="{c["unitsLabel"]}">{units}</div>
{_field("weight", c["weight"], uw, c)}{_field("length", c["length"], ul, c, True)}{_field("head", c["head"], ul, c, True)}
<p class="gp-private">{c["privacy"]}</p></fieldset>
</form>
<div class="gp-answer"><div class="gp-tabs" id="gpTabs" role="tablist" hidden></div><p class="gp-chart-title" id="gpChartTitle"></p><div class="gp-chart" id="gpChart"></div>
<div class="gp-result" id="gpResult" aria-live="polite"><noscript><p class="mt-empty">{c["noscript"]}</p></noscript></div>
<p class="gp-orient">{c["orient"]}</p>
<p class="gp-source">{c["source"]}{colon} <a href="{STANDARDS}" target="_blank" rel="noopener">{c["standards"]}</a>. {c["tableUsed"]} <a id="gpTableLink" href="{WHO["tables"]["weight-girls"]["page"]}" target="_blank" rel="noopener"><span id="gpTableName">{table_name}</span></a>, {c["tableNote"]}</p>{local}
<details class="gp-info"><summary><span class="gp-i" aria-hidden="true">i</span>{c["info"]}</summary><div>{INFO[lang]}</div></details>
<p class="mt-resp">{c["resp"]}</p></div>
</div>
<div class="gp-app"><div class="gp-app-text"><p class="gp-app-h">{c["leadH"]}</p><p>{c["lead"]}</p><div class="hero-cta"><a class="btn btn-primary" href="{escape(store(STORE_TAG[lang]))}"><svg class="apple" aria-hidden="true"><use href="/assets/icons.svg#apple"/></svg>{c["download"]}</a>{qr_block("website_qr_tool", lang)}</div></div>{shot}</div>
</div><script type="application/json" id="gpData">{data}</script><script defer src="/tools/growth-percentile.js"></script></section>'''


def _fr_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    months = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    return f"{'1er' if d == 1 else d} {months[m - 1]} {y}"


def _sources(lang):
    rows = []
    for key, t in WHO["tables"].items():
        metric, sex = key.split("-")
        name = f'{TABLE_NAMES[lang][metric]}, {TABLE_NAMES[lang][sex]}'
        fetched = {"es": f', descargada el {t["fetched"]}.', "fr": f', téléchargé le {_fr_date(t["fetched"])}.'}.get(lang, "")
        if lang == "en":
            rows.append(f'<li><a href="{t["url"]}" target="_blank" rel="noopener">{escape(name)}</a></li>')
            continue
        rows.append(f'<li>{escape(name)}{"\u00a0:" if lang == "fr" else ":"} <a href="{t["url"]}" target="_blank" rel="noopener">{t["file"]}</a>' + fetched + '</li>')
    if lang == "fr":
        head = f'<p>Toutes les tables viennent des <a href="{STANDARDS}" target="_blank" rel="noopener">Normes de croissance de l\'enfant de l\'OMS</a> (en anglais), de la naissance à 730 jours.</p>'
        tail = _fr(f'''<p>Passer des jours aux mois : <a href="{INSTRUCTIONS}" target="_blank" rel="noopener">les instructions de l'OMS pour les tables détaillées</a> (en anglais, PDF).</p>
<p>Courbes du carnet de santé en France : <a href="{INSERM_FR_2018}" target="_blank" rel="noopener">Inserm, « De nouvelles courbes de croissance de référence françaises »</a>, communiqué du 6 mars 2018 (carnets distribués à partir du 1er avril 2018).</p>
<p>Courbes utilisées au Canada : <a href="{CPS_WHO_FR}" target="_blank" rel="noopener">Société canadienne de pédiatrie, « L'utilisation des courbes de croissance de l'OMS pour surveiller la croissance des enfants »</a>.</p>
<p>Pays qui utilisent les normes de l'OMS : <a href="{WHO_ADOPTION}" target="_blank" rel="noopener">de Onis et coll., « Worldwide implementation of the WHO Child Growth Standards », Public Health Nutrition, 2012</a> (en anglais) : 125 pays les avaient adoptées en avril 2011.</p>''')
    elif lang == "es":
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
    "fr": lambda: _fr(f'''<section id="lire-la-courbe"><h2>Comment lire la courbe</h2>
<p>Chaque ligne est un percentile de la table de l'OMS pour les filles ou pour les garçons. La ligne du milieu est le 50e percentile : à cet âge, la moitié des bébés de la référence de l'OMS ont une mesure plus basse, l'autre moitié une mesure plus haute. Le point, c'est votre mesure, à l'âge de votre bébé. La ligne la plus proche du point est le percentile dont il est le plus près.</p>
<p>Un point, c'est un moment. La croissance se lit comme une suite de points au fil des semaines et des mois, et c'est cette suite que regarde votre médecin.</p></section>
<section id="ce-quil-ne-fait-pas"><h2>Ce que le calculateur ne fait pas</h2>
<ul><li>Il ne dit pas si une mesure est bonne ou mauvaise, et ne donne aucun poids à atteindre.</li><li>Il ne prédit pas la croissance de votre bébé.</li><li>Il ne garde rien. Fermez la page, et les chiffres disparaissent.</li></ul></section>
<section id="sources"><h2>Sources</h2>{_sources("fr")}</section>'''),
}

FAQS = {
    "en": [
        ("What does the 50th percentile mean?", "Of 100 babies of the same age and sex in the WHO's reference, about 50 measure less and about 50 measure more. It is a place in the line, not a target."),
        ("Does the calculator use corrected age for a baby born early?", "Yes, when the baby came more than 3 weeks before the due date (before 37 weeks of pregnancy), until 24 months from birth. More than 3 weeks before the due date it draws no percentile. This is the same rule Feed Flow uses."),
        ("Is anything I enter saved or sent?", "No. The calculation happens on your phone or computer. Nothing is sent, saved or put in the address bar."),
        ("Why does it stop at 24 months?", "At 2 years the WHO's length table changes from lying length to standing height, and Feed Flow's growth curves also cover birth to 24 months."),
    ],
    "es": [
        ("¿Qué significa el percentil 50?", "De 100 bebés de la misma edad y sexo en la referencia de la OMS, unos 50 miden menos y unos 50 miden más. Es un lugar en la fila, no un objetivo."),
        ("¿La calculadora usa la edad corregida si nació antes de tiempo?", "Sí, cuando el bebé nació más de 3 semanas antes de la fecha prevista (antes de las 37 semanas de embarazo), hasta los 24 meses desde el nacimiento. Si faltan más de 3 semanas para la fecha prevista no dibuja ningún percentil. Es la misma regla que usa Feed Flow."),
        ("¿Se guarda o se envía algo de lo que escribo?", "No. El cálculo se hace en tu teléfono o tu ordenador. No se envía nada, no se guarda nada y nada aparece en la dirección."),
        ("¿Por qué llega solo hasta los 24 meses?", "A los 2 años la tabla de longitud de la OMS pasa de la longitud acostado a la talla de pie, y las curvas de crecimiento de Feed Flow también cubren del nacimiento a los 24 meses."),
    ],
    "fr": _fr([
        ("Que veut dire le 50e percentile ?", "Sur 100 bébés du même âge et du même sexe dans la référence de l'OMS, environ 50 ont une mesure plus basse et environ 50 une mesure plus haute. C'est une place parmi les autres, pas un objectif."),
        ("Pourquoi le percentile n'est-il pas le même que dans le carnet de santé ?", "En France, le carnet de santé utilise depuis 2018 des courbes françaises, et ce calculateur utilise celles de l'OMS. Les deux références ne sont pas construites sur les mêmes enfants, donc un même poids peut tomber sur un percentile différent. Pour le suivi de votre bébé, fiez-vous à votre médecin et à la courbe qu'il utilise."),
        ("Le calculateur tient-il compte de l'âge corrigé pour un bébé né avant terme ?", "Oui, quand le bébé est né avant 37\u00a0SA, jusqu'à 24 mois après la naissance. Pour une mesure prise plus de 3 semaines avant 40\u00a0SA, il ne trace aucun percentile. C'est la même règle que dans Feed Flow. L'âge corrigé est compté ici à partir de 40\u00a0SA, comme dans les courbes de l'OMS. En France, la date prévue d'accouchement est fixée à 41\u00a0SA : votre équipe médicale peut donc compter une semaine de moins."),
        ("Ce que je saisis est-il enregistré ou envoyé ?", "Non. Le calcul se fait sur votre téléphone ou votre ordinateur. Rien n'est envoyé, rien n'est enregistré et rien n'apparaît dans l'adresse."),
        ("Pourquoi s'arrête-t-il à 24 mois ?", "À 2 ans, la table de l'OMS passe de la taille mesurée couché à la taille mesurée debout, et les courbes de croissance de Feed Flow couvrent elles aussi la naissance à 24 mois."),
    ]),
}

_PAIR = [("en", f"{SITE}/{EN_SLUG}"), ("es", f"{SITE}/{ES_SLUG}"), ("fr", f"{SITE}/{FR_SLUG}"), ("x-default", f"{SITE}/{EN_SLUG}")]
# The footer's language list: the three calculators point at each other; every other language keeps its home page.
_TWINS = {"en": "/" + EN_SLUG, "es": "/" + ES_SLUG, "fr": "/" + FR_SLUG}
_IMAGE = {"image": "/screens/how/growth-360.webp", "srcset": "/screens/how/growth-360.webp 1x, /screens/how/growth-720.webp 2x", "width": 360, "height": 783}
_CITES = [STANDARDS] + [WHO["tables"][k]["page"] for k in ("weight-girls", "length-girls", "head-girls")] + [INSTRUCTIONS, CDC_WHO_CHARTS, RCPCH_UK_WHO]

PERCENTILE_TOOLS = [
    {
        "slug": EN_SLUG, "file": EN_SLUG + ".html", "active": "growth", "guide": True, "tool": True, "no_tiers": True, "date": DATE,
        "title": "Baby Growth Percentile Calculator (WHO) | Feed Flow",
        "description": "Enter your baby's weight, length or head size and age to see the WHO percentile on the curve. Corrected age for early babies. Nothing leaves the page.",
        "eyebrow": "Growth percentile calculator", "h1": "Where does this measurement sit on the WHO curve?",
        "intro": "Weight, length and head size against the WHO Child Growth Standards, from birth to 24 months.",
        **_IMAGE, "alt": COPY["en"]["shotAlt"],
        "tool_html": _tool_html("en"), "body": BODY["en"](), "faqs": FAQS["en"],
        "related": [(GUIDE, "What a growth percentile means"), ("/growth-development", "Growth & development in Feed Flow"), ("/baby-report", "Baby Reports")],
        "hreflang": _PAIR, "es_twin": "/" + ES_SLUG, "twins": _TWINS, "citations": _CITES,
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
        "hreflang": _PAIR, "translation_of": EN_SLUG, "twins": _TWINS, "citations": _CITES,
    },
    {
        "slug": FR_SLUG, "file": FR_SLUG + ".html", "active": "growth", "lang": "fr", "ui": "fr", "guide": True, "tool": True, "no_tiers": True, "date": DATE,
        "title": "Calculateur de percentiles bébé (OMS, de 0 à 24 mois) | Feed Flow",
        "description": _fr("Indiquez le poids, la taille ou le périmètre crânien et l'âge de votre bébé : le percentile de l'OMS s'affiche sous forme de point sur la courbe. Âge corrigé pour les bébés prématurés. Rien ne quitte la page."),
        "eyebrow": "Calculateur de percentiles", "h1": _fr("Où se situe cette mesure sur la courbe de l'OMS ?"),
        "intro": "Le poids, la taille et le périmètre crânien de votre bébé comparés aux normes de croissance de l'OMS, de la naissance à 24 mois.",
        **_IMAGE, "alt": COPY["fr"]["shotAlt"],
        "tool_html": _tool_html("fr"), "body": BODY["fr"](), "faqs": FAQS["fr"],
        "related": [("/fr", "Feed Flow en français"), ("/growth-development", "Croissance et développement dans Feed Flow (en anglais)"), (GUIDE, "Les percentiles de l'OMS expliqués (en anglais)")],
        "hreflang": _PAIR, "translation_of": EN_SLUG, "twins": _TWINS, "citations": [STANDARDS] + [WHO["tables"][k]["page"] for k in ("weight-girls", "length-girls", "head-girls")] + [INSTRUCTIONS, INSERM_FR_2018, CPS_WHO_FR, WHO_ADOPTION],
        "home": "/fr", "browser_req": "Nécessite JavaScript", "og_alt": _fr("Feed Flow, l'appli de suivi de l'alimentation, de la croissance et de la santé de bébé, pour iPhone"),
    },
]

PERCENTILE_QUERIES = {
    EN_SLUG: ["baby growth percentile calculator", "baby weight percentile calculator", "WHO growth chart calculator", "baby head circumference percentile", "baby length percentile calculator", "corrected age percentile calculator"],
    ES_SLUG: ["calculadora de percentiles bebé", "percentil de peso del bebé", "curvas de crecimiento OMS calculadora", "percentil perímetro cefálico bebé"],
    FR_SLUG: ["calculateur percentile bébé", "courbe de poids bébé OMS", "percentile poids bébé", "périmètre crânien bébé percentile", "âge corrigé prématuré courbe"],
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
