"""Comparison pages, kept to core differences we are sure of (Robin 2026-11-15: "a comparison FAQ about core
differences seems more safe"). Refreshed 2026-12-12 for sleep, diapers and 1.68.

Rules for this file:
- About another app we only state stable, high-confidence facts from its own App Store listing or website: what it is
  built around, whether it has an Android app, whether it also tracks sleep and diapers. No prices, no rating counts,
  no "they don't have X", no ads claims: those change or read as claims about a competitor.
- Feed Flow's own features are stated about Feed Flow only, never as something the others lack.
- Say plainly when the other app is the better choice. Never disparage.
- Feed Flow facts must match the live App Store description (id6782075454), releases.json and the app.
- No Free/Premium tier lists in feature copy; no user counts; no em dash.
"""

DATE = "2026-12-12"
SRC = {
    "Huckleberry": "https://apps.apple.com/us/app/huckleberry-baby-child/id1169136078",
    "Nara Baby": "https://apps.apple.com/us/app/id1444639029",
    "Baby Tracker (Nighp)": "https://apps.apple.com/us/app/id779656557",
    "Baby Daybook": "https://apps.apple.com/us/app/id1446283219",
    "Glow Baby": "https://apps.apple.com/us/app/glow-baby-tracker-growth-app/id1077177456",
    "Sprout Baby": "https://apps.apple.com/us/app/baby-tracker-newborn-log/id551448817",
}
IMG = {"image": "/screens/formula/02-lock-screen-360.webp",
       "srcset": "/screens/formula/02-lock-screen-360.webp 1x, /screens/formula/02-lock-screen-720.webp 2x",
       "width": 360, "height": 780,
       "alt": "An iPhone Lock Screen showing Feed Flow's bottle countdown with 49:48 left, a 6.5 oz bottle, 4.5 oz taken and 2 oz left."}

FEED_FLOW = """<section id="feed-flow"><h2>What Feed Flow is, and what it is not</h2><p>Feed Flow is a baby tracker for iPhone, made in Norway by a dad who combo fed and kept losing track of bottles. Log bottles, nursing, pumping, water and <a href="/solids-allergens">solids with allergens</a>. <a href="/sleep-tracker">Sleep</a>, <a href="/diaper-tracker">diapers</a>, <a href="/growth-development">growth</a> and <a href="/baby-health">health</a> sit in the same app, and you can share it with everyone who looks after your baby.</p><p>The time of the next feed is free on the Today screen when you log bottles. Showing it beside your baby's picture on Home, and the rest of the day ahead, are part of Premium. If you only nurse, the FlowCast card is part of Premium too. <a href="/flowcast">More about FlowCast</a>.</p><p>The <a href="/baby-report">PDF report</a> and vitamin D tracking are part of Premium.</p><ul><li><strong>Logging feeds, sleep and diapers is free, with no ads.</strong> Sharing with the other caregivers is free too.</li><li><strong>Private:</strong> the log lives on your phones and in the iCloud of the person who added the baby. We never see it.</li><li><strong>In 12 languages</strong>, and it follows your iPhone's language.</li><li><strong>Not in the app:</strong> sleep plans, nap predictions or wake windows (sleep is a record, not a program), a body temperature log, Home Screen widgets, and apps for Android or Apple Watch. Details in the <a href="/questions">questions and answers</a>.</li></ul></section>"""


# The six app pages: two lines and a link, the full block stays on /compare.
FEED_FLOW_SHORT = """<section id="feed-flow"><h2>What Feed Flow is</h2><p>A baby tracker for iPhone, made in Norway by a dad who combo fed. Logging feeds, sleep and diapers is free, with no ads, and you can share the log with everyone who looks after your baby.</p><p>Premium adds the day ahead in <a href="/flowcast">FlowCast</a>, the <a href="/baby-report">PDF report</a> and vitamin D tracking. <a href="/compare#feed-flow">What Feed Flow has, and what it does not</a>.</p></section>"""


