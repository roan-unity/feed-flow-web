"""Knowledge pages (2026-12-04): sleep, diapers, the roadmap, the page for professionals and the questions hub.

Facts come from feedflow-gtm APP_FACTS.md (the live App Store version). Nothing here names a date for something
that is not live. The questions hub is generated from content/questions.json (exported by feedflow-gtm bin/site_qa.py).
"""

HEALTH_IMG = {
    "image": "/screens/how/health-360.webp", "srcset": "/screens/how/health-360.webp 1x, /screens/how/health-720.webp 2x", "width": 360, "height": 783,
    "alt": "Feed Flow's Baby screen on the Health tab for Maya, with sick spells, medicine and vaccines, and diaper counts.",
}
ARROW = '<svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg>'

KNOWLEDGE = [
    {
        "slug": "sleep-tracker", "file": "sleep-tracker.html", "active": "health", "date": "2026-12-12",
        "title": "Baby Sleep Tracker: Naps and Nights Beside Every Feed | Feed Flow",
        "description": "Track your baby's sleep in the same iPhone app as feeds and diapers. One tap to start, one when they wake, also from the Lock Screen.",
        "eyebrow": "Sleep tracker", "h1": "Is there a baby tracker that logs sleep next to the feeds?",
        "intro": "Yes. In Feed Flow you tap Start sleep when your baby falls asleep, and End nap or End night when they are up, from the app or straight from the Lock Screen. Sleep sits in the same day as feeds and diapers, the app works out by itself what was a nap and what was night sleep, and a night with wakings stays one sleep.",
        **HEALTH_IMG,
        "body": f"""
<section id="how-it-works"><h2>How sleep logging works</h2><p>Open the log menu on the home screen and choose <strong>Sleep</strong>. It has a fixed place in the top row, next to Diaper and Health.</p><ul><li><strong>Start</strong> when your baby falls asleep. A calm night-sky view counts the time asleep.</li><li><strong>End nap</strong> or <strong>End night</strong> when they are up. The button is also on the Lock Screen and in the Dynamic Island, so you do not have to open the app with a baby on your arm.</li><li><strong>Forgot to start it?</strong> Add a past sleep with a start and an end time. Any sleep can be edited or deleted afterwards.</li><li><strong>A feed and a sleep can run at the same time.</strong> A baby who falls asleep at the breast does not force you to choose.</li></ul></section>
<section id="the-night"><h2>A night with wakings stays one sleep</h2><p>Since version 1.68.0 a night does not have to be cut into pieces. Tap <strong>Woke up</strong> when your baby wakes and <strong>Asleep again</strong> when they settle. The night stays one sleep until you end it, so a night with three wakings is one night with three wakings.</p><ul><li><strong>See the night as it happens.</strong> The night is drawn as an arc with its wakings and the feeds that came in between.</li><li><strong>Open any night afterwards</strong> to see how it went, wakings and feeds together.</li></ul><p>It is a record of what happened. Nothing in it calls a night good or bad.</p></section>
<section id="naps-and-nights"><h2>Naps and nights, without a form to fill in</h2><p>You are never asked whether a sleep was a nap. A sleep whose midpoint falls between 19:00 and 06:00 is night sleep, anything else is a nap. The day then reads the way you would tell it yourself: how long your baby has slept today, how many sleeps, and the longest one.</p><p>If you want more detail, switch on <strong>Track falling asleep</strong> in Settings. Start then begins when you put your baby down, and you tap <strong>Fell asleep</strong> when they drop off.</p></section>
<section id="where-you-see-it"><h2>Where sleep shows up in the app</h2><ul><li><strong>Home:</strong> a running sleep shows its time and an End nap or End night button, and the baby's avatar dozes.</li><li><strong>The night view:</strong> the night as an arc, with its wakings and feeds.</li><li><strong>Today:</strong> a Sleep card with the total for the day and a 24-hour strip. Sleeps are drawn as quiet bands behind the feeds, so you can see how eating and sleeping fit together.</li><li><strong>Baby, Health:</strong> slept today, the last sleep and the time since it ended.</li><li><strong>The report:</strong> a "Naps and nights" section for the person who follows up your baby.</li></ul><a class="text-link" href="/baby-report">See what the baby report contains {ARROW}</a></section>
<section id="what-it-is-not"><h2>A record of sleep, not a sleep program</h2><p>Feed Flow writes down when your baby slept. It does not predict naps, calculate wake windows, build schedules or coach sleep training. Many parents told us they wanted one app instead of two, and a plain, honest sleep log beside the feeds was the part they were missing.</p><div class="note"><strong>Why it matters next to feeding</strong><p>"Is she eating enough?" and "why is he so unsettled?" are rarely answered by one number. Feeds, diapers and sleep in the same day are easier to look back on, for you and for whoever helps you.</p></div></section>
""",
        "faqs": [
            ("Does Feed Flow track baby sleep?", "Yes, since version 1.67.3. Choose Sleep in the log menu, tap Start sleep when your baby falls asleep, and End nap or End night when they are up. Ending a sleep also works from the Lock Screen."),
            ("What happens when my baby wakes in the night?", "Slide to Woke up when your baby wakes and to Asleep again when they settle. The night stays one sleep until you end it, and it is drawn as an arc with its wakings and feeds. You can open it again later. This arrived in version 1.68.0."),
            ("Do I have to say whether it was a nap or night sleep?", "No. The app works it out: a sleep that falls mostly between 19:00 and 06:00 counts as night sleep, anything else as a nap."),
            ("Can I add a sleep I forgot to start?", "Yes. Add a past sleep with its start and end time, and edit or delete any sleep later."),
            ("Does Feed Flow predict naps or wake windows?", "No. It is a record of when your baby slept. It does not predict naps, build schedules or give sleep training advice."),
            ("Is sleep tracking free?", "Yes. Logging sleep and seeing today's sleep is free. The seven-day history and the sleep section of the report are part of Premium."),
            ("Can my partner see and end a running sleep?", "Yes. With family sharing a running sleep shows on every caregiver's iPhone and any of you can end it."),
        ],
        "related": [("/diaper-tracker", "Diaper tracker"), ("/share-feeding-log", "Share the log with your partner"), ("/roadmap", "What the app does")]
    },
    {
        "slug": "diaper-tracker", "file": "diaper-tracker.html", "active": "health", "date": "2026-12-04",
        "title": "Diaper Tracker: Wet and Dirty Diapers in One Tap | Feed Flow",
        "description": "Count your baby's wet and dirty diapers in the same iPhone app as the feeds. One tap, with daily counts ready for your midwife or pediatrician.",
        "eyebrow": "Diaper tracker", "h1": "How do I keep count of wet and dirty diapers?",
        "intro": "In Feed Flow a diaper is one tap: Wet, Dirty, Both or Dry. Today shows how many wet and how many dirty diapers your baby has had, right beside the feeds, and the baby report gives the daily counts to the person who follows up your baby.",
        **HEALTH_IMG,
        "body": f"""
<section id="how-it-works"><h2>One tap, details only when you want them</h2><p>Open the log menu and choose <strong>Diaper</strong>, then tap <strong>Wet</strong>, <strong>Dirty</strong>, <strong>Both</strong> or <strong>Dry</strong>. That is the whole log, and an undo appears in case your thumb slipped.</p><p>When something looks different, tap <strong>Add details</strong>: color, consistency, amount, a note, a photo, or a flag for mucus, blood, a leak or a rash. Everything is optional. Blank simply means not recorded.</p></section>
<section id="why-count"><h2>Why midwives and lactation consultants ask about diapers</h2><p>In the first weeks, midwives and lactation consultants often follow "how is feeding going?" with "how many wet diapers a day?". Professionals we talk with told us the same thing: feeds without diapers is half the picture.</p><p>Feed Flow keeps the two together. The Today card shows wet and dirty counts for the day, and after some days also your own baby's usual range.</p><div class="note"><strong>A count, not a verdict</strong><p>Feed Flow never tells you that your baby has had "enough" diapers. Reference figures sit behind an info button with their source, and your midwife, health nurse or pediatrician is the one to judge. If you log a pale, white or red stool, or blood, the app shows one calm line that it is worth showing to your doctor or midwife.</p></div></section>
<section id="where-you-see-it"><h2>Where diapers show up in the app</h2><ul><li><strong>Today:</strong> wet and dirty counts, each on its own, and the time of the last change.</li><li><strong>Timeline and journal:</strong> every change in the day, next to feeds and sleeps.</li><li><strong>Baby, Health:</strong> today and the last seven days. The history shows the days as charts, with a stool color strip and the longest stretch without a wet diaper.</li><li><strong>The report:</strong> a Diapers section, and for a baby under two weeks the daily counts on the first page, where a professional looks first.</li></ul><a class="text-link" href="/baby-report">See what the baby report contains {ARROW}</a></section>
<section id="privacy"><h2>Photos stay on your phone</h2><p>A diaper photo is kept on the phone that took it. It is not sent to the other caregiver's phone and is not part of the data export. The log itself syncs to everyone you share the baby with, through your own iCloud.</p></section>
""",
        "faqs": [
            ("Does Feed Flow track diapers?", "Yes, since version 1.67.3. Tap Wet, Dirty, Both or Dry to log a diaper in one tap, and add color, consistency, amount, a note or a photo when you want to."),
            ("Can I see how many wet diapers my baby had today?", "Yes. The Today card shows wet and dirty counts separately, with the time of the last change."),
            ("Does the app say when a diaper is worth showing to a doctor?", "In a few cases only. If you log a pale or white stool, a red stool, a flag for blood, or a black stool after the fourth day of life, the diaper sheet shows one calm line that it is worth showing to your doctor or midwife, with an info button that names the source. It is not an alarm and not a diagnosis."),
            ("Is diaper tracking free?", "Yes. Logging diapers and seeing today and the last seven days as counts is free. Charts over 7 or 30 days and the diaper section of the report are part of Premium."),
            ("Does the app tell me if my baby has enough wet diapers?", "No. It shows your counts and, behind an info button, reference figures with their source. Whether it is enough is a question for your midwife, health nurse or pediatrician."),
            ("Can I show the diaper counts to my midwife or lactation consultant?", "Yes. The baby report has a Diapers section, and for a baby under two weeks the daily counts are on the first page."),
            ("Are diaper photos shared with my partner?", "No. Photos stay on the phone that added them. The diaper log itself is shared."),
        ],
        "related": [("/sleep-tracker", "Sleep tracker"), ("/baby-health", "Baby health records"), ("/breastfeeding-pumping", "Breastfeeding & pumping")]
    },
]


