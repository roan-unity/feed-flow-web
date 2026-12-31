"""Knowledge pages (2026-12-04): sleep, diapers, the roadmap, the page for professionals and the questions hub.

Facts come from feedflow-gtm APP_FACTS.md (the live App Store version). Nothing here names a date for something
that is not live. The questions hub is generated from content/questions.json (exported by feedflow-gtm bin/site_qa.py).
"""

HEALTH_IMG = {
    "image": "/screens/how/health-360.webp", "srcset": "/screens/how/health-360.webp 1x, /screens/how/health-720.webp 2x", "width": 360, "height": 783,
    "alt": "Feed Flow's Baby screen on the Health tab, with the 'How is Theo now?' card and the allergen journey.",
}
ARROW = '<svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg>'

KNOWLEDGE = [
    {
        "slug": "sleep-tracker", "file": "sleep-tracker.html", "active": "health", "date": "2026-12-12",
        "title": "Baby Sleep Tracker: Naps and Nights Beside Every Feed | Feed Flow",
        "description": "Track your baby's sleep in the same iPhone app as feeds and diapers. One tap to start, one when they wake, also from the Lock Screen.",
        "eyebrow": "Sleep tracker", "h1": "Is there a baby tracker that logs sleep next to the feeds?",
        "intro": "Yes. In Feed Flow you tap Start when your baby goes down, and End nap or End night when they are up, from the app or straight from the Lock Screen. Sleep sits in the same day as feeds and diapers, the app works out by itself what was a nap and what was night sleep, and a night with wakings stays one sleep.",
        **HEALTH_IMG,
        "body": f"""
<section id="how-it-works"><h2>How sleep logging works</h2><p>Open the log menu on the home screen and choose <strong>Sleep</strong>. It has a fixed place in the top row, next to Diaper and Health.</p><ul><li><strong>Start</strong> when your baby goes down. A calm night-sky view counts the time asleep.</li><li><strong>End nap</strong> or <strong>End night</strong> when they are up. The button is also on the Lock Screen and in the Dynamic Island, so you do not have to open the app with a baby on your arm.</li><li><strong>Forgot to start it?</strong> Add a past sleep with a start and an end time. Any sleep can be edited or deleted afterwards.</li><li><strong>A feed and a sleep can run at the same time.</strong> A baby who falls asleep at the breast does not force you to choose.</li></ul></section>
<section id="the-night"><h2>A night with wakings stays one sleep</h2><p>Since version 1.68.0 a night does not have to be cut into pieces. Tap <strong>Woke up</strong> when your baby wakes and <strong>Asleep again</strong> when they settle. The night stays one sleep until you end it, so a night with three wakings is one night with three wakings.</p><ul><li><strong>See the night as it happens.</strong> The night is drawn as an arc with its wakings and the feeds that came in between.</li><li><strong>Open any night afterwards</strong> to see how it went, wakings and feeds together.</li></ul><p>It is a record of what happened. Nothing in it calls a night good or bad.</p></section>
<section id="naps-and-nights"><h2>Naps and nights, without a form to fill in</h2><p>You are never asked whether a sleep was a nap. A sleep whose midpoint falls between 19:00 and 06:00 is night sleep, anything else is a nap. The day then reads the way you would tell it yourself: how long your baby has slept today, how many sleeps, and the longest one.</p><p>If you want more detail, switch on <strong>Track falling asleep</strong> in Settings. Start then begins when you put your baby down, and you tap <strong>Fell asleep</strong> when they drop off.</p></section>
<section id="where-you-see-it"><h2>Where sleep shows up in the app</h2><ul><li><strong>Home:</strong> a running sleep shows its time and an End nap or End night button, and the baby's avatar dozes.</li><li><strong>The night view:</strong> the night as an arc, with its wakings and feeds.</li><li><strong>Today:</strong> a Sleep card with the total for the day and a 24-hour strip. Sleeps are drawn as quiet bands behind the feeds, so you can see how eating and sleeping fit together.</li><li><strong>Baby, Health:</strong> slept today, the last sleep and the time since it ended.</li><li><strong>The report:</strong> a "Naps and nights" section for the person who follows up your baby.</li></ul><a class="text-link" href="/baby-report">See what the baby report contains {ARROW}</a></section>
<section id="what-it-is-not"><h2>A record of sleep, not a sleep program</h2><p>Feed Flow writes down when your baby slept. It does not predict naps, calculate wake windows, build schedules or coach sleep training. Many parents told us they wanted one app instead of two, and a plain, honest sleep log beside the feeds was the part they were missing.</p><div class="note"><strong>Why it matters next to feeding</strong><p>"Is she eating enough?" and "why is he so unsettled?" are rarely answered by one number. Feeds, diapers and sleep in the same day are easier to look back on, for you and for whoever helps you.</p></div></section>
""",
        "faqs": [
            ("Does Feed Flow track baby sleep?", "Yes, since version 1.67.3. Choose Sleep in the log menu, tap Start when your baby goes down, and End nap or End night when they are up. Ending a sleep also works from the Lock Screen."),
            ("What happens when my baby wakes in the night?", "Tap Woke up when your baby wakes and Asleep again when they settle. The night stays one sleep until you end it, and it is drawn as an arc with its wakings and feeds. Any night can be opened afterwards. This arrived in version 1.68.0."),
            ("Do I have to say whether it was a nap or night sleep?", "No. The app works it out: a sleep that falls mostly between 19:00 and 06:00 counts as night sleep, anything else as a nap."),
            ("Can I add a sleep I forgot to start?", "Yes. Add a past sleep with its start and end time, and edit or delete any sleep later."),
            ("Does Feed Flow predict naps or wake windows?", "No. It is a record of when your baby slept. It does not predict naps, build schedules or give sleep training advice."),
            ("Is sleep tracking free?", "Yes. Logging sleep and seeing today's sleep is free. The seven-day history and the sleep section of the report are part of Premium."),
            ("Can my partner see and end a running sleep?", "Yes. With family sharing a running sleep shows on every caregiver's iPhone and any of you can end it."),
        ],
        "related": [("/diaper-tracker", "Diaper tracker"), ("/share-feeding-log", "Share the log with your partner"), ("/roadmap", "What's new and what's coming")]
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


def _linkify(text):
    """Escape an answer and turn its tryfeedflow.app URLs into links (the URL stays in the text for people who copy it)."""
    import re
    from html import escape
    return re.sub(r'(https://tryfeedflow\.app[^\s<,]*[^\s<,.])', r'<a href="\1">\1</a>', escape(text))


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
    "intro": "These are questions parents and professionals have asked us. When a new question comes up, we answer the person first and then add it to this page. Last updated {date}.",
    "ask_h": "Is your question not here?",
    "ask_p": "Ask Nora in the chat on this page, or write to {mail}. Good questions end up on this page.",
}


def qa_rows():
    """(rows, meta) of the live questions in content/questions.json (exported by feedflow-gtm bin/site_qa.py)."""
    import json
    from pathlib import Path
    data = json.loads((Path(__file__).resolve().parents[1] / "content" / "questions.json").read_text(encoding="utf-8"))
    return [r for r in data["questions"] if r.get("status") == "live"], data["meta"]


def qa_sections(translation=None, ui=None, date=None):
    """The questions hub body and its FAQ schema pairs. translation: {"items": {id: {q, a}}, "groups": {group id: name}} in another language."""
    from html import escape
    rows, meta = qa_rows()
    ui = ui or QA_UI
    tr_items = (translation or {}).get("items", {})
    tr_groups = (translation or {}).get("groups", {})
    groups, pairs = {}, []
    for r in rows:
        groups.setdefault((r["group"], r["group_name"]), []).append(r)
        pairs.append(((tr_items.get(r["id"]) or r)["q"], (tr_items.get(r["id"]) or r)["a"]))
    toc = "".join(f'<li><a href="#{gid}">{escape(tr_groups.get(gid, name))}</a></li>' for gid, name in groups)
    mail = '<a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a>'
    body = f'<section id="topics"><h2>{ui["topics"]}</h2><ul>{toc}</ul><p>{ui["intro"].format(date=date or meta["updated"])}</p></section>'
    for (gid, name), items in groups.items():
        details = "".join(f'<details id="{r["id"]}"><summary>{escape((tr_items.get(r["id"]) or r)["q"])}</summary><div>{_linkify((tr_items.get(r["id"]) or r)["a"])}</div></details>' for r in items)
        body += f'<section id="{gid}"><h2>{escape(tr_groups.get(gid, name))}</h2><div class="faq-list">{details}</div></section>'
    body += f'<section id="ask"><h2>{ui["ask_h"]}</h2><p>{ui["ask_p"].format(mail=mail)}</p></section>'
    return body, pairs


_QA_BODY, _QA_PAIRS = qa_sections()

_ROADMAP_BODY = f"""
<section id="today"><h2>What the app does today</h2><p>Everything below is in the version you download now. Each area has its own page that shows how it is used and why it helps.</p><ul><li><strong>Feeding:</strong> <a href="/breastfeeding-pumping">nursing and pumping</a>, with a pause button for both, <a href="/formula-feeding">formula and bottles</a> with the <a href="/bottle-countdown">bottle countdown</a> and your own values for a formula, <a href="/combo-feeding">combo feeding</a>, and <a href="/flowcast">FlowCast</a> for the likely next feed.</li><li><strong>Sleep:</strong> <a href="/sleep-tracker">naps and nights</a>, started and ended in one tap, also from the Lock Screen, with a night kept as one sleep and its wakings.</li><li><strong>Diapers:</strong> <a href="/diaper-tracker">wet and dirty counts</a> in one tap, with details when you want them.</li><li><strong>Solids and allergens:</strong> <a href="/solids-allergens">foods, allergens recognised automatically, and reactions</a> linked to the food you suspect.</li><li><strong>Health:</strong> <a href="/baby-health">medicines, vaccines, sick spells</a> and <a href="/vitamin-d-tracker">vitamin D</a> from drops and formula.</li><li><strong>Growth:</strong> <a href="/growth-development">weight, length and head on the WHO curves</a>, and milestones.</li><li><strong>The report:</strong> <a href="/baby-report">one PDF</a> with all of it, for the visit with your midwife, health nurse, lactation consultant or pediatrician.</li><li><strong>Family:</strong> <a href="/share-feeding-log">everyone who cares for your baby</a> logs into the same record.</li></ul></section>
<section id="recent"><h2>What arrived recently</h2><h3>December 2026, version 1.68.0</h3><ul><li><strong>A new Home.</strong> Today's counts sit around your baby's picture, with the last and next meal in the corners.</li><li><strong>A night as one sleep.</strong> Tap Woke up when your baby wakes and Asleep again when they settle. The night stays one sleep until you end it, and it is drawn as an arc with its wakings and feeds. Any night can be opened afterwards. <a href="/sleep-tracker">More on sleep</a>.</li><li><strong>Pause nursing and pumping.</strong> Take a break and carry on. Each side keeps its own time.</li><li><strong>Tags in comments.</strong> Type #rash in a comment and pick your tags again later.</li><li><strong>Your own values for a formula.</strong> Change the figures of a listed formula and keep them as your own.</li><li><strong>Energy in kJ</strong> as well as kcal, more formulas and foods, and steadier sharing between phones.</li></ul><h3>December 2026, version 1.67.3</h3><ul><li><strong>Sleep tracking.</strong> Start, End nap and End night, a Lock Screen button, naps and night sleep told apart for you, and a sleep section in the report.</li><li><strong>Diaper tracking.</strong> Wet, Dirty, Both or Dry in one tap, optional color, consistency and photos, counts on Today and in the report.</li><li><strong>A one-handed log menu.</strong> Feeds, sleep, diapers and health from one place, with your most used types in front.</li><li><strong>Private notes.</strong> Mark a comment "Only I see this" on a shared baby.</li><li><strong>Vitamin D and health records sync</strong> between the family's phones.</li><li><strong>Edit a pumping session or a growth entry</strong> after the fact.</li></ul><h3>November 2026, versions 1.67.0 and 1.67.1</h3><ul><li><strong>A new home screen</strong> that shows the day's feeds at a glance.</li><li><strong>Timed solid meals</strong> and a simpler way to choose what to log.</li><li><strong>A new report</strong> with milk, feeds, growth and your own comments.</li><li><strong>More reliable sharing</strong>, with a Troubleshooting page in Settings.</li><li><strong>Tap any entry</strong> to edit it or add a comment.</li></ul><h3>October 2026, version 1.65</h3><ul><li><strong>Medicines and vaccines</strong> in the health record.</li><li><strong>"Milk today" by source:</strong> formula, pumped milk and nursing in one meter.</li><li><strong>Vitamin D from formula</strong> counted from the label of the product you use.</li><li><strong>Language switch inside the app</strong>, and ounces with a 12-hour clock for the US.</li></ul></section>
<section id="next"><h2>What we are building now</h2><p>These are being built or are next in line. They come from what parents and professionals have asked for.</p><ul>@@NEXT@@</ul></section>
<section id="later"><h2>What we are exploring</h2><p>These are plans and ideas, not promises. Tell us which ones matter to you; that is how the order gets decided.</p><ul>@@LATER@@</ul><div class="note"><strong>What you will not find here</strong><p>Feed Flow will stay a record. It will not diagnose, recommend doses, rank formula brands, sell your data or show ads. Those are not features we are saving for later.</p></div></section>
<section id="your-idea"><h2>Where the ideas come from</h2><p>Many of the things in the "recently" list began as a message from a parent, a lactation consultant or a pediatrician. Sleep and diapers were asked for again and again. If something is missing for you, write to <a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a> or ask in the chat. Every idea is written down and read.</p><a class="text-link" href="/questions">Questions parents and professionals ask us {ARROW}</a></section>
"""

KNOWLEDGE += [
    {
        "slug": "roadmap", "file": "roadmap.html", "active": "resources", "date": "2026-12-12",
        "title": "Feed Flow Roadmap: What's New and What's Coming",
        "description": "What the Feed Flow baby tracker does today, what arrived in the latest versions and what we are building next, including Android.",
        "eyebrow": "Roadmap", "h1": "What Feed Flow does today, and what is coming.",
        "intro": "Feed Flow started as a feeding tracker and has grown into a full baby record: feeding, sleep, diapers, solids and allergens, health, growth and one report. This page shows what is live now, what arrived recently and what we are working on. We give no dates for things that are not in the App Store yet, because a promise we miss is worse than a plan we share.",
        "image": "/screens/formula/04-home-360.webp", "srcset": "/screens/formula/04-home-360.webp 1x, /screens/formula/04-home-720.webp 2x", "width": 360, "height": 780,
        "alt": "The Feed Flow Today screen with nursing, bottles and the day's milk total in one view.",
        "body": _ROADMAP_BODY.replace("@@NEXT@@", _NEXT_LIST).replace("@@LATER@@", _LATER_LIST), "hash_body": _ROADMAP_BODY,
        "faqs": [
            ("What is new in Feed Flow?", "Version 1.68.0, December 2026, brought a new Home, a night logged as one sleep with its wakings and an arc of the night, pausing nursing and pumping, #tags in comments, your own values for a formula and energy in kJ. Version 1.67.3, earlier in December, added sleep and diaper tracking."),
            ("Is Feed Flow coming to Android?", "Android is planned, without a date. Feed Flow began on iPhone because of the privacy and security of a record that can be sensitive."),
            ("Will there be a professional edition?", "It is being defined together with the professionals who test the app. There is no date or price yet. Today families share their baby report with a professional as a PDF."),
            ("When will a planned feature be released?", "We do not give dates for features that are not in the App Store yet. This page is updated with every release."),
            ("How do I suggest a feature?", "Write to support@tryfeedflow.app or use the chat on the website. Every idea is written down, and what people ask for often shapes the order."),
        ],
        "related": [("/for-professionals", "For professionals"), ("/questions", "Questions and answers"), ("/sleep-tracker", "Sleep tracker")]
    },
    {
        "slug": "for-professionals", "file": "for-professionals.html", "active": "resources", "date": "2026-12-04",
        "title": "Feed Flow for Lactation Consultants and Pediatricians",
        "description": "How lactation consultants, pediatricians and dietitians use Feed Flow with families: one report with feeds, diapers, sleep, growth and allergens.",
        "eyebrow": "For professionals", "h1": "The days between visits, written down for you.",
        "intro": "Feed Flow is a complete baby health tracker that families actually keep using: feeding, diapers, sleep, growth, solids with allergens logged automatically, and reactions linked to the food the parent suspects. It ends in one report a family can hand you. A professional edition is planned, and we are shaping it with the people who would use it.",
        "image": "/screens/how/hero-report-360.webp", "srcset": "/screens/how/hero-report-360.webp 1x, /screens/how/hero-report-720.webp 2x", "width": 360, "height": 783,
        "alt": "A real Feed Flow baby report, Theo's last 3 weeks, with 431 oz from 67 bottles and weight and length at the 49th percentile.",
        "body": f"""
<section id="today"><h2>What you can do with it today</h2><ul><li><strong>Ask a family to log for a few days.</strong> A feed, a diaper or a sleep is one tap, so tired parents keep it up.</li><li><strong>Read one report instead of a story from memory.</strong> The <a href="/baby-report">baby report</a> (<a href="/examples/FeedFlow-Baby-Report-example-Theo.pdf">see an example</a>, made from an example baby) is a PDF with feeds, wet and dirty diapers, sleep, weight on the WHO curve, solids, allergens, reactions and the parent's own comments. For a baby under two weeks, the daily feed and diaper counts are on the first page.</li><li><strong>See it before you recommend it.</strong> In Settings, example babies come with weeks of history. Open one and create its report. Nothing has to be logged.</li><li><strong>Give it to your families.</strong> Professionals get free licenses to hand out. Write to <a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a> and tell us about your work.</li></ul><p>No iPhone yourself? That is fine. You are not the one logging: the family logs, and you read the report.</p></section>
<section id="what-it-records"><h2>What families can record</h2><ul><li><strong>Feeding:</strong> nursing with a timer per side, pumping, expressed milk, formula by product, water, and solids. <a href="/breastfeeding-pumping">Breastfeeding and pumping</a> · <a href="/formula-feeding">Formula</a></li><li><strong>Output and rest:</strong> <a href="/diaper-tracker">wet and dirty diapers</a> with optional color and consistency, and <a href="/sleep-tracker">sleep</a> as naps and nights.</li><li><strong>Solids and allergens:</strong> the nine major allergen groups are recognised from the food logged, and a later reaction is linked to the suspected food. <a href="/solids-allergens">Solids and allergens</a></li><li><strong>Health:</strong> symptoms and sick spells, medicines, vaccines and vitamin D. <a href="/baby-health">Baby health</a></li><li><strong>Growth:</strong> weight, length and head circumference against the WHO standards, with corrected age for babies born early. <a href="/growth-development">Growth</a></li></ul></section>
<section id="boundaries"><h2>Where the app stops, on purpose</h2><p>Feed Flow records. It does not diagnose, never tells a parent their baby has had "enough", gives no feeding advice and recommends no doses. Reference ranges are shown with their source, and the app tells parents to check health values with their own professional. Breastfeeding, pumped milk, formula and solids are treated equally, and there is no advertising or sponsorship from any maker of formula, bottles or teats.</p><p>A fair worry we hear from lactation consultants is that numbers can take over. We agree it can happen. Families choose what to track, nursing has no amount at all, and the app is easy to put down when things are going well.</p><a class="text-link" href="/guides/should-you-use-a-feeding-tracker">When a tracker helps, and when it adds pressure {ARROW}</a></section>
<section id="privacy"><h2>Privacy</h2><p>A family's record lives on their iPhone and in their own iCloud. We cannot see it, and you see only what a family chooses to show you. That is also why there is no clinic dashboard yet: we want to get consent and data protection right before a professional can follow several families.</p></section>
<section id="recommend"><h2>Recommending it to your families</h2><p>The most important thing is that you find it useful. If you do and want to recommend it, you can get your own link and a share of every sale made through it. The numbers come from Apple, so there is nothing to count or report. The link fits in a Linktree, your Instagram bio or your website.</p><p>Selected partners also get a code that gives their families a discount on Premium, and a place on our site in their language, so families can find them. Most of the app is free; Premium adds a few extras. Write to <a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a> to get started.</p></section>
<section id="professional-edition"><h2>The professional edition: the plan</h2><p>We are working toward a professional edition and are close to defining it. It does not exist yet, and there is no date or price. What we are aiming for:</p><ul><li><strong>A deeper report</strong> made for your follow-up, not only for the parent.</li><li><strong>An overview of the families who choose to share with you</strong>, with their consent, so you do not have to ask for a PDF each time.</li><li><strong>Views by specialty:</strong> what a lactation consultant needs in week one is not what a dietitian needs at eight months.</li></ul><p>The order and the details come from the professionals who test the app. Three things they have already changed: diapers came after lactation consultants told us feeds without output is half the picture; the first page of the report now shows daily counts for a baby under two weeks; and food texture is on the list because feeding therapists asked for it.</p><div class="note"><strong>Help shape it</strong><p>If you work with feeding, lactation, infant nutrition, allergy or development, tell us what you would want to see between visits. Write to <a href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a>. Your answer goes to the founder.</p></div></section>
""",
        "faqs": [
            ("Can a family share their Feed Flow record with me?", "Yes. The baby report is a PDF with feeds, diapers, sleep, growth, solids, allergens, reactions and comments. The family sends it or shows it in the visit."),
            ("Is there a professional edition of Feed Flow?", "Not yet. It is planned and being defined with the professionals who test the app. There is no date or price."),
            ("Can I try the app without logging a real baby?", "Yes. Settings has example babies with weeks of history, including a newborn. Open one and create its report."),
            ("I do not have an iPhone. Can I still use Feed Flow with families?", "Yes. The family logs on their iPhone and you read the report. Android is planned, without a date."),
            ("Does Feed Flow give parents medical or feeding advice?", "No. It is a record. It shows reference ranges with their source and tells parents to check health values with their own professional."),
            ("Does Feed Flow comply with the WHO Code on marketing of breast-milk substitutes?", "Feed Flow has no ads, sponsored placements or agreements with makers of formula, bottles or teats, and treats all ways of feeding equally. It has no certification from the WHO or any breastfeeding organization and claims none."),
            ("Can I get licenses for the families I work with?", "Yes. Write to support@tryfeedflow.app and tell us about your work, and we send free licenses to hand out."),
        ],
        "related": [("/baby-report", "The baby report"), ("/roadmap", "What's new and what's coming"), ("/questions", "Questions and answers")]
    },
    {
        "slug": "questions", "file": "questions.html", "active": "resources", "date": "2026-12-12",
        "title": "Feed Flow Questions and Answers for Parents and Pros",
        "description": "Questions parents and professionals ask about Feed Flow, answered plainly: logging, price, privacy, tracking anxiety, feeding, sleep, diapers and the report.",
        "eyebrow": "Questions and answers", "h1": "The questions people really ask us, answered plainly.",
        "intro": "How do I log a feed? Does counting make feeding stressful? Where is my baby's data? What does the report look like? These are the questions parents, lactation consultants and pediatricians have asked us, with the same answers we give them in person. We add to this page every time a new one comes up.",
        "image": "/screens/formula/07-family-360.webp", "srcset": "/screens/formula/07-family-360.webp 1x, /screens/formula/07-family-720.webp 2x", "width": 360, "height": 780,
        "alt": "The Feed Flow activity feed showing bottles logged by different caregivers, with amounts and times.",
        "body": _QA_BODY, "hash_body": "",
        "faqs": [],
        "schema_faqs": _QA_PAIRS,
        "related": [("/questions", "Questions and answers"), ("/roadmap", "What's new and what's coming"), ("/for-professionals", "For professionals")]
    },
]

KNOWLEDGE_QUERIES = {
    "roadmap": ["Feed Flow roadmap", "Feed Flow what's new", "Feed Flow Android", "baby tracker app updates"],
    "for-professionals": ["baby tracker app for lactation consultants", "feeding log app for IBCLC clients", "app to share baby feeding report with pediatrician", "infant feeding tracker for dietitians"],
    "questions": ["Feed Flow app questions", "is Feed Flow free", "is baby tracking app stressful", "is Feed Flow on Android"],
    "sleep-tracker": ["baby sleep tracker app", "baby feeding and sleep tracker", "nap tracker app iPhone", "track baby sleep and feeds together"],
    "diaper-tracker": ["diaper tracker app", "wet diaper count newborn app", "baby diaper log", "track wet and dirty diapers breastfeeding"],
}