def source_line(name):
    play = "" if name == "Sprout Baby" else " and Google Play"
    return (f'<p class="meta">About {name}: taken from its own App Store{play} listing. Apps change, so '
            f'check <a href="{SRC[name]}" rel="nofollow noopener">the current listing</a> before you decide.</p>')


def page(slug, title, description, eyebrow, h1, intro, body, faqs, related):
    return {"slug": slug, "file": slug + ".html", "active": "resources", "compare": True, "date": DATE, "title": title,
            "description": description, "eyebrow": eyebrow, "h1": h1, "intro": intro, "body": body, "faqs": faqs,
            "related": related, **IMG}


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


HUB = page(
    "compare", "Best Baby Tracker Apps for iPhone, Compared | Feed Flow",
    "Feed Flow baby tracker compared with Huckleberry, Baby Tracker, Nara, Baby Daybook, Glow and Sprout: what each does, and when another app fits better.",
    "Choosing a baby tracker", "Which baby tracker fits your family?",
    "Most baby trackers log feeds, sleep and diapers. The real difference is what each app is built around. Here is an honest guide, including when another app is the better choice.",
    """<section id="core"><h2>The core differences</h2>""" + ul([
        "<strong>Huckleberry</strong> is built around sleep, with nap and bedtime timing, and also tracks feeds, diapers, solids and growth. It has an Android app, and its App Store page shows an Apple Watch app and widgets.",
        "<strong>Baby Tracker by Nighp</strong>, <strong>Nara Baby</strong> and <strong>Baby Daybook</strong> are all-in-one trackers for feeds, sleep, diapers, growth and health, and have Android apps. Their listings also mention an Apple Watch app and Siri. Baby Tracker and Baby Daybook also suggest nap times.",
        "<strong>Glow Baby</strong> and <strong>Sprout Baby</strong> are all-in-one trackers too. Glow adds parenting articles and AI insights, and Sprout adds a sleep forecast and an Apple Watch app.",
        "<strong>Feed Flow</strong> keeps feeding, sleep, diapers and health on one timeline, with growth on its own tab, on iPhone. Start a bottle in the app and it counts down on your Lock Screen. A night stays one sleep with its wakings, and there is a PDF report for your pediatrician. The report is part of Premium.",
    ]) + """</section><section id="who-should-pick"><h2>Who should pick which</h2>""" + ul([
        "<strong>Sleep plans and nap timing are your main worry:</strong> Huckleberry, or an all-in-one tracker with a sleep forecast.",
        "<strong>You want one app for everything, plus Android, Apple Watch or widgets:</strong> one of the all-in-one trackers above.",
        "<strong>Someone in the family uses Android:</strong> Huckleberry, Baby Tracker by Nighp, Nara Baby, Baby Daybook or Glow Baby.",
        "<strong>Feeding is the hard part, especially formula, bottles, pumping or combo feeding:</strong> Feed Flow. The app learns the amounts you usually pour, and with Premium it adds up vitamin D from drops and formula. Sleep and diapers sit in the same day, free to log, with no ads.",
    ]) + "</section>" + FEED_FLOW +
    """<section id="detailed"><h2>App by app</h2><ul><li><a href="/compare/huckleberry">Feed Flow and Huckleberry</a></li><li><a href="/compare/baby-tracker-nighp">Feed Flow and Baby Tracker (Nighp)</a></li><li><a href="/compare/nara-baby">Feed Flow and Nara Baby</a></li><li><a href="/compare/baby-daybook">Feed Flow and Baby Daybook</a></li><li><a href="/compare/glow-baby">Feed Flow and Glow Baby</a></li><li><a href="/compare/sprout-baby">Feed Flow and Sprout Baby</a></li></ul></section>"""
    + '<p class="meta">Details about other apps come from their own App Store and Google Play listings. Apps change, so check the current listing before you decide.</p>',
    [("What is the best baby tracker app for iPhone?", "It depends on what you need most. For sleep plans and nap timing, Huckleberry. For a broad all-in-one tracker with Android, Apple Watch or widgets, one such as Baby Tracker, Nara, Baby Daybook or Sprout. If bottles, pumping or combo feeding are the hard part, Feed Flow keeps them on one timeline with sleep, diapers and health, with growth curves in the same app. Logging feeds, sleep and diapers is free, and so is sharing. There are no ads."),
     ("Which app is good for combo feeding (breast and formula)?", "Feed Flow adds breastfeeding, pumped milk and formula up to one milk total, with pumping sessions in the same timeline."),
     ("Is there a free baby tracker without ads?", "Logging feeds, sleep and diapers in Feed Flow is free, with no ads and no sponsored formula brands. Premium adds deeper views of the same record, and the App Store shows current prices for your country."),
     ("Does Feed Flow track sleep and diapers?", "Yes. For sleep you tap Start sleep when your baby falls asleep and slide to end it when they are up. If your baby wakes in the night, slide the other way, and the night stays one sleep with its wakings. For diapers you tap Wet, Dirty, Both or Dry, and can add stool color, consistency, amount, flags, a photo and a note. Sleep is a record: the app does not predict naps or build sleep schedules. If you want those, Huckleberry fits better."),
     ("Is there a baby tracker with an Apple Watch app or Android app?", "Several of the apps in this guide list an Apple Watch app or an Android app on their own pages. Feed Flow is made for iPhone. It runs on iPad but is not designed for the larger screen."),
     ("Can I move my history from another baby app to Feed Flow?", "No. Feed Flow does not import data from other apps, so you start fresh and keep the old app for the past.")],
    [("/compare/huckleberry", "Feed Flow and Huckleberry"), ("/sleep-tracker", "Sleep tracker"), ("/diaper-tracker", "Diaper tracker"), ("/formula-feeding", "Formula & bottle tracking"), ("/questions", "Questions and answers")])