def _linkify(text, english=False):
    """Escape an answer and turn its tryfeedflow.app URLs into links (the URL stays in the text for people who copy it)."""
    import re
    from html import escape
    # An address in our own answers reads as its page's name; any other language keeps the address until its own names exist.
    names = {"/compare": "Compare baby trackers", "/help/sharing-sync": "Sharing and sync help", "/guides/formula-safety": "Formula preparation and storage guide"} if english else {}
    def link(m):
        name = names.get(m.group(1).removeprefix("https://tryfeedflow.app"), m.group(1))
        return f'<a href="{m.group(1)}">{name}</a>'
    return re.sub(r'(https://tryfeedflow\.app[^\s<,]*[^\s<,.])', link, escape(text))


def roadmap_items():
    """The coming list of roadmap.json (the one source for what is coming), for the page and for the translation check."""
    import json
    from pathlib import Path
    return json.loads((Path(__file__).resolve().parents[1] / "roadmap.json").read_text(encoding="utf-8"))["coming"]


def roadmap_lists(translation=None, link_map=None):
    """The 'building now' and 'exploring' lists of the roadmap page. translation: {id: {title, detail, link_label}} in another language."""
    from html import escape
    def item(c):
        tr = (translation or {}).get(c["id"], c)
        link = c.get("link")
        link = (link_map or {}).get(link, link)
        link_html = f' <a href="{link}">{escape(tr.get("link_label", ""))}</a>.' if link else ""
        detail = f' {escape(tr["detail"])}' if tr.get("detail") else ""
        return f'<li><strong>{escape(tr["title"])}.</strong>{detail}{link_html}</li>'
    road = roadmap_items()
    return ("".join(item(c) for c in road if c["status"] == "building"),
            "".join(item(c) for c in road if c["status"] != "building"))