RELATED = [("/compare", "Choosing a baby tracker"), ("/sleep-tracker", "Sleep tracker"), ("/diaper-tracker", "Diaper tracker"), ("/formula-feeding", "Formula & bottle tracking"), ("/questions", "Questions and answers")]


def vs(slug, name, h1, intro, core, both, them, us, faqs, desc, title=None):
    return page(
        f"compare/{slug}", title or f"{name} Alternative? Feed Flow vs {name}", desc, f"Feed Flow and {name}", h1, intro,
        f'<section id="core"><h2>The core difference</h2>{ul(core)}</section>'
        f'<section id="both"><h2>What both apps do</h2>{ul(both)}</section>'
        f'<section id="pick-them"><h2>{name} fits better if</h2>{ul(them)}</section>'
        f'<section id="pick-us"><h2>Feed Flow fits better if</h2>{ul(us)}</section>' + FEED_FLOW_SHORT +
        '<p><a class="text-link" href="/compare">How to choose a baby tracker</a></p>' + source_line(name),
        faqs, RELATED)


def alt_faqs(name, extra):
    return [(f"Is Feed Flow an alternative to {name}?", extra[0]),
            (f"Does Feed Flow have an Android or Apple Watch app?", "No. Feed Flow is an iPhone app. If someone in your family needs Android or a watch, look for an app that lists the one you need."),
            ] + [tuple(x) for x in extra[1:]]


BOTH_STD = ["log feeds, sleep and diapers, and track growth and health", "let you share the log with other caregivers", "run on iPhone"]

HUCK = vs("huckleberry", "Huckleberry", "Feed Flow or Huckleberry: which one fits you?",
    "Huckleberry is a baby tracker known for sleep. Feed Flow records feeding, sleep, diapers and health on one timeline, and growth on its own tab.",
    ["Huckleberry is built around sleep: its listing describes SweetSpot, which suggests nap and bedtime timing, along with a schedule creator and parenting guidance. It also tracks feeds, diapers, solids and growth, has a contraction timer for late pregnancy, and runs on iPhone and Android. Its App Store page also shows an Apple Watch app and widgets.",
     "Feed Flow records feeding, sleep, diapers and health on one timeline and growth on its own tab, on iPhone. Start a bottle in the app and it counts down on your Lock Screen. Sleep is a record: a night with wakings stays one sleep, and the app does not predict naps or build schedules."],
    BOTH_STD + ["have a solids and allergen log and a breastfeeding timer for both sides"],
    ["sleep is the main challenge and you want nap and bedtime timing, or a sleep schedule", "you want a contraction timer or guided parenting answers in the same app", "you want an Apple Watch app or widgets", "someone in the family uses Android"],
    ["feeding is the hard part, especially formula, bottles, pumping or combo feeding", "you want the bottle you start to count down on your Lock Screen", "you want the night kept as one sleep with its wakings, drawn as an arc", "you want a PDF report for your pediatrician, which is part of Premium, and your data in your own iCloud, with no ads"],
    alt_faqs("Huckleberry", ["For logging feeding, sleep, diapers, growth and health, it can be. Feed Flow does not predict naps or build sleep plans, so if that is why you use Huckleberry, keep Huckleberry.",
     ("Can I use Feed Flow and Huckleberry together?", "Yes. You could use Huckleberry for sleep timing and Feed Flow for the rest. You would then have two records to keep up."),
     ("Feed Flow vs Huckleberry: which tracks sleep better?", "Huckleberry is built around sleep and suggests timing. Feed Flow records what happened: when your baby fell asleep, woke and got up, with a night kept as one sleep. Choose by whether you want guidance or a record.")]),
    "Huckleberry is built around sleep, with nap and bedtime timing. Feed Flow records feeding, sleep, diapers, growth and health. See which one fits you.")

NIGHP = vs("baby-tracker-nighp", "Baby Tracker (Nighp)", "Feed Flow or Baby Tracker by Nighp: which one fits you?",
    "Baby Tracker - Newborn Log by Nighp Software is an all-in-one logger for iPhone and Android. Feed Flow is for iPhone. Start a bottle in the app and it counts down on your Lock Screen.",
    ["Baby Tracker is an all-in-one logger for feeds, sleep, diapers, pumping, growth and health, on iPhone and Android. Its listing also describes What's Next timing cues, Home Screen and Lock Screen widgets, Live Activities for active sessions, an Apple Watch app and Siri.",
     "Feed Flow records feeding, sleep, diapers, growth and health on iPhone and, with Premium, makes a PDF report. There is no Apple Watch app and no widgets."],
    BOTH_STD + ["export a PDF report for a doctor (part of Premium in Feed Flow)"],
    ["you want the broadest all-in-one logger, including a body temperature log", "you want widgets, an Apple Watch app or Siri logging", "you want on-device timing cues for the next nap or feed", "you need Android"],
    ["you formula feed, pump or combo feed and want an app built around feeding", "you want vitamin D from drops and formula added up for you, with Premium", "you want a night kept as one sleep, with allergens and reactions next to feeds", "you want logging free of ads, with your data in your own iCloud"],
    alt_faqs("Baby Tracker by Nighp", ["Both log feeds, sleep and diapers. Baby Tracker covers more kinds of entries. Feed Flow is built around feeding. It counts the allergens your baby has tried. Premium shows which ones, and adds vitamin D.",
     ("How is Feed Flow different from Baby Tracker?", "Feed Flow counts a bottle down from the time you set, and keeps allergens and reactions next to feeds. Baby Tracker's App Store listing says it tracks active sessions with Live Activities, and it logs more kinds of entries, such as body temperature.")]),
    "Baby Tracker by Nighp also runs on Android and logs body temperature. Feed Flow is an iPhone app built around feeding. See which one fits you.",
    title="Baby Tracker Alternative? Feed Flow vs Baby Tracker (Nighp)")