_NEXT_LIST, _LATER_LIST = roadmap_lists()


# The words around the question list. A language file carries the same keys (content/i18n/<lang>.json, "qa_ui").
QA_UI = {
    "topics": "Topics",
    "intro": "These are questions parents and professionals have asked us.",
    "ask_h": "Is your question not here?",
    "ask_p": "Write to {mail}. Good questions end up on this page.",
}


def qa_rows(english=False):
    """(rows, meta) of the live questions in content/questions.json (exported by feedflow-gtm bin/site_qa.py)."""
    import json
    from pathlib import Path
    data = json.loads((Path(__file__).resolve().parents[1] / "content" / "questions.json").read_text(encoding="utf-8"))
    # A row marked en_only has no translations yet: it is on the English page only.
    return [r for r in data["questions"] if r.get("status") == "live" and (english or not r.get("en_only"))], data["meta"]


# English: every topic ends with the page or pages that go deeper.
QA_TOPIC_LINKS = {
    "using": [("/roadmap", "What the app does, area by area")],
    "feeding": [("/formula-feeding", "Formula and bottles"), ("/nursing-tracker", "Nursing"), ("/pumping-tracker", "Pumping"), ("/flowcast", "FlowCast")],
    "solids": [("/solids-allergens", "Solids and allergens")],
    "sleep-diapers": [("/sleep-tracker", "Sleep"), ("/diaper-tracker", "Diapers")],
    "growth-health": [("/growth-development", "Growth and development"), ("/baby-health", "Baby health"), ("/vitamin-d-tracker", "Vitamin D")],
    "newborn-family": [("/newborn-tracker", "Newborn tracker"), ("/share-feeding-log", "Shared baby log")],
    "report": [("/baby-report", "The Baby Report")],
    "professionals": [("/for-professionals", "For professionals")],
    "compare": [("/compare", "Compare baby trackers")],
}


def qa_sections(translation=None, ui=None, date=None):
    """The questions hub body and its FAQ schema pairs. translation: {"items": {id: {q, a}}, "groups": {group id: name}} in another language."""
    from html import escape
    rows, meta = qa_rows(translation is None)
    ui = ui or QA_UI
    tr_items = (translation or {}).get("items", {})
    tr_groups = (translation or {}).get("groups", {})
    groups, pairs = {}, []
    for r in rows:
        groups.setdefault((r["group"], r["group_name"]), []).append(r)
        pairs.append(((tr_items.get(r["id"]) or r)["q"], (tr_items.get(r["id"]) or r)["a"]))
    toc = "".join(f'<li><a href="#{gid}">{escape(tr_groups.get(gid, name))}</a></li>' for gid, name in groups)
    mail = '<a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a>'
    body = f'<section id="topics"><h2>{ui["topics"]}</h2><ul>{toc}</ul>{"" if translation is None else "<p>" + ui["intro"].format(date=date or meta["updated"]) + "</p>"}</section>'
    for (gid, name), items in groups.items():
        details = "".join(f'<details id="{r["id"]}"><summary>{escape((tr_items.get(r["id"]) or r)["q"])}</summary><div>{_linkify((tr_items.get(r["id"]) or r)["a"], translation is None)}</div></details>' for r in items)
        more = ""
        if translation is None and gid in QA_TOPIC_LINKS:
            more = "<p>Read more: " + ", ".join(f'<a href="{u}">{escape(l)}</a>' for u, l in QA_TOPIC_LINKS[gid]) + ".</p>"
        body += f'<section id="{gid}"><h2>{escape(tr_groups.get(gid, name))}</h2><div class="faq-list">{details}</div>{more}</section>'
    body += f'<section id="ask"><h2>{ui["ask_h"]}</h2><p>{ui["ask_p"].format(mail=mail)}</p></section>'
    return body, pairs


_QA_BODY, _QA_PAIRS = qa_sections()