NARA = vs("nara-baby", "Nara Baby", "Feed Flow or Nara Baby: which one fits you?",
    "Nara Baby is an all-in-one tracker that also follows pregnancy and the parent's recovery. Feed Flow follows the baby only: feeding, sleep, diapers, growth and health.",
    ["Nara Baby tracks feeds, sleep, diapers, growth and health, and also covers pregnancy and postpartum for the parent. Its listing describes routines, wake windows, an Apple Watch app and Live Activities, on iPhone and Android.",
     "Feed Flow records feeding, sleep, diapers, growth and health on iPhone and, with Premium, makes a PDF report. The app has no Apple Watch app and no pregnancy tracking."],
    BOTH_STD + ["have a breastfeeding and pumping timer, a solids log and a vaccine and medicine record"],
    ["you want pregnancy and postpartum tracking for yourself too", "you want an Apple Watch app, or routines such as tummy time and baths", "you want wake windows and nap routines", "you need Android"],
    ["bottles are the stress point and you want the bottle you start to count down on your Lock Screen", "you want allergens, reactions and, with Premium, vitamin D next to feeds", "you want the night as one sleep with its wakings, and a PDF report for your pediatrician, which is part of Premium", "you want your data in your own iCloud, with no ads"],
    alt_faqs("Nara Baby", ["Both log feeds, sleep and diapers. Nara also covers pregnancy and postpartum. Feed Flow has a free bottle countdown and counts the allergens your baby has tried. Premium shows which ones, and adds vitamin D. If you want the pregnancy tracking, keep Nara.",
     ("How is Feed Flow different from Nara Baby?", "Nara is for you as well as your baby. Feed Flow is only about the baby.")]),
    "Nara Baby also covers pregnancy and postpartum. Feed Flow is for the baby: feeding, sleep, diapers, growth and health on iPhone. See which one fits you.")

DAYBOOK = vs("baby-daybook", "Baby Daybook", "Feed Flow or Baby Daybook: which one fits you?",
    "Baby Daybook is a very configurable all-in-one tracker. Feed Flow keeps the whole day on one timeline, with fewer settings on purpose.",
    ["Baby Daybook tracks feeds, sleep, diapers, growth and health, plus custom activities, potty training and teething. Its listing describes sleep predictions, widgets, an Apple Watch app and Siri, on iPhone and Android.",
     "Feed Flow records feeding, sleep, diapers, growth and health on iPhone. There are no custom activities, no widgets and no Apple Watch app."],
    BOTH_STD + ["show growth against WHO standards", "export a report for a doctor (part of Premium in Feed Flow)"],
    ["you want to customize every activity you log, including potty training and teething", "you want sleep predictions, widgets or an Apple Watch app", "you need Android"],
    ["you want the whole day on one timeline", "you want a free bottle countdown and, with Premium, vitamin D from formula counted for you", "you want the night kept as one sleep with its wakings", "you want your data in your own iCloud, with no ads"],
    alt_faqs("Baby Daybook", ["Both log feeds, sleep and diapers. Feed Flow does not predict naps, and you cannot add your own kinds of entries. If you use those in Baby Daybook, keep it."]),
    "Baby Daybook has custom activities, widgets and Android. Feed Flow keeps feeding, sleep, diapers and health on one timeline. See which one fits you.")

GLOW = vs("glow-baby", "Glow Baby", "Feed Flow or Glow Baby: which one fits you?",
    "Glow Baby is an all-in-one tracker with parenting articles and AI insights. Feed Flow shows your own records of feeding, sleep, diapers, growth and health, without AI advice.",
    ["Glow Baby tracks feedings, diapers, sleep and growth, with a pump log, a breastfeeding tracker, parenting articles and AI-powered insights, according to its own listing. It has an Android app, and its App Store page shows an Apple Watch app.",
     "Feed Flow records feeding, sleep, diapers, growth and health on iPhone and, with Premium, makes a PDF report. The app gives you your own record, not articles or AI advice."],
    ["log feedings, diapers and sleep", "have a pumping log and a breastfeeding timer", "track your baby's growth"],
    ["you want parenting articles and expert tips in the same app", "you want AI-written insights about your baby", "you want sleep schedules suggested to you", "you want an Android app or an Apple Watch app"],
    ["feeding is the hard part: formula, bottles, pumping or combo feeding", "you want the bottle you start to count down on your Lock Screen", "you want a record without scores or grades: the app cannot tell whether your baby has had enough", "you want your data in your own iCloud, with no ads"],
    alt_faqs("Glow Baby", ["For logging feeds, sleep and diapers, yes. Feed Flow is a record, not an advice app: it has no AI insights and no article library, and it does not build sleep schedules. If those are why you use Glow, keep Glow.",
     ("Feed Flow vs Glow Baby: which is better for formula and bottles?", "Both log feedings. Feed Flow learns the amounts you usually pour, and with Premium it adds up vitamin D from drops and formula.")]),
    "Glow Baby has parenting articles and AI insights. Feed Flow shows your own records without AI advice. See which one fits you.")