_ROADMAP_BODY = f"""
<section id="today"><h2>Each area, one by one</h2><p>Each area has its own page that shows how it is used and why it helps.</p><ul><li><strong>Feeding:</strong> <a href="/nursing-tracker">nursing</a> and <a href="/pumping-tracker">pumping</a>, with a pause button for both, <a href="/formula-feeding">formula and bottles</a> with the <a href="/bottle-countdown">bottle countdown</a> and your own values for a formula, <a href="/combo-feeding">combo feeding</a>, and <a href="/flowcast">FlowCast</a> for the likely next feed.</li><li><strong>Sleep:</strong> <a href="/sleep-tracker">naps and nights</a>, started with a tap and ended with a slide, with a night kept as one sleep and its wakings.</li><li><strong>Diapers:</strong> <a href="/diaper-tracker">wet and dirty counts</a> in one tap, with details when you want them.</li><li><strong>Solids and allergens:</strong> <a href="/solids-allergens">foods, allergens recognized automatically, and reactions</a> you can link to the food you suspect.</li><li><strong>Health:</strong> <a href="/baby-health">medicines, vaccines, sick spells</a> and <a href="/vitamin-d-tracker">vitamin D</a> from drops and formula, with Premium.</li><li><strong>Growth:</strong> <a href="/growth-development">weight, length and head on the growth curves</a>, and milestones.</li><li><strong>The report:</strong> <a href="/baby-report">one PDF</a> with all of it, for the visit with your pediatrician, lactation consultant or midwife.</li><li><strong>Family:</strong> <a href="/share-feeding-log">everyone who cares for your baby</a> logs into the same record.</li></ul><p>The time of the next feed is free on the Today screen when you log bottles. Showing it beside your baby's picture on Home, and the rest of the day ahead, are part of Premium. If you only nurse, the FlowCast card is part of Premium too. The report is part of Premium. Length and head on the growth curve are part of Premium. Vitamin D tracking comes with Premium.</p></section>
<section id="recent"><h2>Small things that help every day</h2><ul><li><strong>The day around your baby's picture.</strong> Home shows today's counts, with the last meal in the corner and, with Premium, the next one too.</li><li><strong>A night as one sleep.</strong> Slide to Woke up when your baby wakes and to Asleep again when they settle. The night stays one sleep until you end it, and it is drawn as an arc with its wakings and feeds. You can open it again later. <a href="/sleep-tracker">More on sleep</a>.</li><li><strong>Pause nursing and pumping.</strong> Take a break and carry on. Each side keeps its own time.</li><li><strong>Tags in comments.</strong> Type #rash in a comment and pick your tags again later.</li><li><strong>Private comments.</strong> Mark a comment "Only I see this" on a shared baby.</li><li><strong>Your own values for a formula.</strong> Change the figures of a listed formula and keep them as your own.</li><li><strong>Edit after the fact.</strong> Tap an entry on a baby you added to change it or add a comment. People you invite can change the feeds, sleeps and diapers they logged for 48 hours.</li><li><strong>Your units.</strong> Ounces or milliliters, a 12-hour or 24-hour clock, kcal or kJ, and a language switch inside the app.</li></ul><div class="note"><strong>What you will not find here</strong><p>Feed Flow is a record. It does not diagnose, recommend medicine doses, rank formula brands, sell your data or show ads.</p></div></section>
<section id="your-idea"><h2>Where the ideas come from</h2><p>Many of the things on this page began as a message from a parent, a lactation consultant or a pediatrician. Sleep and diapers were asked for again and again. If something is missing for you, write to <a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a>. Every idea is written down and read.</p><a class="text-link" href="/questions">Questions parents and professionals ask us {ARROW}</a></section>
"""