SPROUT = vs("sprout-baby", "Sprout Baby", "Feed Flow or Sprout Baby: which one fits you?",
    "Sprout Baby is an all-in-one tracker with a sleep forecast and an Apple Watch app. Feed Flow records sleep without a forecast. Start a bottle in the app and it counts down on your Lock Screen.",
    ["Sprout Baby tracks feeding, sleep, diapers, pumping, growth, health and milestones, according to its own listing, with a sleep forecast, a mood tracker and a keepsake book. It also lists an Apple Watch app, Siri Shortcuts, widgets and Live Activities.",
     "Feed Flow records feeding, sleep, diapers, growth and health on iPhone and, with Premium, makes a PDF report. Sleep is a record, with no forecast, and there is no Apple Watch app."],
    ["log feeds, sleep, diapers, pumping and solids", "track growth against WHO standards", "let you share the log with other caregivers"],
    ["you want a sleep forecast for the next nap", "you want an Apple Watch app, Siri logging or widgets", "you want a mood tracker and a keepsake book of memories"],
    ["you formula feed, pump or combo feed and want the bottle you start to count down on your Lock Screen", "you want vitamin D from drops and formula added up for you, with Premium, and allergens next to feeds", "you want a night kept as one sleep with its wakings", "you want your data in your own iCloud, with no ads"],
    alt_faqs("Sprout Baby", ["For logging feeding, sleep, diapers, growth and health, yes. Feed Flow does not forecast naps, so if that matters most, keep Sprout.",
     ("Feed Flow vs Sprout Baby: which tracks feeding better?", "Both log breastfeeding, bottles, pumping and solids, so it depends on what you need. Feed Flow also counts the allergens your baby has tried. Premium shows which ones, and adds vitamin D from drops and formula."),
     ("Can I use Feed Flow and Sprout together?", "You can, but one record is easier to share with a partner and a doctor.")]),
    "Sprout Baby has a sleep forecast and an Apple Watch app. In Feed Flow, the bottle you start counts down on your Lock Screen. See which one fits you.")

COMPARE = [HUB, HUCK, NIGHP, NARA, DAYBOOK, GLOW, SPROUT]
COMPARE_QUERIES = {
    "compare": ["best baby tracker app", "best baby feeding tracker app", "best baby tracker app iPhone 2026", "baby tracker app comparison", "combo feeding app"],
    "compare/huckleberry": ["Huckleberry alternative", "Feed Flow vs Huckleberry", "Huckleberry vs baby tracker", "apps like Huckleberry"],
    "compare/baby-tracker-nighp": ["Baby Tracker Nighp alternative", "Baby Tracker newborn log alternative", "baby tracker app without ads"],
    "compare/nara-baby": ["Nara Baby alternative", "Nara vs Feed Flow", "apps like Nara Baby"],
    "compare/baby-daybook": ["Baby Daybook alternative", "Baby Daybook vs Feed Flow", "apps like Baby Daybook"],
    "compare/glow-baby": ["Glow Baby alternative", "Glow Baby vs Feed Flow", "apps like Glow Baby"],
    "compare/sprout-baby": ["Sprout Baby alternative", "Sprout Baby vs Feed Flow", "apps like Sprout Baby"],
}