KNOWLEDGE += [
    {
        "slug": "roadmap", "file": "roadmap.html", "active": "resources", "date": "2026-12-12",
        "title": "What the Feed Flow Baby Tracker Does",
        "description": "What the Feed Flow baby tracker for iPhone does: feeding, sleep, diapers, solids and allergens, health, growth and one report, with a link to each area.",
        "eyebrow": "The whole app", "h1": "What Feed Flow does, area by area.",
        "intro": "Feed Flow started as a feeding tracker and has grown into a full baby record: feeding, sleep, diapers, solids and allergens, health, growth and one report. This page shows what is in the app, with a link to each area.",
        "image": "/screens/formula/04-home-360.webp", "srcset": "/screens/formula/04-home-360.webp 1x, /screens/formula/04-home-720.webp 2x", "width": 360, "height": 780,
        "alt": "Feed Flow's Home screen: last and next meal, the milk total so far, and formula bottles, a diaper and a nap in one timeline, with the log button at the bottom.",
        "body": _ROADMAP_BODY.replace("@@NEXT@@", _NEXT_LIST).replace("@@LATER@@", _LATER_LIST), "hash_body": _ROADMAP_BODY,
        "faqs": [
            ("What can I track in Feed Flow?", "Nursing, pumping, bottles, water, solids and allergens, sleep, diapers, medicines, vaccines, sick spells, growth and milestones. The day's entries share one timeline, and growth, health and milestones have their own places in the app. The report, the day ahead in FlowCast and vitamin D tracking are part of Premium."),
            ("How do I suggest a feature?", "Write to support@tryfeedflow.app. Every idea is written down."),
        ],
        "related": [("/for-professionals", "For professionals"), ("/questions", "Questions and answers"), ("/sleep-tracker", "Sleep tracker")]
    },
    {
        "slug": "for-professionals", "file": "for-professionals.html", "active": "resources", "date": "2026-12-04",
        "title": "Feed Flow for Lactation Consultants and Pediatricians",
        "description": "How lactation consultants, pediatricians and dietitians can use Feed Flow with families: one Premium report with feeds, diapers, sleep, growth and allergens.",
        "eyebrow": "For professionals", "h1": "The days between visits, written down for you.",
        "intro": "Parents log feeds, diapers, sleep, growth, solids and reactions on their iPhone. With Premium, the family can hand you all of it as one report.",
        "image": "/screens/how/hero-report-360.webp", "srcset": "/screens/how/hero-report-360.webp 1x, /screens/how/hero-report-720.webp 2x", "width": 360, "height": 783,
        "alt": "A Feed Flow Baby Report for Maya, 6 months, with a typical day of feeding and the totals from birth to now.",
        "body": f"""
<section id="today"><h2>What you can do with it</h2><ul><li><strong>Ask a family to log for a few days.</strong> A feed, a diaper or a sleep takes seconds to log, even for a tired parent.</li><li><strong>Read one report instead of a story from memory.</strong> The <a href="/baby-report">baby report</a>, part of Premium, is a PDF with feeds, wet and dirty diapers, sleep, weight on the growth curve, solids, allergens, reactions and the parent's own comments. For a baby under two weeks, the first page shows wet and dirty diapers day by day, and feeds on a typical day.</li><li><strong>See it before you recommend it.</strong> In Settings, example babies come with weeks of history. Open one and create its report. Nothing has to be logged.</li><li><strong>Give it to your families.</strong> Professionals get free licenses to hand out. Write to <a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a> and tell us about your work.</li></ul><p>No iPhone yourself? That is fine. You are not the one logging: the family logs, and you read the report.</p></section>
<section id="what-it-records"><h2>What families can record</h2><ul><li><strong>Feeding:</strong> nursing with a timer per side, pumped milk, formula by product and solids. Pumping sessions and water too. <a href="/nursing-tracker">Nursing</a> · <a href="/pumping-tracker">Pumping</a> · <a href="/formula-feeding">Formula</a></li><li><strong>Output and rest:</strong> <a href="/diaper-tracker">wet and dirty diapers</a> with optional color and consistency, and <a href="/sleep-tracker">sleep</a> as naps and nights.</li><li><strong>Solids and allergens:</strong> the nine major allergen groups are recognized from the food logged, and a parent can link a later reaction to the food they suspect. <a href="/solids-allergens">Solids and allergens</a></li><li><strong>Health:</strong> symptoms and sick spells, medicines, vaccines and, with Premium, vitamin D. <a href="/baby-health">Baby health</a></li><li><strong>Growth:</strong> weight and, with Premium, length and head circumference against the WHO standards, with corrected age for babies born early. <a href="/growth-development">Growth</a></li></ul></section>
<section id="boundaries"><h2>Where the app stops, on purpose</h2><p>Feed Flow records. It does not diagnose, never tells a parent their baby has had "enough", gives no feeding advice and recommends no medicine doses. Reference ranges are shown with their source, and the app tells parents to check health values with their own professional. Breastfeeding, pumped milk, formula and solids are treated equally, and there is no advertising or sponsorship from any maker of formula, bottles or nipples.</p><p>A fair worry we hear from lactation consultants is that numbers can take over. We agree it can happen. Families choose what to track, nursing is logged as time, with any amount shown as an estimate, and the app is easy to put down when things are going well.</p><a class="text-link" href="/guides/should-you-use-a-feeding-tracker">When a tracker helps, and when it adds pressure {ARROW}</a></section>
<section id="privacy"><h2>Privacy</h2><p>A family's record lives on their iPhone and in their own iCloud. We cannot see it, and you see only what a family chooses to show you. There is no clinic dashboard: each family keeps its own record and decides what to share.</p></section>
<section id="recommend"><h2>Recommending it to your families</h2><p>The most important thing is that you find it useful. If you do and want to recommend it, you can get your own link and a share of every sale made through it. The numbers come from Apple, so there is nothing to count or report. The link fits in a Linktree, your Instagram bio or your website.</p><p>Selected partners also get a code that gives their families a discount on Premium, and a place on our site in their language, so families can find them. Logging feeds, sleep and diapers is free. Premium adds the baby report, the rest of the day ahead in FlowCast, vitamin D tracking and older totals. <a href="/professional-collaborations#apply">Fill in the short form</a> to get started.</p></section>
""",
        "faqs": [
            ("Can a family share their Feed Flow record with me?", "Yes. The baby report, part of Premium, is a PDF with feeds, diapers, sleep, growth, solids, allergens, reactions and comments. The family sends it ahead or shows it at the visit."),
            ("Does Feed Flow comply with the WHO Code on marketing of breast-milk substitutes?", "Feed Flow has no ads, sponsored placements or agreements with makers of formula, bottles or nipples, and treats all ways of feeding equally. It has no certification from the WHO or any breastfeeding organization and claims none."),
            ("Can I get licenses for the families I work with?", "Yes. Write to support@tryfeedflow.app and tell us about your work, and we send free licenses to hand out."),
        ],
        "related": [("/baby-report", "The baby report"), ("/roadmap", "What Feed Flow does"), ("/questions", "Questions and answers")]
    },
    {
        "slug": "questions", "file": "questions.html", "active": "resources", "date": "2026-12-12",
        "title": "Feed Flow Questions and Answers for Parents and Pros",
        "description": "Questions parents and professionals ask about Feed Flow, answered plainly: logging, price, privacy, tracking anxiety, feeding, sleep, diapers and the report.",
        "eyebrow": "Questions and answers", "h1": "The questions people really ask us, answered plainly.",
        "intro": "How do I log a feed? Does counting make feeding stressful? Where is my baby's data? What does the report look like? These are the questions parents, lactation consultants and pediatricians have asked us, with the same answers we give them in person.",
        "image": "/screens/formula/07-family-360.webp", "srcset": "/screens/formula/07-family-360.webp 1x, /screens/formula/07-family-720.webp 2x", "width": 360, "height": 780,
        "alt": "The Feed Flow activity feed showing bottles logged by different caregivers, with amounts and times.",
        "body": _QA_BODY, "hash_body": "",
        "faqs": [],
        "schema_faqs": _QA_PAIRS,
        "related": [("/questions", "Questions and answers"), ("/roadmap", "What Feed Flow does"), ("/for-professionals", "For professionals")]
    },
]

KNOWLEDGE_QUERIES = {
    "roadmap": ["Feed Flow roadmap", "Feed Flow what's new", "Feed Flow Android", "baby tracker app updates"],
    "for-professionals": ["baby tracker app for lactation consultants", "feeding log app for IBCLC clients", "app to share baby feeding report with pediatrician", "infant feeding tracker for dietitians"],
    "questions": ["Feed Flow app questions", "is Feed Flow free", "is baby tracking app stressful", "is Feed Flow on Android"],
    "sleep-tracker": ["baby sleep tracker app", "baby feeding and sleep tracker", "nap tracker app iPhone", "track baby sleep and feeds together"],
    "diaper-tracker": ["diaper tracker app", "wet diaper count newborn app", "baby diaper log", "track wet and dirty diapers breastfeeding"],
}
