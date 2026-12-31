"""Build Feed Flow's static, intent-focused content pages. No runtime backend required."""
from pathlib import Path
from html import escape
import json
import re
import sys as _sys0
from pathlib import Path as _P

_sys0.path.insert(0, str(_P(__file__).resolve().parent))
from lang_config import CONFIG  # per-language settings of the translation engine
ENGINE_HAS_GUIDES = {}  # lang -> True once that language has a translated guides index (fills the footer link)

ROOT = Path(__file__).resolve().parents[1]
APP_STORE = "https://apps.apple.com/app/apple-store/id6782075454?pt=126898045&ct=website_content&mt=8"

PAGES = [
    {
        "slug": "formula-feeding", "file": "formula-feeding.html", "active": "feeding",
        "title": "Formula Feeding Tracker, Bottle Timer & Formula Brands",
        "description": "Track formula bottles, brands, preparation times, amounts and vitamin D. Compare formula labels and use Feed Flow's bottle countdown and meal-planning tools.",
        "eyebrow": "Formula & bottle feeding", "h1": "Formula feeding, without the mental arithmetic.",
        "intro": "Keep every bottle, formula brand, amount and preparation time in one calm record. Feed Flow helps with countdowns, daily totals and planning while your label and health professional remain the source of feeding advice.",
        "image": "/screens/formula/01-safe-bottle-360.webp", "srcset": "/screens/formula/01-safe-bottle-360.webp 1x, /screens/formula/01-safe-bottle-720.webp 2x", "width": 360, "height": 780,
        "alt": "Feed Flow's real formula bottle screen with a countdown ring and amounts taken and left.",
        "body": """
<section id="bottle-tracking"><h2>A formula feeding tracker built around real bottles</h2><p>A bottle is more than a number in a daily total. You may want to remember which formula you used, when it was prepared, when feeding started, how much your baby took and how much was left. Feed Flow keeps those details together so the next caregiver does not have to reconstruct the story.</p><ul><li>Record prepared and consumed amounts in <strong>ml or oz</strong>.</li><li>See formula and expressed-milk bottles alongside nursing and pumping.</li><li>Keep a history of the formula or brand used and your baby's response.</li><li>After a few bottles, Feed Flow offers the amounts you usually pour as one-tap buttons. You can turn this off in Settings.</li></ul><p>A little milk left in a bottle is normal. Feed Flow is designed to reduce avoidable waste, not to pressure a baby to finish or make a parent feel guilty.</p></section>
<section id="countdown"><h2>A bottle countdown that stays on your lock screen</h2><p>The countdown runs from when you make the bottle. The default is one hour for formula and two hours for pumped milk, and you can change it in Settings. The remaining time stays visible on your iPhone lock screen, so you do not need to unlock the phone and search through an app at night.</p><p>The countdown is a memory aid, not a sensor. Feed Flow cannot know where a bottle was stored, whether it was touched or heated, or whether local safety guidance differs. Set and interpret timers using the formula label and guidance from your local health authority.</p><a class="text-link" href="/guides/formula-safety">Read the formula preparation and storage guide <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="brands"><h2>Compare formula brands using their actual labels</h2><p>Searching for a formula brand often leads to conflicting marketing claims. Feed Flow's formula finder gives you a record-keeping alternative: compare the products you use side by side using the values on their labels.</p><ul><li>Keep formula brand and product details with feeding history.</li><li>Compare formulas by milk base, protein, the tummy worry they address, stage and vitamin D, using the values on the label. You can enter your own product.</li><li>Record vitamin D from formula alongside separate supplement drops, and see the vitamin D meter add them up.</li><li><strong>Keep your own values.</strong> Change the figures of a listed formula and keep them as your own, or add your own product with the numbers from the label. Energy can be shown in kcal or kJ.</li><li>Bring a clear history to a pediatrician, dietitian or feeding consultation.</li></ul><p>Feed Flow does not rank brands, recommend a switch or decide which formula is suitable for your baby. Those decisions belong with you and a qualified professional who knows your child.</p></section>
<section id="planning"><h2>Smart meal planning and less leftover formula</h2><p>FlowCast learns from your baby's own logged feeding rhythm. After about four days of logged feeds FlowCast shows a likely window for the next feed and the day ahead. The bottle sizes you usually pour help you prepare closer to what your baby typically takes.</p><p>This is not a schedule to enforce and it is not a medical prediction. It is a calm answer to a practical question: <strong>roughly how much should we get ready, and when might the next feed happen?</strong></p><div class="data-example"><span class="example-label">What stays connected</span><h3>Bottle + brand + amount + response + growth</h3><p>When feeding, health and growth records live together, you have more useful context for your next check-up without turning everyday feeding into a test.</p></div></section>
""",
        "faqs": [
            ("Can I track different formula brands in Feed Flow?", "Yes. You can keep formula product details with feeding records and compare label-listed nutrition. Feed Flow does not recommend or rank brands."),
            ("Does the bottle timer guarantee that formula is safe?", "No. It is a countdown based on time, not a safety sensor. Follow the product label and local health guidance for preparation, storage and disposal."),
            ("Can Feed Flow include vitamin D from formula?", "Yes. Record the vitamin D information from the formula label and log separate vitamin D drops. The app keeps records; it does not recommend supplement doses."),
            ("Can I change the nutrition values of a formula?", "Yes. Change the figures of a listed formula and keep them as your own, or add your own product with the values from the label. Every bottle of that product then uses them. Feed Flow shows what the label says and does not judge which formula is right for your baby."),
            ("Can I see energy in kJ?", "Yes, since version 1.68.0. Choose kcal or kJ under Energy in Settings."),
            ("Is mixed formula and breastfeeding supported?", "Yes. Nursing, pumping, expressed milk and formula appear in the same feeding picture without judgment.")
        ],
        "related": [("/guides/formula-safety", "Formula preparation & storage"), ("/guides/vitamin-d-for-babies", "Vitamin D tracking"), ("/breastfeeding-pumping", "Nursing tracker")]
    },
    {
        "slug": "breastfeeding-pumping", "file": "breastfeeding-pumping.html", "active": "feeding",
        "title": "Breastfeeding, Pumping & Mixed Feeding Tracker",
        "description": "Log breastfeeding, pumping, expressed milk and formula together. Feed Flow gives parents and lactation professionals a clear feeding history without judgment.",
        "eyebrow": "Breastfeeding, pumping & mixed feeding", "h1": "Your feeding routine does not need separate apps.",
        "intro": "Nurse, pump, give expressed milk, use formula, or combine them all. Feed Flow keeps the whole feeding picture together and turns it into useful history for you and the professionals supporting you.",
        "image": "/screens/formula/04-home-360.webp", "srcset": "/screens/formula/04-home-360.webp 1x, /screens/formula/04-home-720.webp 2x", "width": 360, "height": 780,
        "alt": "Feed Flow's Home screen: last and next meal, the milk total so far, and formula bottles, a diaper and a nap in one timeline, with the log button at the bottom.",
        "body": """
<section id="nursing"><h2>A breastfeeding log that stays out of the way</h2><p>Record nursing sessions in a few taps and see minutes at the breast beside bottle totals. The purpose is not to grade a feed or tell you how feeding should look. It is to give you a reliable memory of what happened when the days and nights start to blur.</p><ul><li>Nursing, bottles, pumping, water and solids all appear in the day's timeline. The milk total counts formula, pumped milk and nursing (nursing as an estimate). Solids and water are shown separately.</li><li>See daily amounts and patterns without separating breast and bottle into different worlds.</li><li>Share the same baby log with a partner or another caregiver.</li><li>Add a comment to any feed and mark it <strong>Only I see this</strong> when a note is just for you. Type a tag such as #latch in a comment and pick it again later.</li><li><strong>Pause nursing or pumping</strong> when you burp, switch or need a break, then carry on. It stays one session and each side keeps its own time.</li></ul></section>
<section id="pumping"><h2>Pumping and expressed milk stay connected</h2><p>Pumping is both its own task and part of a later feed. Feed Flow keeps pumping records and expressed-milk bottles in the same picture, making it easier to understand what was expressed, what was offered and what your baby actually took. With Premium, Feed Flow compares what you pump with what your baby takes.</p><p>You do not need to choose a single feeding identity in the app. A day can include nursing, pumping and formula, and each remains a valid part of the record.</p><div class="note"><strong>No judgment, no supply promises</strong><p>Feed Flow does not assess milk supply, diagnose feeding difficulty or replace hands-on lactation support. It gives you and your chosen professional clearer records to work from.</p></div></section>
<section id="mixed-feeding"><h2>Mixed feeding without a sense of failure</h2><p>Combination feeding can be planned, temporary, occasional or simply what works today. The app treats breast milk and formula as records in the same feeding history, not as opposing teams.</p><p>FlowCast learns from the logged rhythm and, after about four days, suggests when the next feed is likely. The time of the next feed is free on the Today screen when you log bottles. Showing it beside your baby's picture on Home, and the rest of the day ahead, are part of Premium. If you only nurse, the FlowCast card is part of Premium too. The estimate is based on your baby's history and remains a guide, not a schedule you need to follow.</p></section>
<section id="lactation"><h2>Useful history for IBCLCs and lactation experts</h2><p>A consultation is more productive when nobody has to reconstruct a week from memory. Parents can bring feeding times, bottle amounts, pumping history, health notes and growth records into the conversation. With Premium, a Baby Report gives you a shareable summary.</p><ul><li>Review the sequence of feeds rather than isolated snapshots.</li><li>See bottle and formula details alongside nursing history.</li><li>Keep medicines, reactions and health notes available when relevant.</li><li>Use the record as a conversation aid, never as a diagnosis.</li></ul><p>Feed Flow does not replace an IBCLC, midwife, nurse or physician, and it does not claim WHO Code certification or clinical endorsement.</p><a class="text-link" href="/ambassador">Professional and ambassador collaborations <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
""",
        "faqs": [
            ("Can I breastfeed and formula feed in the same app?", "Yes. Mixed feeding is a core part of Feed Flow. Nursing, pumping, expressed milk and formula stay in one timeline and daily overview."),
            ("Does Feed Flow assess milk supply?", "No. It records feeding and pumping history but does not diagnose low supply, evaluate feeding quality or replace lactation support."),
            ("Can a lactation consultant use the history with me?", "Yes. You can share your own records or a report during a consultation. The information is a conversation aid, not a clinical assessment."),
            ("Can I pause the nursing or pumping timer?", "Yes. Pause when you burp, switch or need a break, and resume when you carry on. It stays one session and each side keeps its own time."),
            ("Does FlowCast tell me when I must feed?", "No. It estimates a likely window from your baby's logged rhythm. Your baby's cues and professional guidance come first.")
        ],
        "related": [("/formula-feeding", "Formula & bottle tracking"), ("/growth-development", "Growth & development"), ("/ambassador", "IBCLC & professional ambassadors")]
    },
    {
        "slug": "solids-allergens", "file": "solids-allergens.html", "active": "health",
        "title": "Solid Foods, Allergen & Baby Reaction Tracker",
        "description": "Log solid foods, allergen introductions and later reactions in one timeline. Keep egg, peanut, milk and other food records ready for your health professional.",
        "eyebrow": "Solid foods & allergens", "h1": "A clear food story, even when the reaction comes later.",
        "intro": "Log meals and allergen introductions when they happen. Add an observed reaction minutes, hours or days later without losing the original food and timing.",
        "image": "/screens/health-allergens-360.webp", "srcset": "/screens/health-allergens-360.webp 1x, /screens/health-allergens-720.webp 2x", "width": 360, "height": 783,
        "alt": "The real Feed Flow allergen journey with six of nine major allergens introduced and a mild marker on egg.",
        "body": """
<section id="solids"><h2>Keep solid foods in the same daily picture</h2><p>The move to solid foods adds ingredients, meals, preferences and new questions. Feed Flow keeps solids alongside milk feeds so you can see the day as a whole rather than splitting food into a separate notebook.</p><p>Use the record to remember what was offered and when, which allergens have appeared, and what you observed afterwards. It is a food and health history, not a menu your baby must follow.</p></section>
<section id="allergens"><h2>Follow the major allergen journey</h2><p>The allergen journey gives you an at-a-glance record of introductions across nine major allergen groups. The allergen ring shows how many of nine you have tried. Each allergen opens with its meals, last attempt and reaction flags, so a food tried last week does not disappear into a daily feed list.</p><ul><li>Keep egg, peanut, tree nut, cow's milk, soy, wheat, fish, shellfish and sesame records together.</li><li>See which foods have been tried and which have not.</li><li>Add a reaction marker and your own observation notes.</li><li>Bring the food and reaction timeline to a qualified health professional.</li></ul><p>Feed Flow does not tell you when to introduce an allergen or whether a food is safe for your child. Follow local guidance and individualized advice, especially if your baby has eczema, an existing allergy or a previous reaction.</p></section>
<section id="later-reaction"><h2>Example: egg yesterday, a reaction note today</h2><div class="data-example"><span class="example-label">Example, not a diagnosis</span><div class="health-timeline"><div class="health-event"><time>Yesterday · 12:10</time><strong>Egg is logged with lunch</strong><p>The food and time remain in the allergen journey.</p></div><div class="health-event"><time>Today · 08:40</time><strong>A reaction note is added</strong><p>You record what you observed and when it appeared. The later note stays connected to the food history.</p></div></div></div><p>A time relationship alone does not prove that a food caused a symptom. Other foods, illness, skin irritation and many everyday factors can overlap. A clear diary helps a professional assess the situation; it does not replace that assessment.</p><a class="text-link" href="/guides/allergen-reaction-diary">How to keep an allergen reaction diary <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="reaction-support"><h2>Know when the diary is not the next step</h2><p>For severe, rapidly worsening or breathing-related symptoms, seek emergency medical care rather than stopping to log. For ongoing or concerning symptoms, contact your pediatrician or local health service.</p><p>For evidence-based clinical resources on food allergy, see the <a href="https://www.niaid.nih.gov/diseases-conditions/guidelines-clinicians-and-patients-food-allergy" target="_blank" rel="noopener">US National Institute of Allergy and Infectious Diseases guidelines</a>. Guidance for families varies by country and individual circumstance.</p></section>
""",
        "faqs": [
            ("Can I log a reaction after the food was recorded?", "Yes. That is a central part of the health timeline: keep the original food event and add an observed reaction when it happens, including later."),
            ("Does Feed Flow diagnose a food allergy?", "No. It records foods, times and observations. A qualified health professional must assess symptoms and diagnose an allergy."),
            ("Which allergens can I track?", "The allergen journey covers nine major groups: egg, peanut, tree nut, cow's milk, soy, wheat, fish, shellfish and sesame."),
            ("Can I track ordinary solid foods too?", "Yes. Solids sit alongside milk feeds in the daily record, while allergen introductions also appear in the allergen journey.")
        ],
        "related": [("/guides/allergen-reaction-diary", "Allergen reaction diary guide"), ("/baby-health", "Medicine, vaccines & health"), ("/growth-development", "Growth & development")]
    },
    {
        "slug": "growth-development", "file": "growth-development.html", "active": "growth",
        "title": "Baby Growth Tracker with WHO Weight Percentiles",
        "description": "Track baby weight, height and head circumference against WHO growth references. See percentiles, follow development milestones and share a clear baby report.",
        "eyebrow": "Growth & development", "h1": "Turn weight, height and head circumference into a story you can follow.",
        "intro": "See your baby's measurements against WHO growth references, follow the pattern over time and keep developmental milestones in the same record as feeding and health.",
        "image": "/screens/growth-report-360.webp", "srcset": "/screens/growth-report-360.webp 1x, /screens/growth-report-720.webp 2x", "width": 360, "height": 783,
        "alt": "A real Feed Flow report showing weight at the 49th percentile and height at the 50th percentile.",
        "body": """
<section id="weight"><h2>Baby weight tracking with WHO percentile context</h2><p>A weight measurement on its own is hard to interpret. Feed Flow places weight in the context of age and sex using WHO growth references, then shows a percentile and the pattern created by your baby's recorded measurements. Log weight, height and head circumference and see them against the WHO band, with the percentile named.</p><p>The example above is a real app report: <strong>7.4 kg at the 49th weight percentile</strong> and <strong>66.3 cm at the 50th height percentile</strong>. The percentile is context, not a grade. A higher number is not a better baby, and a single measurement does not establish a growth problem.</p><a class="text-link" href="/guides/who-growth-percentiles">Understand baby growth percentiles <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="height-head"><h2>Height and head circumference belong in the same record</h2><p>Track weight, height and head circumference together instead of keeping separate notes from each check-up. Feed Flow compares the measurements with WHO growth references and keeps them beside your child's broader development history.</p><ul><li><strong>Weight-for-age:</strong> follow the recorded weight pattern and percentile.</li><li><strong>Length or height:</strong> keep growth measurements together over time.</li><li><strong>Head circumference:</strong> retain another important check-up measurement in context.</li><li><strong>Growth curves:</strong> explore longer history and trends beyond everyday logging.</li></ul><p>The World Health Organization publishes the underlying <a href="https://www.who.int/tools/child-growth-standards/standards" target="_blank" rel="noopener">WHO Child Growth Standards</a>. Your health professional may use a different national reference or interpret measurements alongside examination and history.</p></section>
<section id="development"><h2>Development is more than a growth chart</h2><p>Record developmental milestones with dates, notes and photos. Keep those moments next to feeding and health records so the story of a check-up does not begin and end with weight.</p><p>Feed Flow does not screen for developmental conditions or tell you whether a milestone is delayed. It helps you remember what happened and bring questions to your pediatrician.</p></section>
<section id="report"><h2>A report ready for the next conversation</h2><p>A Baby Report turns your own logged information into a clear PDF that can be printed or shared before a visit.</p><p>Use the report to discuss a pattern, not to self-diagnose. Measurement technique, timing, prematurity, health history and clinical examination all matter.</p><div class="note"><strong>When to ask for advice</strong><p>Contact your pediatrician or local child health service if you are worried about feeding, growth, hydration, development or a change in your child's usual pattern. Do not wait for an app threshold to seek help.</p></div></section>
""",
        "faqs": [
            ("Does Feed Flow use WHO baby growth charts?", "Yes. It places weight, height and head circumference measurements in the context of WHO growth references. Your clinician may also use local references and clinical assessment."),
            ("What does the 49th weight percentile mean?", "In the reference population, about 49 percent of children of the same age and sex weigh less and about 51 percent weigh more. It is not a score or a target."),
            ("Can I track head circumference as well as weight and height?", "Yes. Head circumference, weight and height can be kept in the same growth record with WHO reference context."),
            ("Are growth curves free?", "Everyday milestone logging is free. Premium includes full growth curves, unlimited history and broader analytics; current options are shown in the App Store.")
        ],
        "related": [("/guides/who-growth-percentiles", "WHO percentile guide"), ("/baby-health", "Baby health records"), ("/solids-allergens", "Solid foods & allergens")]
    },
    {
        "slug": "baby-health", "file": "baby-health.html", "active": "health",
        "title": "Baby Health Tracker: Sleep, Diapers, Medicines & Reactions",
        "description": "Log sleep, diapers, medicines, vaccines, vitamin D, allergens, reactions and health notes in one timeline. Bring clearer records to your pediatrician.",
        "eyebrow": "Baby health records", "h1": "The health details you never want to reconstruct from memory.",
        "intro": "Keep sleep, diapers, medicines, vaccination dates, health reactions, allergens, supplements and notes beside feeding and growth. Feed Flow remembers the record; your health professional handles the medical advice.",
        "image": "/screens/health-allergens-360.webp", "srcset": "/screens/health-allergens-360.webp 1x, /screens/health-allergens-720.webp 2x", "width": 360, "height": 783,
        "alt": "Feed Flow's real health and allergen screen with food attempts and reaction status.",
        "body": """
<section id="sleep-diapers"><h2>Sleep and diapers, next to the feeds</h2><p>What goes in, what comes out and how your baby rests belong in the same day. Start a sleep with one tap and end it when your baby wakes, also from the Lock Screen. A night with wakings stays one sleep. Log a diaper as wet, dirty, both or dry, with color and consistency only when you want them.</p><p>Both show on Today and in the journal, and both are in the report. Feed Flow records sleep and diapers. It does not predict sleep, set a schedule or judge a diaper.</p><a class="text-link" href="/sleep-tracker">How sleep tracking works <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><br><a class="text-link" href="/diaper-tracker">How diaper tracking works <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="medicines"><h2>Medicine records without dosing guesswork</h2><p>Log when a medicine was given and keep the name and your own notes in the health timeline. This is especially useful when caregivers share responsibility or a clinician later asks what happened and when.</p><p>Feed Flow does not calculate doses, check interactions, recommend medicines or tell you when the next dose is safe. Use the medicine label and instructions from your pediatrician or pharmacist.</p></section>
<section id="vaccines"><h2>Vaccination dates in the same baby history</h2><p>Record vaccines and their dates alongside other health events. Instead of searching through papers before an appointment, you can keep the vaccination note with the rest of your child's health record.</p><p>Vaccine schedules differ by country and individual circumstance. Feed Flow does not create a schedule or tell you which vaccine is due; use your national program and health professional for that guidance.</p></section>
<section id="reactions"><h2>Allergens, symptoms and health reactions over time</h2><p>Food introductions and later observations belong on a timeline. Log egg yesterday, add a reaction note today, and retain both events with their actual times. The same record can hold other health notes you want to discuss.</p><p>Type a tag such as #rash in any comment and pick it again the next time you write one, so the same thing is easy to find again.</p><a class="text-link" href="/solids-allergens">Explore solid foods and allergen tracking <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><div class="note"><strong>Timing is not causation</strong><p>A symptom recorded after a food or medicine does not prove that it caused the symptom. Feed Flow does not diagnose allergies or adverse effects. For severe or rapidly worsening symptoms, seek emergency care rather than stopping to log.</p></div></section>
<section id="vitamin-d"><h2>Vitamin D drops and formula-label contributions</h2><p>Log vitamin D supplements and record the vitamin D listed on your formula label. Keeping both in one place makes it easier to discuss your child's actual routine with a pediatrician or pharmacist.</p><p>Recommendations vary by feeding method, formula intake, age and country. Feed Flow adds your logged drops to the vitamin D in formula, read from the label values. It does not recommend a supplement or a dose.</p><a class="text-link" href="/guides/vitamin-d-for-babies">Read the vitamin D tracking guide <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="visits"><h2>Bring a coherent record to the appointment</h2><p>Feeding, diapers, sleep, growth, medicines, vaccines and reactions can all matter in the same conversation. Feed Flow keeps them together so you can spend less time searching and more time explaining what you have observed.</p><p>Reports include feeding, diapers, sleep, growth, milestones, allergens and reactions. You choose what to share and with whom; your baby's data stays in your own iCloud.</p></section>
""",
        "faqs": [
            ("Can I track sleep and diapers in Feed Flow?", "Yes. Sleep is started and ended with one tap, and a diaper is logged as wet, dirty, both or dry. Both appear on Today, in the journal and in the baby report."),
            ("Can Feed Flow remind me which medicine dose to give?", "No. It keeps a record of medicines and times but does not recommend or calculate doses. Follow the label and your clinician or pharmacist."),
            ("Can I log vaccines from my national program?", "Yes. Record the vaccination and date in your child's health history. Feed Flow does not create or replace an official vaccination schedule."),
            ("Does the app track vitamin D from both drops and formula?", "Yes. It can log supplement drops and retain vitamin D information from the formula label so both appear in your records."),
            ("Can Feed Flow diagnose a reaction?", "No. It records observations and timing for discussion with a professional. Seek urgent medical help for severe or rapidly worsening symptoms.")
        ],
        "related": [("/sleep-tracker", "Sleep tracker"), ("/diaper-tracker", "Diaper tracker"), ("/guides/vitamin-d-for-babies", "Vitamin D tracking")]
    },
    {
        "slug": "flowcast", "file": "flowcast.html", "active": "feeding",
        "title": "FlowCast Next-Feed Prediction & Meal Planning | Feed Flow",
        "description": "See your baby's next feeding window with FlowCast. Get optional notifications, likely amounts and day-ahead meal planning based on your baby's own rhythm.",
        "eyebrow": "FlowCast predictions", "h1": "See when the next feed is likely, learned from your baby.",
        "intro": "FlowCast turns your baby's recent feeding history into likely windows, estimated amounts and a practical day-ahead guide. Prepare for the next feed without treating a prediction as a schedule. The time of the next feed is free on the Today screen when you log bottles. Showing it beside your baby's picture on Home, and the rest of the day ahead, are part of Premium.",
        "image": "/screens/flowcast-360.webp", "srcset": "/screens/flowcast-360.webp 1x, /screens/flowcast-720.webp 2x", "width": 360, "height": 783,
        "alt": "The real FlowCast screen with a next-feed window, estimated amount and a sequence of later feeding windows.",
        "body": """
<section id="prediction"><h2>Next-feed predictions from your baby's own rhythm</h2><p>After about four days of logged feeds FlowCast looks at your baby's recent pattern and shows a likely window for the next feed and the day ahead.</p><p>The estimate can include a likely amount and the gaps between feeds. It is built from your records, so it reflects this baby rather than a generic feeding timetable.</p><ul><li>See the next likely feeding window and when it opens.</li><li>Review later windows across the day.</li><li>Use estimated amounts as preparation guidance, not a portion your baby must finish.</li><li>The more days you log, the clearer it gets.</li></ul></section>
<section id="notification"><h2>An optional notification when the next window opens</h2><p>Once your baby's rhythm is steady, about a week of regular days, Feed Flow can send a reminder when the next window opens. It is a cue to start getting milk or a bottle ready.</p><p>The reminder is optional and follows the prediction. Feed Flow refreshes its timing as new feeds are logged and when you return to the app, so it does not keep showing an old window.</p><div class="note"><strong>A nudge, never an alarm you must obey</strong><p>Feed when your baby needs it, whether that is before, during or after the predicted window. FlowCast does not assess hunger, diagnose a feeding issue or replace your judgment.</p></div></section>
<section id="planning"><h2>Plan the next bottle</h2><p>FlowCast works beside the app's learned bottle sizes. Together they help you answer two practical questions: when might the next feed happen, and roughly how much should we prepare?</p><p>Preparing closer to your baby's usual amount can reduce leftovers without pressuring anyone to finish. A little milk left over is normal, and nobody needs to finish a bottle.</p><a class="text-link" href="/formula-feeding">Explore formula planning and bottle sizes <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="honesty"><h2>What FlowCast does not know</h2><p>FlowCast is an estimate from your baby's own logged feeds. It gets closer the more regular the rhythm is and the more feeds you log, and it is weaker in the first days. Growth spurts, cluster feeding, illness, travel, daycare and ordinary chaotic days can all change a feeding pattern. FlowCast cannot see those causes. If you mark your baby as not feeling well, FlowCast leaves those days out of what it learns. With Premium, the day ahead also pauses until your baby is better. It does not promise that the next feed will happen inside its window.</p><p>Use it as a gentle planning aid beside your baby's cues and your health professional's guidance. It is not a medical prediction or a feeding schedule to enforce.</p></section>
""",
        "faqs": [
            ("When does FlowCast start predicting the next feed?", "After about four days of feeding history, FlowCast can begin showing likely windows from your baby's own logged rhythm. More consistent history gives it a clearer basis."),
            ("Can FlowCast notify me about the next feed?", "Yes. Once your baby's rhythm is steady, about a week of regular days, Feed Flow can send a reminder when the next window opens. A reminder when the usual feeding time comes around is free, once the rhythm is steady. It is a planning nudge, not an alarm you need to follow."),
            ("Is FlowCast free?", "Logging feeds, sleep and diapers is free. The time of the next feed is free on the Today screen when you log bottles. Showing it beside your baby's picture on Home, and the rest of the day ahead, are part of Premium. If you only nurse, the FlowCast card is part of Premium too. Current options are shown in the App Store."),
            ("Should I feed my baby only inside the FlowCast window?", "No. Always respond to your baby's cues and professional guidance. A predicted window is a useful estimate, not a rule or a medical recommendation.")
        ],
        "related": [("/formula-feeding", "Formula and bottle tracker"), ("/breastfeeding-pumping", "Nursing tracker"), ("/baby-report", "Baby Reports")]
    },
    {
        "slug": "vitamin-d-tracker", "file": "vitamin-d-tracker.html", "en_only": {"faqs": [], "citations": ["https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/Vitamin-Iron-Supplements.aspx", "https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html"]}, "tiers": "Download Feed Flow and start logging today. Logging feeds, sleep and diapers is free.", "meta": "Free to download · iPhone · Your baby’s log stays in your own iCloud", "active": "health",
        "title": "Vitamin D Tracker for Drops & Formula | Feed Flow",
        "description": "Track baby vitamin D from drops and formula, and see the day's total. Vitamin D tracking comes with Premium.",
        "eyebrow": "Vitamin D tracking", "crumb": "Vitamin D tracker", "h1": "Vitamin D from drops and formula, added up",
        "intro": "Log the drops with one tap. Feed Flow adds the vitamin D from today’s formula. Vitamin D tracking comes with Premium.",
        "image": "/screens/vitamin-d-detail-450.webp", "srcset": "/screens/vitamin-d-detail-450.webp 1x, /screens/vitamin-d-detail-900.webp 2x", "width": 450, "height": 410,
        "alt": "The vitamin D card on Feed Flow's Today screen, checked as given today at 3:02 PM.",
        "body": """
<section id="calculation"><h2>What counts toward the total</h2><ul><li>Drops count with the dose you logged.</li><li>Formula counts by how much your baby drank and the vitamin D on the label. For formulas we know, the app fills it in. Check it against your can.</li><li>The card separates formula and drops, so you can see where the total comes from.</li><li>If the app does not know the vitamin D in a product, it says so and leaves it out.</li></ul><p>Breast milk is not counted, because the app has no label to read.</p></section>
<section id="remaining"><h2>What the screen tells you</h2><p>For a baby under one, the vitamin D screen compares the formula and drops you logged that day with the <a href="https://www.healthychildren.org/English/healthy-living/nutrition/Pages/Vitamin-D-On-the-Double.aspx" target="_blank" rel="noopener">American Academy of Pediatrics</a> guidance it links to.</p><p>The dose saved with each tap is 400 IU until you choose another one in Settings.</p><div class="note"><strong>Your pediatrician sets the plan, not the app</strong><p>The app only adds up what you logged. It can't tell you if your baby is getting the right amount. Check with your pediatrician, and use the label on your drops.</p></div></section>
<section id="habit"><h2>One tap a day, and a reminder</h2><p>Mark today's drops with one tap and see when they were logged. The vitamin D screen shows on how many of the last 14 days drops were logged.</p><p>Vitamin D tracking is off until you turn on <strong>Track vitamin D</strong> in Settings. Then a reminder comes in the evening on days when no drops are logged. You can change the time or turn it off.</p><p>The drops you log are part of the shared baby log. Caregivers who also have Premium can see that they were given.</p></section>
<section id="sources"><h2>Read the advice yourself</h2><p>The CDC explains vitamin D for babies who get <a href="https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html" target="_blank" rel="noopener">breast milk, formula or both</a>.</p><a class="text-link" href="/guides/vitamin-d-for-babies">Read the vitamin D tracking guide <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
""",
        "faqs": [
            ("Does Feed Flow calculate vitamin D from formula?", "Yes, with Premium. It uses the amount your baby drank and the vitamin D on the formula label."),
            ("What does the vitamin D screen show?", "The vitamin D counted so far today, from formula and from drops, beside the American Academy of Pediatrics guidance."),
            ("Does the app decide whether my baby needs a supplement?", "No. It adds up what you logged and shows the American Academy of Pediatrics guidance beside it.")
        ],
        "related": [("/guides/vitamin-d-for-babies", "Vitamin D tracking guide"), ("/formula-feeding", "Formula brands & nutrition"), ("/baby-health", "Medicine & supplement records")]
    },
    {
        "slug": "baby-report", "file": "baby-report.html", "active": "growth",
        "title": "Baby Log for Your Pediatrician Visit | Feed Flow!",
        "description": "Create a baby report with feeding totals, diapers, sleep, growth curves, allergens and reactions. Private in your iCloud and ready to share.",
        "eyebrow": "Baby Reports", "h1": "A baby report for your pediatrician, from your own log.",
        "intro": "Turn everyday records into a clear PDF for a nurse, pediatrician or lactation consultation. Feeding, diapers, sleep, growth and milestones stay private in your own iCloud until you choose to share.",
        "image": "/screens/formula/10-feeding-report-360.webp", "srcset": "/screens/formula/10-feeding-report-360.webp 1x, /screens/formula/10-feeding-report-720.webp 2x", "width": 360, "height": 780,
        "alt": "A real Feed Flow Baby Report with feeding totals, growth since birth, daily averages and percentiles.",
        "body": """
<section id="inside"><h2>Feeding, diapers, sleep, growth and milestones in one PDF</h2><p>A Baby Report brings the information you already logged into one calm document. Start with the baby's summary, then move into feeding patterns and growth rather than assembling screenshots and notes before an appointment.</p><ul><li>Milk and feed totals, daily averages and the period covered.</li><li>Weekly feeding patterns and amounts prepared, taken and left.</li><li>Wet and dirty diapers per day, and sleep as naps and nights.</li><li>Solid foods, allergens offered and the reactions you logged.</li><li>Weight, height and head circumference with WHO reference percentiles.</li><li>Developmental milestones with their recorded dates.</li></ul><p>The detailed growth page explains what a percentile means in plain language and keeps the emphasis on following your baby's own curve rather than chasing a score.</p></section>
<section id="example"><h2>See an example report</h2><p>These two reports were made with the app's own share button from example babies, not real families. Open one to see what a professional receives.</p><ul><li><a href="/examples/FeedFlow-Baby-Report-example-Theo.pdf">Theo, 3 months, in English (PDF)</a></li><li><a href="/examples/FeedFlow-Informe-ejemplo-Maya-es.pdf">Maya, 6 months, in Spanish (PDF)</a></li></ul></section>
<section id="conversation"><h2>Made for a better professional conversation</h2><p>Print the report, share the PDF or open it during a visit. A nurse can see the trend, a pediatrician can review the broader picture, and an IBCLC can discuss feeding history with concrete amounts and times. For a baby under two weeks, the daily feed and diaper counts are on the first page, because those are the numbers asked for in the first visits.</p><p>Feed Flow does not diagnose from the report or replace an examination. It gives you and your chosen professional a clearer starting point.</p><a class="text-link" href="/growth-development">Explore WHO growth tracking <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><br><a class="text-link" href="/for-professionals">For professionals: how families share it with you <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="privacy"><h2>Private in your iCloud until you decide to share</h2><p>Your baby's records live on your device and in your own iCloud, not on a Feed Flow server. Caregiver sharing uses your private iCloud setup. Exporting or sharing a report is an action you take, not something that happens automatically.</p><p>With Premium you can also export your data as files. You can delete it at any time. The report is a view of your record, not a separate advertising profile.</p><a class="text-link" href="/privacy">Read the privacy policy <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="access"><h2>Get your Baby Report</h2><p>You build a Baby Report in the app from the feeds, diapers, sleep, growth measurements and milestones you have already logged.</p><p>Everyday feed logging remains free. See the current purchase options and regional pricing in the App Store.</p></section>
""",
        "faqs": [
            ("What is included in the Baby Report?", "Feeding totals and patterns, wet and dirty diapers, sleep, solids with allergens and reactions, growth curves and percentiles for weight, height and head circumference, and developmental milestones from your own records."),
            ("Can I share the report with my pediatrician or IBCLC?", "Yes. You can print or share the PDF before or during an appointment. It is a conversation aid, not a diagnosis."),
            ("Is my baby's report stored on Feed Flow's servers?", "No. Baby data stays on your device and in your own iCloud. You decide when to export or share a report."),
            ("Do I need full Premium for reports?", "Reports are included with Premium, and a separate Reports Pass is available. The App Store shows current options and prices.")
        ],
        "related": [("/growth-development", "Growth & development"), ("/baby-health", "Baby health records"), ("/for-professionals", "For professionals")]
    },
    {
        "slug": "resources", "file": "resources.html", "active": "resources",
        "title": "Baby Feeding, Sleep, Diaper & Health Guides | Feed Flow",
        "description": "Guides on formula, breastfeeding, pumping, solids, allergens, sleep, diapers, baby growth and vitamin D.",
        "eyebrow": "Guides", "h1": "Useful answers for feeding, sleep, diapers, growth and health.",
        "intro": "Start with a specific question or explore a feature. The health guides name their sources, and every guide starts with where to get help.",
        "image": "/screens/flowcast-360.webp", "srcset": "/screens/flowcast-360.webp 1x, /screens/flowcast-720.webp 2x", "width": 360, "height": 783,
        "alt": "Feed Flow's FlowCast screen with likely feeding windows based on the baby's history.",
        "body": """
<section id="guides"><h2>Practical health and tracking guides</h2><p>Short guides to the questions parents ask most. Official sources are linked where guidance matters.</p><div class="resource-grid"><a class="resource-card" href="/guides/should-you-use-a-feeding-tracker"><span class="tag">Start here</span><h3>Should you use a feeding tracker?</h3><p>An honest answer: when tracking helps, when it adds pressure, and how to log calmly.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/guides/formula-safety"><span class="tag">Formula</span><h3>Formula preparation and storage</h3><p>How long made formula keeps, what the label tells you, and how a countdown helps you remember.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/guides/who-growth-percentiles"><span class="tag">Growth</span><h3>Baby growth percentiles explained</h3><p>What weight, length and head-circumference percentiles do and do not mean.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/guides/allergen-reaction-diary"><span class="tag">Allergens</span><h3>Keeping a reaction diary</h3><p>What to write down when a reaction shows up hours after a meal.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/guides/vitamin-d-for-babies"><span class="tag">Vitamin D</span><h3>Vitamin D: drops and formula together</h3><p>How to keep track of vitamin D from drops and formula in one place.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></div></section>
<section id="features"><h2>Find the right part of Feed Flow</h2><div class="resource-grid"><a class="resource-card" href="/formula-feeding"><span class="tag">Bottle</span><h3>Formula & bottle feeding</h3><p>Brands, timers and the nutrition on the label.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/nursing-tracker"><span class="tag">Nursing</span><h3>Nursing tracker</h3><p>A timer for each side, with a pause.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/pumping-tracker"><span class="tag">Pumping</span><h3>Pumping tracker</h3><p>What you pumped, beside what your baby drank.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/solids-allergens"><span class="tag">Food</span><h3>Solids & allergens</h3><p>First foods, meals and any reactions.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/growth-development"><span class="tag">Growth</span><h3>Growth & development</h3><p>Percentiles, milestones and reports for the checkup.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></div></section>
<section id="smart-tools"><h2>More of what the app does</h2><div class="resource-grid"><a class="resource-card" href="/sleep-tracker"><span class="tag">Sleep</span><h3>Sleep tracker</h3><p>Naps and nights, with every waking kept in the same night.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/diaper-tracker"><span class="tag">Diapers</span><h3>Diaper tracker</h3><p>Wet and dirty counts for the day, with details when you want them.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/questions"><span class="tag">Answers</span><h3>Questions and answers</h3><p>What parents and professionals ask us, answered plainly.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/roadmap"><span class="tag">Overview</span><h3>What Feed Flow does</h3><p>Every area of the app, with a link to its page.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/flowcast"><span class="tag">FlowCast</span><h3>Next-feed predictions</h3><p>When the next feed is likely, and with Premium the day ahead with amounts.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/vitamin-d-tracker"><span class="tag">Nutrition</span><h3>Vitamin D tracker</h3><p>With Premium, drops plus formula vitamin D, with the day's total beside the daily reference.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><a class="resource-card" href="/baby-report"><span class="tag">PDF</span><h3>Baby Reports</h3><p>With Premium, feeding, growth curves and milestones in one PDF you can share.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></div></section>
<section id="professionals"><h2>For lactation and feeding professionals</h2><p>Feed Flow is a record-keeping companion for families, not a clinical decision tool. IBCLCs, lactation experts, dietitians and feeding professionals can read what a parent shares and talk about what really happened.</p><ul><li>Review feeding sequences and bottle details rather than relying on recall.</li><li>Keep growth, health notes and reactions in context.</li><li>Share only information the parent chooses to provide.</li><li>Keep diagnosis, treatment and individualized feeding advice with the qualified professional.</li></ul><a class="text-link" href="/for-professionals">Feed Flow for professionals <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><br><a class="text-link" href="/professional-collaborations">Work with us as a professional <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><br><a class="text-link" href="/ambassador">Become an ambassador <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a><br><a class="text-link" href="/mom-creator-affiliate-program">Earn as a mom creator <svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></section>
<section id="trusted-partners"><h2>A trusted partner</h2><p>Someone we know and trust, for the parts of feeding an app cannot teach.</p><div class="resource-grid"><a class="resource-card" href="https://milkology.org" target="_blank" rel="noopener"><span class="tag">Classes</span><h3>Milkology</h3><p>Online breastfeeding and pumping classes from Stacey Stewart, a certified lactation educator. At your own pace, before or after the baby arrives.</p><svg class="icon" aria-hidden="true"><use href="/assets/icons.svg#arrow"/></svg></a></div></section>
""",
        "faqs": [],
        "related": [("/baby-health", "Baby health tracker"), ("/questions", "Questions and answers"), ("/support", "Get support")]
    },
    {
        "slug": "guides/formula-safety", "file": "guides/formula-safety.html", "active": "resources", "guide": True,
        "title": "Formula Safety: Prep, Storage & Bottle Timers | Feed Flow",
        "description": "How long can formula sit out? The time limits for a fresh bottle, a started bottle and the fridge, and how a countdown helps you keep track.",
        "eyebrow": "Formula safety guide", "h1": "How long can a prepared bottle stay out?",
        "intro": "Use a prepared bottle within 2 hours of making it, and within 1 hour from when your baby starts drinking, says the US Centers for Disease Control and Prevention (CDC). The American Academy of Pediatrics (AAP) is stricter: 1 hour at room temperature, even if your baby has not started. Go by the stricter figure, or ask your baby's doctor. A Feed Flow timer can keep track of the time for you.",
        "image": "/screens/formula/02-lock-screen-360.webp", "srcset": "/screens/formula/02-lock-screen-360.webp 1x, /screens/formula/02-lock-screen-720.webp 2x", "width": 360, "height": 780,
        "alt": "A real iPhone lock screen showing Feed Flow's bottle countdown.", "en_only": {"date": "2026-12-31", "faqs": [], "citations": ["https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html", "https://www.cdc.gov/infant-feeding-emergencies-toolkit/php/powdered-infant-formula.html", "https://www.cdc.gov/infant-toddler-nutrition/bottle-feeding/index.html", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/dehydration.aspx", "https://www.nhs.uk/conditions/dehydration/", "https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/"], "image": "/screens/guides/formula-bottle-360.webp", "srcset": "/screens/guides/formula-bottle-360.webp 1x, /screens/guides/formula-bottle-720.webp 2x", "height": 783, "alt": "Feed Flow’s countdown on a formula bottle: 27:50 left of 1 hour, 3 oz left in the bottle and 2.5 oz taken."},
        "body": """
<section id="windows"><h2>Three times to know</h2><p>The CDC page on <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html" target="_blank" rel="noopener">formula preparation and storage</a> gives these limits for prepared formula:</p><ul><li><strong>Made, not started:</strong> use it within 2 hours of making it, says the CDC. The AAP is stricter: on its page about <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions" target="_blank" rel="noopener">formula feeding questions</a>, a prepared bottle is thrown out once it has been at room temperature for over 1 hour. Go by the stricter figure, or ask your baby's doctor.</li><li><strong>Started:</strong> use it within 1 hour from when the feeding begins.</li><li><strong>In the fridge:</strong> if you will not start it within 2 hours, put it in the fridge at once and use it within 24 hours.</li></ul><p>To turn these limits into a clock time for the bottle in front of you, use the <a href="/tools/milk-timer">milk timer</a>. These are the CDC's limits for the US. Check the formula label too.</p><div class="note"><strong>Leftovers are different</strong><p>Throw out what is left in the bottle after a feeding. Formula mixed with your baby's saliva can grow bacteria, the CDC says. Its <a href="https://www.cdc.gov/infant-feeding-emergencies-toolkit/php/powdered-infant-formula.html" target="_blank" rel="noopener">emergency page</a> adds not to refrigerate it for later.</p></div></section>
<section id="preparation"><h2>How you make it matters too</h2><p>The CDC page on <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html" target="_blank" rel="noopener">formula preparation and storage</a> has the full steps. These are the main ones:</p><ul><li>Clean and sanitize the bottle.</li><li>For powder, use water from a source you can trust.</li><li>Use the amount of water on the label. Measure the water first, then add the powder.</li><li>Do not use formula after its “Use By” date.</li></ul><h3>Extra steps for some babies</h3><p>The CDC asks for extra steps if your baby is younger than 2 months, was born before 37 weeks of pregnancy, or has a weakened immune system. It says: “These babies could get very sick if they drink formula contaminated with bacteria, such as Cronobacter.”</p><p>For these babies, powder must be mixed with very hot water. Boil the water, wait about five minutes, and then mix. Let the bottle cool before you feed your baby. Test a few drops on your wrist: it should feel warm, not hot.</p><p>During or after an emergency, the CDC's <a href="https://www.cdc.gov/infant-feeding-emergencies-toolkit/php/powdered-infant-formula.html" target="_blank" rel="noopener">emergency page</a> calls ready-to-feed formula the safest option for families who need formula. It says using it is especially important for the same babies. Ask your baby's doctor which formula to use day to day.</p></section>
<section id="timer"><h2>Where Feed Flow helps, and where it cannot</h2><figure class="shot guide-shot"><img src="/screens/guides/formula-bottle-360.webp" srcset="/screens/guides/formula-bottle-360.webp 1x, /screens/guides/formula-bottle-720.webp 2x" width="360" height="783" loading="lazy" decoding="async" alt="Feed Flow’s countdown on a formula bottle: 27:50 left of 1 hour, 3 oz left in the bottle and 2.5 oz taken."></figure><p>The countdown starts when you start the bottle in the app, so start it as you make it. For formula it is set to one hour, and for pumped milk to two hours. Those are the app's starting times, and you can change them in Settings. Our <a href="/guides/breast-milk-storage">breast milk storage guide</a> has the CDC's limits for pumped milk. The countdown stays on the Lock Screen, so you do not have to remember when you made the bottle.</p><ul><li>The app records the time you enter; it does not sense the room or refrigerator temperature.</li><li>A timer cannot tell whether the bottle was made correctly or whether your baby already drank from it.</li><li>The CDC limits only work if you know when the bottle was made and when your baby started drinking. If you are not sure of either, throw it away.</li></ul><p>Feed Flow keeps the time. The rules come from the CDC and the label.</p></section>
<section id="less-waste"><h2>Waste less formula</h2><p>Make only what your baby will eat in one bottle, the CDC's <a href="https://www.cdc.gov/infant-feeding-emergencies-toolkit/php/powdered-infant-formula.html" target="_blank" rel="noopener">emergency page</a> says. Once you have logged at least five bottles on at least three days, Feed Flow offers the amounts you usually pour as one-tap buttons, and you can turn this off in Settings.</p><p>If your baby shows signs of being full, do not push them to finish. It can lead to eating more than they need, says the CDC page on <a href="https://www.cdc.gov/infant-toddler-nutrition/bottle-feeding/index.html" target="_blank" rel="noopener">bottle feeding</a>.</p></section>
<section id="sources"><h2>Sources</h2><ul><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html" target="_blank" rel="noopener">Infant Formula Preparation and Storage</a></li><li>CDC: <a href="https://www.cdc.gov/infant-feeding-emergencies-toolkit/php/powdered-infant-formula.html" target="_blank" rel="noopener">Prepare and Store Powdered Infant Formula in an Emergency</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/bottle-feeding/index.html" target="_blank" rel="noopener">About Feeding From a Bottle</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions" target="_blank" rel="noopener">Bottle-Feeding (Formula) Questions symptom checker</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx" target="_blank" rel="noopener">When Your Child Needs Emergency Medical Services</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/dehydration.aspx" target="_blank" rel="noopener">Signs of Dehydration in Infants &amp; Children</a></li><li>NHS: <a href="https://www.nhs.uk/conditions/dehydration/" target="_blank" rel="noopener">Dehydration</a></li><li>NHS: <a href="https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/" target="_blank" rel="noopener">When to get urgent medical help for babies and children under 5</a></li></ul><p>Checked on December 31, 2026: the pages from the American Academy of Pediatrics and the NHS.</p></section>
""",
        "faqs": [
            ("Can prepared formula always sit out for two hours?", "No. The CDC limit is 2 hours from when you made the bottle, and 1 hour from when your baby starts drinking. The AAP is stricter: it says to throw out prepared formula after more than 1 hour at room temperature. Go by the stricter figure, or ask your baby's doctor. If you will not use it in that time, put it in the refrigerator at once and use it within 24 hours. Check the label too."),
            ("Can I save a bottle my baby did not finish?", "No. The CDC says to throw out formula left after the feed. Do not put it in the refrigerator for later."),
            ("Can Feed Flow tell me if a bottle is still good?", "No. It records times and shows a countdown. It cannot measure temperature or tell how the bottle was made or handled.")
        ],
        "related": [("/formula-feeding", "Formula feeding tracker"), ("/guides/vitamin-d-for-babies", "Vitamin D & formula"), ("/resources", "All guides")]
    },
    {
        "slug": "guides/who-growth-percentiles", "file": "guides/who-growth-percentiles.html", "active": "resources", "guide": True,
        "title": "Baby Growth Percentiles: Weight & Length | Feed Flow",
        "description": "What does a baby weight percentile mean? What the growth charts for weight, length and head size show, why the pattern matters, and how Feed Flow draws them.",
        "eyebrow": "Growth guide", "h1": "What does your baby’s growth percentile actually mean?",
        "intro": "A percentile on a World Health Organization (WHO) growth chart compares your baby with other babies of the same age and sex. It is not a grade or a target. The US Centers for Disease Control and Prevention (CDC) says growth is followed through a series of measurements over time, not one number.",
        "image": "/screens/growth-report-360.webp", "srcset": "/screens/growth-report-360.webp 1x, /screens/growth-report-720.webp 2x", "width": 360, "height": 783,
        "alt": "A real Feed Flow report showing the 49th weight percentile and 50th height percentile.", "en_only": {"date": "2026-12-31", "citations": ["https://medlineplus.gov/ency/article/001910.htm", "https://www.who.int/tools/child-growth-standards/standards", "https://www.cdc.gov/growth-chart-training/hcp/using-growth-charts/who-using.html", "https://www.nhs.uk/baby/babys-development/height-weight-and-reviews/baby-height-and-weight/", "https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Breast-Feeding+Questions", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions", "https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/"], "image": "/screens/guides/growth-360.webp", "srcset": "/screens/guides/growth-360.webp 1x, /screens/guides/growth-720.webp 2x", "alt": "Feed Flow’s Growth screen for Maya at 6 months: the 54th weight percentile, with her weight in pounds drawn on the percentile range from the 3rd to the 97th."},
        "body": """
<section id="meaning"><h2>What a percentile means</h2><p>Take the 54th percentile for weight as an example. If a baby is at the <strong>54th percentile for weight for age</strong>, about 54 out of 100 children of the same age and sex in the reference population weigh less, and about 46 weigh more. The MedlinePlus page on <a href="https://medlineplus.gov/ency/article/001910.htm" target="_blank" rel="noopener">growth charts</a> explains percentiles the same way.</p><p>Being at the 54th percentile does not mean the baby is 54 percent healthy, 54 percent grown, or expected to move toward the 100th percentile. MedlinePlus, from the US National Library of Medicine, says a wide range is considered normal, and that some changes on a chart may concern your child's provider more than others: see its page on <a href="https://medlineplus.gov/ency/article/001910.htm" target="_blank" rel="noopener">growth charts</a>. Your pediatrician can tell you what a number means for your baby. <a href="#when-to-get-help">See When to get help</a>.</p></section>
<section id="measurements"><h2>Weight, length and head size answer different questions</h2><ul><li><strong>Weight for age</strong> compares your baby's weight with babies of the same age and sex.</li><li><strong>Length for age</strong> does the same for how long your baby is.</li><li><strong>Head size for age</strong> follows how the head grows.</li><li><strong>Weight for length</strong> compares weight with length.</li></ul><p>All four are among the WHO charts the CDC page on <a href="https://www.cdc.gov/growth-chart-training/hcp/using-growth-charts/who-using.html" target="_blank" rel="noopener">growth charts</a> recommends from birth to age 2. Your pediatrician looks at them together, and knows your baby's history.</p></section>
<section id="pattern"><h2>The pattern matters more than chasing a line</h2><p>The CDC page on <a href="https://www.cdc.gov/growth-chart-training/hcp/using-growth-charts/who-using.html" target="_blank" rel="noopener">growth charts</a> tells health care professionals to follow growth through a series of accurate measurements over time. One number may not show the whole picture, says the MedlinePlus page on <a href="https://medlineplus.gov/ency/article/001910.htm" target="_blank" rel="noopener">growth charts</a>. If a single number worries you, ask your pediatrician. You do not have to wait for the next measurement.</p><p>The UK's National Health Service (NHS) page on <a href="https://www.nhs.uk/baby/babys-development/height-weight-and-reviews/baby-height-and-weight/" target="_blank" rel="noopener">your baby's weight</a> describes how far measurements may move between the lines on the UK's charts. Those are not the lines you see in Feed Flow, which draws only the 3rd and the 97th percentile, so do not count lines that way in the app. Ask your pediatrician what the pattern means for your baby.</p><p>The curves come from the WHO <a href="https://www.who.int/tools/child-growth-standards/standards" target="_blank" rel="noopener">Child Growth Standards</a>. They reflect how children grow in very good conditions, the CDC explains. It recommends the WHO charts from birth to age 2 and the CDC charts after that.</p></section>
<section id="tracking"><h2>How Feed Flow shows growth</h2><figure class="shot guide-shot"><img src="/screens/guides/growth-360.webp" srcset="/screens/guides/growth-360.webp 1x, /screens/guides/growth-720.webp 2x" width="360" height="783" loading="lazy" decoding="async" alt="Feed Flow’s Growth screen for Maya at 6 months: the 54th weight percentile, with her weight in pounds drawn on the percentile range from the 3rd to the 97th."></figure><p>Log weight, length and head circumference and see them on growth percentile charts, with the percentile named. Logging all three is free, and so is the weight curve. The length and head curves come with Premium.</p><p>You can keep milestones beside the measurements, and bring the feeding and growth history to a checkup as a Baby Report. The report is part of Premium.</p><p>Our guide <a href="/guides/is-my-baby-eating-enough">Is my baby eating enough?</a> covers the signs of enough milk. <a href="#when-to-get-help">See When to get help</a>.</p></section>
<section id="sources"><h2>Sources</h2><ul><li>MedlinePlus, US National Library of Medicine: <a href="https://medlineplus.gov/ency/article/001910.htm" target="_blank" rel="noopener">Growth chart</a></li><li>WHO: <a href="https://www.who.int/tools/child-growth-standards/standards" target="_blank" rel="noopener">Child Growth Standards</a></li><li>CDC: <a href="https://www.cdc.gov/growth-chart-training/hcp/using-growth-charts/who-using.html" target="_blank" rel="noopener">Using the WHO Growth Charts</a></li><li>NHS: <a href="https://www.nhs.uk/baby/babys-development/height-weight-and-reviews/baby-height-and-weight/" target="_blank" rel="noopener">Your baby's weight and height</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html" target="_blank" rel="noopener">Newborn Breastfeeding Basics</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx" target="_blank" rel="noopener">When Your Child Needs Emergency Medical Services</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Breast-Feeding+Questions" target="_blank" rel="noopener">Breast-Feeding Questions symptom checker</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions" target="_blank" rel="noopener">Bottle-Feeding (Formula) Questions symptom checker</a></li><li>NHS: <a href="https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/" target="_blank" rel="noopener">When to get urgent medical help for babies and children under 5</a></li></ul><p>Checked on December 31, 2026: the pages from MedlinePlus, the WHO, the NHS and the American Academy of Pediatrics.</p></section>
""",
        "faqs": [
            ("Is a higher baby percentile better?", "No. A percentile is not a grade. MedlinePlus says a wide range is considered normal, and that some changes on a chart may concern your child's provider more than others. See When to get help at the top of this page. Your pediatrician looks at the number together with how your baby has grown and the rest of the checkup."),
            ("Should every baby be near the 50th percentile?", "No. The 50th is the middle: half of the children the chart is built on weigh more, and half weigh less. It is not a target."),
            ("Does Feed Flow diagnose growth problems?", "No. It keeps your baby's measurements and shows them on growth percentile charts. Your pediatrician is the one to judge how your baby is growing.")
        ],
        "related": [("/growth-development", "Growth tracker"), ("/baby-health", "Baby health records"), ("/resources", "All guides")]
    },
    {
        "slug": "guides/allergen-reaction-diary", "file": "guides/allergen-reaction-diary.html", "active": "resources", "guide": True,
        "title": "Baby Allergen & Reaction Diary: What to Record | Feed Flow",
        "description": "Learn what to record when a baby tries egg, peanut or another allergen and a reaction appears later. Keep useful notes without diagnosing the cause.",
        "eyebrow": "Allergen & reaction guide", "h1": "What should you write down when a reaction appears later?",
        "intro": "Write down the food, when your baby ate it, what you saw, where on the body, and when it started and passed. You can keep that in Feed Flow and show it to your doctor, who can help work out the cause.",
        "image": "/screens/health-allergens-360.webp", "srcset": "/screens/health-allergens-360.webp 1x, /screens/health-allergens-720.webp 2x", "width": 360, "height": 783,
        "alt": "The real Feed Flow allergen journey with major allergens and reaction status.", "en_only": {"date": "2026-12-31", "faqs": [], "citations": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC5226648/", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Anaphylaxis.aspx", "https://www.nhs.uk/conditions/food-allergy/", "https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/"], "image": "/screens/guides/allergens-360.webp", "srcset": "/screens/guides/allergens-360.webp 1x, /screens/guides/allergens-720.webp 2x", "alt": "Feed Flow’s allergen list, with the foods tried, their first dates, and a Log reaction button."},
        "body": """
<section id="record"><h2>Write down the food while you remember it</h2><p>Your baby comes first, and the notes can wait. <a href="#when-to-get-help">See When to get help</a>.</p><ul><li>The food, and which meal it was part of.</li><li>The date and time it was offered.</li><li>Anything else your baby ate at that meal, or anything unusual about the day.</li></ul></section>
<section id="later"><h2>Write down the reaction when you see it</h2><p>Get help first if your baby needs it. <a href="#when-to-get-help">See When to get help</a>. When your baby is being looked after, write down what you saw and when.</p><figure class="shot guide-shot"><img src="/screens/guides/allergens-360.webp" srcset="/screens/guides/allergens-360.webp 1x, /screens/guides/allergens-720.webp 2x" width="360" height="783" loading="lazy" decoding="async" alt="Feed Flow’s allergen list, with the foods tried, their first dates, and a Log reaction button."></figure><p>If you notice something the next morning, record it then rather than placing it at yesterday's meal. Feed Flow keeps yesterday's egg at its own time and today's reaction at its own, and you can link the reaction to the food.</p><div class="data-example" style="display:flow-root"><span class="example-label">Example timeline</span><div class="health-timeline"><div class="health-event"><time>Yesterday, 12:10 PM</time><strong>Egg with lunch</strong><p>First time.</p></div><div class="health-event"><time>Today, 8:40 AM</time><strong>Reaction</strong><p>Small red patches on both cheeks.</p></div></div></div><p>Add a photo if you can. Note if your baby was sick or had any medicine that day.</p><p>Logging a food and a reaction is free. The list of allergens tried, with first dates and tastings, is part of Premium.</p></section>
<section id="cause"><h2>After is not the same as because of</h2><p>After egg is not the same as because of egg. Your notes alone cannot show whether the food caused the reaction. Your baby's doctor can help work that out. <a href="#when-to-get-help">See When to get help</a>.</p><p>Feed Flow does not diagnose allergies, predict reactions or tell you to reintroduce a food. Those are questions for your baby's doctor, who can look at your child and the whole history.</p></section>
<section id="professional"><h2>Bring your notes to the appointment</h2><p>Bring the foods and reactions, with their dates, to your pediatrician, allergist or dietitian. Bring a list of any medicines your baby takes too.</p><p>For clinical background, the NIAID panel has published <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5226648/" target="_blank" rel="noopener">guidelines on preventing peanut allergy</a>. If your baby has severe eczema, an egg allergy or both, talk to your doctor before the first peanut. The panel says an allergy test should be strongly considered first. If your baby has already reacted to a food, ask your doctor before you offer it again. Our guide to <a href="/guides/introducing-allergens">introducing allergens</a> covers when and how the sources say to start.</p></section>
<section id="sources"><h2>Sources</h2><ul><li>NIAID-sponsored expert panel (NIH): <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5226648/" target="_blank" rel="noopener">Addendum guidelines for the prevention of peanut allergy in the United States</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx" target="_blank" rel="noopener">When Your Child Needs Emergency Medical Services</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Anaphylaxis.aspx" target="_blank" rel="noopener">Anaphylaxis in Infants &amp; Children: Responding to Severe Allergic Reactions</a></li><li>NHS: <a href="https://www.nhs.uk/conditions/food-allergy/" target="_blank" rel="noopener">Food allergy</a></li><li>NHS: <a href="https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/" target="_blank" rel="noopener">When to get urgent medical help for babies and children under 5</a></li></ul><p>Checked on December 31, 2026.</p></section>
""",
        "faqs": [
            ("Can I add a reaction the day after logging a food?", "Yes. Keep the food at its original time and add the reaction note at the later time you observed it."),
            ("Does a reaction note prove an allergy?", "No. It records an observation, not a diagnosis. A health professional needs to assess the history and symptoms.")
        ],
        "related": [("/solids-allergens", "Solid foods & allergen tracker"), ("/baby-health", "Baby health tracker"), ("/resources", "All guides")]
    },
    {
        "slug": "guides/vitamin-d-for-babies", "file": "guides/vitamin-d-for-babies.html", "tiers": "Download Feed Flow and start logging today. Logging feeds, sleep and diapers is free.", "active": "resources", "guide": True,
        "title": "Does My Baby Need Vitamin D Drops? | Feed Flow",
        "description": "Many babies do. What the health sources say about vitamin D for breastfed and formula-fed babies, and how to keep drops and formula in one record.",
        "eyebrow": "Vitamin D tracking guide", "h1": "Does my baby need vitamin D drops?",
        "intro": "Many babies do. In the US, the American Academy of Pediatrics (AAP) recommends a vitamin D supplement for all infants, unless they drink more than 27 ounces a day of formula with vitamin D added. Your pediatrician can tell you what fits your baby.",
        "image": "/screens/formula/04-home-360.webp", "srcset": "/screens/formula/04-home-360.webp 1x, /screens/formula/04-home-720.webp 2x", "width": 360, "height": 780,
        "alt": "Feed Flow's Home screen: last and next meal, the milk total so far, and formula bottles, a diaper and a nap in one timeline, with the log button at the bottom.",
        "body": """
<section id="varies"><h2>Why there is no single answer for every baby</h2><p>The advice depends on what your baby drinks. Formula already has vitamin D added, so how much formula your baby drinks makes a difference.</p><p>For the AAP page on <a href="https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/Vitamin-Iron-Supplements.aspx" target="_blank" rel="noopener">vitamin and iron supplements</a>, the line is more than 27 ounces of formula a day.</p><p>The US Centers for Disease Control and Prevention (CDC) page on <a href="https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html" target="_blank" rel="noopener">vitamin D</a> says babies need a supplement every day, beginning shortly after birth, if they are fed only breast milk or both breast milk and formula. For babies who get only formula, the CDC says a supplement is not needed if they drink 32 ounces or more a day. If they drink less than that, they need extra vitamin D, says its page on <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/how-much-and-how-often.html" target="_blank" rel="noopener">how much and how often to feed formula</a>. The two US figures differ, so ask your pediatrician which one to use.</p><p>In the UK, the National Health Service (NHS) says breastfed babies should have a daily vitamin D supplement from birth, and babies who drink more than about 17 ounces of formula a day should not be given one, because formula already has vitamin D added. See its <a href="https://www.nhs.uk/baby/weaning-and-feeding/vitamins-for-children/" target="_blank" rel="noopener">vitamins for children page</a>.</p></section>
<section id="track"><h2>What Feed Flow can keep track of</h2><figure class="shot guide-shot" style="float:none;width:min(100%,360px);margin:14px 0 18px"><img src="/screens/how/vitamin-d-card-450.webp" srcset="/screens/how/vitamin-d-card-450.webp 1x, /screens/how/vitamin-d-card-900.webp 2x" width="450" height="92" loading="lazy" decoding="async" alt="Feed Flow’s vitamin D card with a check mark, given today at 3:02 PM."></figure><ul><li>The drops, with the time you logged them.</li><li>The vitamin D listed on the formula label.</li><li>How much formula your baby drank.</li><li>A history you can show your pediatrician or pharmacist.</li></ul><p>Today has a vitamin D card that gets a check mark once the drops are logged. Vitamin D tracking also adds up what you logged today and shows it beside the American Academy of Pediatrics' daily reference. Vitamin D tracking comes with Premium. The app only knows what you enter. It cannot check a label for you or tell how much your baby took in. <a href="/vitamin-d-tracker">See the vitamin D tracker</a>.</p></section>
<section id="not-dose"><h2>What Feed Flow deliberately does not do</h2><p>Feed Flow does not recommend a supplement, calculate a dose, look for a deficiency or decide whether your baby needs drops. It also does not check whether two supplements go together.</p><p>Follow the supplement label and your pediatrician's advice. The NHS page on <a href="https://www.nhs.uk/baby/weaning-and-feeding/vitamins-for-children/" target="_blank" rel="noopener">vitamins for children</a> says too much of some vitamins can be harmful. It says to keep to the dose on the label and to be careful not to give 2 supplements at the same time. If you are not sure what a product contains, ask a pharmacist or your pediatrician first.</p></section>
<section id="appointment"><h2>A simple routine for a better appointment</h2><ol><li>Keep the supplement name and the times you give it in the health record.</li><li>Enter the vitamin D exactly as it is printed on the formula label.</li><li>Log the bottles too, so your record shows what a normal day looks like.</li><li>Bring the products or their labels and your Feed Flow history to the appointment.</li></ol><p>Then you have an answer when someone asks, “What does your baby usually get?”</p></section>
<section id="sources"><h2>Sources</h2><ul><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/Vitamin-Iron-Supplements.aspx" target="_blank" rel="noopener">Vitamin and iron supplements</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html" target="_blank" rel="noopener">Vitamin D</a></li><li>NHS: <a href="https://www.nhs.uk/baby/weaning-and-feeding/vitamins-for-children/" target="_blank" rel="noopener">Vitamins for children</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Breast-Feeding+Questions" target="_blank" rel="noopener">Breast-Feeding Questions symptom checker</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions" target="_blank" rel="noopener">Bottle-Feeding (Formula) Questions symptom checker</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx" target="_blank" rel="noopener">When Your Child Needs Emergency Medical Services</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html" target="_blank" rel="noopener">Newborn Breastfeeding Basics</a></li><li>NHS: <a href="https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/" target="_blank" rel="noopener">When to get urgent medical help for babies and children under 5</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/how-much-and-how-often.html" target="_blank" rel="noopener">How Much and How Often to Feed Infant Formula</a></li></ul><p>Checked on December 31, 2026: the pages from the American Academy of Pediatrics and the NHS.</p></section>
""",
        "faqs": [
            ("Does Feed Flow tell me how much vitamin D to give?", "No. With Premium, it records the drops you give and what the formula label says. For how much to give, follow the product label and ask your pediatrician."),
            ("Can formula contribute to the vitamin D record?", "Yes, with Premium. Feed Flow can count the vitamin D on the formula label together with the drops you log."),
            ("Does the advice differ between countries?", "Yes. The NHS in the UK says no supplement above about 17 ounces of formula a day. In the US, the AAP says all infants need one unless they drink more than 27 ounces a day of formula with vitamin D added. The CDC says babies who get only formula do not need one at 32 ounces or more a day, but do if they drink less, and babies who get any breast milk need one every day. Ask your pediatrician which one to use.")
        ],
        "related": [("/baby-health", "Medicine & supplement records"), ("/formula-feeding", "Formula brands & nutrition"), ("/resources", "All guides")], "en_only": {"date": "2026-12-31", "meta": "Feeds, sleep and diapers are free to log · iPhone · Your baby’s log stays in your own iCloud", "image": "/images/guides/vitamin-d-for-babies-1200.webp", "srcset": "/images/guides/vitamin-d-for-babies-1200.webp 1x", "width": 1200, "height": 670, "citations": ["https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/Vitamin-Iron-Supplements.aspx", "https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html", "https://www.nhs.uk/baby/weaning-and-feeding/vitamins-for-children/", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Breast-Feeding+Questions", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx", "https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html", "https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/", "https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/how-much-and-how-often.html"], "related": [("/vitamin-d-tracker", "Vitamin D tracker"), ("/formula-feeding", "Formula brands & nutrition"), ("/resources", "All guides")]}
    },
    {
        "slug": "guides/should-you-use-a-feeding-tracker", "file": "guides/should-you-use-a-feeding-tracker.html", "active": "resources", "guide": True,
        "title": "Should You Use a Baby Feeding Tracker? | Feed Flow",
        "description": "When a baby feeding tracker helps, when it adds pressure, and how to log calmly. From the dad who built Feed Flow, with sources.",
        "eyebrow": "Feeding tracker guide", "h1": "Should you use a baby feeding tracker?",
        "intro": "An honest answer from the dad who built one: sometimes the answer is no. Here is when a tracker earns its place, when it gets in the way, and how to use one without letting the numbers take over.",
        "image": "/screens/formula/04-home-360.webp", "srcset": "/screens/formula/04-home-360.webp 1x, /screens/formula/04-home-720.webp 2x", "width": 360, "height": 780,
        "alt": "Feed Flow's Home screen: last and next meal, the milk total so far, and formula bottles, a diaper and a nap in one timeline, with the log button at the bottom.",
        "body": """
<section id="maybe-not"><h2>If feeding is going well, you may not need one</h2><p>Picture the ideal: breastfeeding works, or the bottles go smoothly, your baby is growing well at checkups, and you feel sure your baby is eating and thriving. In that world, a feeding tracker adds little.</p><p>For most healthy, full-term babies, the American Academy of Pediatrics (AAP) says to go by your baby's hunger cues instead of the clock. That is on its page about <a href="https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/How-Often-and-How-Much-Should-Your-Baby-Eat.aspx" target="_blank" rel="noopener">how often and how much to feed</a>. Diapers and weight checks help show whether your baby is getting enough. The World Health Organization (WHO) page on <a href="https://www.who.int/news-room/fact-sheets/detail/infant-and-young-child-feeding" target="_blank" rel="noopener">feeding babies and young children</a> describes responsive nursing: the child sets how often, at any hour.</p><p>If tracking makes feeds more stressful in your home, you can stop, unless your baby's doctor or nurse asked you to keep a record. In that case, talk with them first.</p><p>Research on feeding apps is still small. In one <a href="https://pubmed.ncbi.nlm.nih.gov/31793799/" target="_blank" rel="noopener">interview study by Dienelt and others</a> with nine Australian mothers, they said tracker apps gave them more control and confidence. They also worried about relying on the app too much and felt overwhelmed by the data. A separate <a href="https://pubmed.ncbi.nlm.nih.gov/37887451/" target="_blank" rel="noopener">study by Cimino and Cerniglia</a> found that mothers who used these apps a little had better interactions with their baby during feeds, and a lower risk of mental health symptoms, than mothers who used them more. It could not show that the apps were the cause.</p></section>
<section id="reality"><h2>But that is not how it looks for many families</h2><p>Real feeding is often messier. Breastfed newborns feed about <a href="https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/how-much-and-how-often.html" target="_blank" rel="noopener">8 to 12 times in 24 hours</a>, and during cluster feeding the US Centers for Disease Control and Prevention (CDC) says it can be as often as every hour. Add sleep deprivation and the days and nights blur together quickly. <a href="#when-to-get-help">See When to get help</a>.</p><ul><li><strong>Mixed feeding is common.</strong> The CDC's <a href="https://www.cdc.gov/breastfeeding-data/about/index.html" target="_blank" rel="noopener">figures</a> show that many breastfed babies also get formula in their first days. Some families nurse, pump and give formula in the same day, and that is hard to keep in your head.</li><li><strong>Bottles run on a clock.</strong> The CDC says prepared formula should be used <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html" target="_blank" rel="noopener">within 2 hours of preparation and within one hour from when feeding begins</a>. The AAP is stricter: on its page about <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions" target="_blank" rel="noopener">formula feeding questions</a>, a prepared bottle is thrown out once it has been at room temperature for over 1 hour. Go by the stricter figure, or ask your baby's doctor. It says freshly pumped breast milk can stay at room temperature, 77°F or colder, <a href="https://www.cdc.gov/breastfeeding/breast-milk-preparation-and-storage/handling-breastmilk.html" target="_blank" rel="noopener">for up to 4 hours</a>, and leftovers should be used within 2 hours after the feed. At night, &ldquo;when did I make this?&rdquo; is a real question.</li><li><strong>More than one person feeds.</strong> When a partner, grandparent or sitter takes a turn, &ldquo;when did she last eat?&rdquo; needs an answer nobody has to remember.</li><li><strong>Sometimes someone asks for a record.</strong> A pediatrician, nurse or lactation consultant may want to know what a normal day looks like.</li></ul><p>This is where a feeding tracker can earn its place: not as a judge of how feeding should look, but as a memory for tired parents.</p></section>
<section id="our-story"><h2>Where I come from</h2><p>I am Robin, a dad of two in Norway, and I built Feed Flow. When our first daughter arrived we had trouble with breastfeeding, and everything turned into a confusing mix of nursing, pumping and formula. Some days we made 14 bottles, some barely touched, some half drunk, and we poured a lot of formula down the drain because we could not see the pattern. We wrote feeds on paper and in our phones because, as new and insecure parents, we just wanted to know what was normal and whether she was getting enough.</p><p>Feed Flow started as a simple way to stop giving a bottle that had been out too long, and to know when the bottle was made. It grew into one view of every kind of feed, tested every day on our own children. I will say honestly what I told a feeding specialist who disagreed with tracking: obsessing over numbers is not good for anyone. The goal was never more numbers. It was an app that helps you instead of becoming one more chore: calm, useful and even a little playful. That is still how we build Feed Flow, as parents who struggled with feeding ourselves.</p></section>
<section id="track-calmly"><h2>If you do track, track in a way that keeps you calm</h2><ul><li><strong>Log less, not more.</strong> Record what helps you, skip what does not. A missed entry is not a failure.</li><li><strong>Let the app do the arithmetic.</strong> Totals, averages and timings should not be your job in the night.</li><li><strong>Watch your baby, not the screen.</strong> The record is a memory aid. For most healthy, full-term babies, hunger and fullness cues come first. If your baby was born early or has a medical condition, follow the feeding plan from your baby's doctor.</li><li><strong>Do not wait for a pattern when something changes.</strong> <a href="#when-to-get-help">See When to get help</a>. For formula-fed babies, the AAP page on <a href="https://www.healthychildren.org/English/ages-stages/baby/formula-feeding/Pages/Amount-and-Schedule-of-Formula-Feedings.aspx" target="_blank" rel="noopener">formula amounts</a> gives an average of about 2½ oz a day for each pound of body weight, and usually no more than about 32 oz in 24 hours. Your pediatrician can tell you what fits your baby.</li><li><strong>Keep what helps, drop what does not.</strong> Some parents stop logging bottles once things settle. Others keep going through the move to solid foods, because seeing feeding, growth, development and allergen introductions in one place is genuinely useful. You never owe the app an entry. If your baby's doctor or nurse asked you to keep a record, talk with them before you stop or skip entries.</li></ul></section>
<section id="how-feed-flow-helps"><h2>How Feed Flow tries to help without adding pressure</h2><p>Feed Flow is built so there is less to think about.</p><ul><li><strong>One timeline for the day.</strong> Nursing, bottles and solids sit in one list, with one milk total for nursing and bottles. Pumping sessions and water are in the list too, and they are not counted as feeds.</li><li><strong>No mental math.</strong> You slide a picture of the bottle to show what was drunk and read what is left. Once you have logged at least five bottles on at least three days, the amounts you usually pour become one-tap buttons, so you prepare closer to what your baby takes and waste less.</li><li><strong>A bottle countdown on your Lock Screen.</strong> It starts when you start the bottle in the app, so start it as you make it. It runs one hour for formula and two hours for pumped milk by default, and the CDC times above stay the limits to know. You can adjust it to your label and local guidance. It is a reminder. It cannot tell you whether the milk is still good.</li><li><strong>FlowCast next-feed predictions.</strong> After about four days of logged feeds, FlowCast learns your baby's own rhythm and shows a likely window for the next feed. The time of the next feed is free on the Today screen when you log bottles. Showing it beside your baby's picture on Home, and the rest of the day ahead, are part of Premium. If you only nurse, the FlowCast card is part of Premium too. Babies change, so it is a guide, never a schedule.</li><li><strong>Vitamin D, added up for you.</strong> Vitamin D tracking comes with Premium. The app counts the vitamin D in the formula your baby drank, from the label, plus any drops you log. The CDC page on <a href="https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html" target="_blank" rel="noopener">vitamin D</a> says babies who get only breast milk, or both breast milk and formula, need a supplement of 400 IU of vitamin D every day from shortly after birth. Babies who get only formula do not need it at 32 oz or more a day. If they drink less than that, they need extra vitamin D, says the CDC page on <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/how-much-and-how-often.html" target="_blank" rel="noopener">how much and how often to feed formula</a>. Ask your baby's doctor or nurse if you have questions.</li><li><strong>Growth percentile charts.</strong> Weight, length and head circumference are shown on percentile charts whose curves come from the WHO <a href="https://www.who.int/tools/child-growth-standards/standards" target="_blank" rel="noopener">Child Growth Standards</a>, as context, never as a grade. You can log all three for free. The weight curve is free, and the length and head curves come with Premium.</li><li><strong>Health in the same story.</strong> Log reactions, sick days, medicines and the nine <a href="https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/food-allergies" target="_blank" rel="noopener">major food allergens</a> named by the US Food and Drug Administration (FDA) as your baby moves to solids, and keep track of which formula you use and how the feeds go.</li><li><strong>A report when someone asks.</strong> Share a clear PDF with your partner or pediatrician instead of piecing a week together from memory. The report is part of Premium.</li></ul></section>
<section id="what-we-dont-do"><h2>What Feed Flow does not do</h2><p>It does not diagnose, set targets, tell you how much your baby should drink or grade a feed. It has no ads and does not recommend a formula. The shared log lives on your phones and in the iCloud of the person who added the baby, not on our servers, and we have no access to it.</p><p>Do not wait for an app to tell you something is wrong. <a href="#when-to-get-help">See When to get help</a>.</p><p>For help with nursing itself, a lactation consultant can work with you alongside your pediatrician.</p></section>
<section id="quick-test"><h2>A quick test: would a tracker help you right now?</h2><ol><li>Are you losing track of when your baby last fed, or which side, or which bottle?</li><li>Is more than one person feeding your baby?</li><li>Are bottles going down the drain because you are not sure how long they have been out?</li><li>Has a professional asked you to keep a record?</li><li>Does logging make you calmer?</li></ol><p>If you said yes to any of the first four, a tracker can take real load off your day. If your answer to the last one is no, and no professional has asked you to keep a record, you can put the app away. If one has, talk with them before you stop. For most healthy, full-term babies, the AAP says to go by hunger cues. A newborn may still need waking for feeds, and a baby born early or with a medical condition may need scheduled feeds.</p></section>
<section id="sources"><h2>Sources</h2><ul><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/How-Often-and-How-Much-Should-Your-Baby-Eat.aspx" target="_blank" rel="noopener">How Often and How Much Should Your Baby Eat?</a></li><li>WHO: <a href="https://www.who.int/news-room/fact-sheets/detail/infant-and-young-child-feeding" target="_blank" rel="noopener">Infant and young child feeding</a></li><li>Dienelt and others, 2020: <a href="https://pubmed.ncbi.nlm.nih.gov/31793799/" target="_blank" rel="noopener">An investigation into the use of infant feeding tracker apps by breastfeeding mothers</a></li><li>Cimino and Cerniglia, 2023: <a href="https://pubmed.ncbi.nlm.nih.gov/37887451/" target="_blank" rel="noopener">Breastfeeding Apps: A Descriptive Report</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/how-much-and-how-often.html" target="_blank" rel="noopener">How Much and How Often to Breastfeed</a></li><li>CDC: <a href="https://www.cdc.gov/breastfeeding-data/about/index.html" target="_blank" rel="noopener">Breastfeeding data</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html" target="_blank" rel="noopener">Infant Formula Preparation and Storage</a></li><li>CDC: <a href="https://www.cdc.gov/breastfeeding/breast-milk-preparation-and-storage/handling-breastmilk.html" target="_blank" rel="noopener">Breast Milk Storage and Preparation</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/ages-stages/prenatal/delivery-beyond/Pages/Bringing-Baby-Home.aspx" target="_blank" rel="noopener">Your Newborn's First Week: How to Prepare &amp; What to Expect</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html" target="_blank" rel="noopener">Vitamin D</a></li><li>US Food and Drug Administration: <a href="https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/food-allergies" target="_blank" rel="noopener">Food Allergies</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html" target="_blank" rel="noopener">Newborn Breastfeeding Basics</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/dehydration.aspx" target="_blank" rel="noopener">Signs of Dehydration in Infants &amp; Children</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx" target="_blank" rel="noopener">When Your Child Needs Emergency Medical Services</a></li><li>WHO: <a href="https://www.who.int/tools/child-growth-standards/standards" target="_blank" rel="noopener">Child Growth Standards</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/ages-stages/baby/formula-feeding/Pages/Amount-and-Schedule-of-Formula-Feedings.aspx" target="_blank" rel="noopener">Amount and Schedule of Baby Formula Feedings</a></li><li>NHS: <a href="https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/" target="_blank" rel="noopener">When to get urgent medical help for babies and children under 5</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Breast-Feeding+Questions" target="_blank" rel="noopener">Breast-Feeding Questions symptom checker</a></li><li>American Academy of Pediatrics, HealthyChildren.org: <a href="https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions" target="_blank" rel="noopener">Bottle-Feeding (Formula) Questions symptom checker</a></li><li>CDC: <a href="https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/how-much-and-how-often.html" target="_blank" rel="noopener">How Much and How Often to Feed Infant Formula</a></li></ul><p>Checked on December 31, 2026: the pages from the American Academy of Pediatrics, the WHO, the FDA and the NHS.</p></section>
""",
        "faqs": [
            ("Do I need a baby feeding tracker?", "Not necessarily. If feeding is going well, your baby is growing and you feel confident reading their cues, you may not need one. A tracker helps most with mixed feeding, many caregivers, bottle timing or when a professional asks for a record."),
            ("Can tracking feeds make anxiety worse?", "Some parents find it stressful. In one small interview study, mothers said tracker apps gave them confidence, and also that the data could overwhelm them. Another study found a higher risk of mental health symptoms in mothers who used breastfeeding apps more than in mothers who used them a little. It could not show that the apps were the cause. If logging raises your stress, you can stop, unless your baby's doctor or nurse asked you to keep a record. Then talk with them first."),
            ("How often do newborns feed?", "The CDC says breastfed babies feed about 8 to 12 times in 24 hours, sometimes as often as every hour during cluster feeding. It also says babies need to eat every 2 to 4 hours at first, so you may need to wake a sleepy newborn. Follow your baby's cues and your health professional's advice."),
            ("Is a feeding tracker useful after the newborn stage?", "It can be. When solids start, you can keep feeds, growth and new foods in one place. If you no longer need it, you can stop, unless your baby's doctor or nurse asked you to keep a record. Then talk with them first."),
            ("Does Feed Flow advertise formula?", "No. There are no ads, and no formula brand pays to be in the app. Formula products appear only so parents can record what they use, and the app does not recommend one over another.")
        ],
        "related": [("/breastfeeding-pumping", "Nursing tracker"), ("/guides/formula-safety", "Formula preparation & storage"), ("/flowcast", "FlowCast predictions")], "en_only": {"date": "2026-12-31", "citations": ["https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/How-Often-and-How-Much-Should-Your-Baby-Eat.aspx", "https://www.who.int/news-room/fact-sheets/detail/infant-and-young-child-feeding", "https://pubmed.ncbi.nlm.nih.gov/31793799/", "https://pubmed.ncbi.nlm.nih.gov/37887451/", "https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/how-much-and-how-often.html", "https://www.cdc.gov/breastfeeding-data/about/index.html", "https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html", "https://www.cdc.gov/breastfeeding/breast-milk-preparation-and-storage/handling-breastmilk.html", "https://www.healthychildren.org/English/ages-stages/prenatal/delivery-beyond/Pages/Bringing-Baby-Home.aspx", "https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html", "https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/food-allergies", "https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/dehydration.aspx", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx", "https://www.who.int/tools/child-growth-standards/standards", "https://www.healthychildren.org/English/ages-stages/baby/formula-feeding/Pages/Amount-and-Schedule-of-Formula-Feedings.aspx", "https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Breast-Feeding+Questions", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions", "https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/how-much-and-how-often.html"], "image": "/screens/site/combo-week-360.webp", "srcset": "/screens/site/combo-week-360.webp 1x, /screens/site/combo-week-720.webp 2x", "height": 783, "alt": "Feed Flow’s Insights for Maya: a week of feeds, with nursing, formula, pumped milk and meals each in its own color.", "related": [("/combo-feeding", "Combo feeding"), ("/guides/formula-safety", "Formula preparation & storage"), ("/flowcast", "FlowCast predictions")]}
    }
]


L = {
    "en": {"skip": "Skip to content", "download": "Download on the App Store", "download_sm": "Download", "meta": "Feeds, sleep and diapers are free to log · iPhone · Your baby’s log stays in your own iCloud", "faq": "Common questions", "explore": "Explore", "aside1": "Keep the whole picture", "aside1p": "Feeding, sleep, diapers, growth and health stay together in Feed Flow.", "aside2": "A record, not medical advice", "aside2p": "Feed Flow does not diagnose conditions, recommend medicine doses or replace your pediatrician, nurse or lactation consultant.", "more": "Continue exploring", "lead": "One calm record for feeding, sleep, diapers, growth and health.", "tiers": "Download Feed Flow and start logging today. Logging feeds, sleep and diapers is free.", "locale": "en_US", "menu": "Open menu", "home": "Feed Flow home"},
    "nb": {"skip": "Gå til innholdet", "download": "Last ned i App Store", "download_sm": "Last ned", "meta": "Gratis å logge · iPhone · Dataene ligger i din egen iCloud", "faq": "Vanlige spørsmål", "explore": "Se mer", "aside1": "Alt på ett sted", "aside1p": "Mating, vekst og helse samlet i én rolig app, helt på norsk.", "aside2": "En logg, ikke medisinske råd", "aside2p": "Feed Flow stiller ingen diagnoser, anbefaler ikke doser og erstatter ikke helsestasjonen, jordmor eller legen.", "more": "Les mer", "lead": "Én rolig logg for mating, vekst og helse.", "tiers": "Last ned Feed Flow og begynn å logge i dag. Det er gratis å logge.", "locale": "nb_NO", "menu": "Åpne menyen", "home": "Feed Flow forsiden"},
    "sv": {"skip": "Till innehållet", "download": "Hämta i App Store", "download_sm": "Hämta", "meta": "Gratis att logga · iPhone · Datan ligger i ditt eget iCloud", "faq": "Vanliga frågor", "explore": "Läs mer", "aside1": "Allt på ett ställe", "aside1p": "Matning, tillväxt och hälsa samlat i en lugn app, helt på svenska.", "aside2": "En logg, inte medicinska råd", "aside2p": "Feed Flow ställer inga diagnoser, rekommenderar inga doser och ersätter inte BVC, barnmorskan eller läkaren.", "more": "Läs vidare", "lead": "En lugn logg för matning, tillväxt och hälsa.", "tiers": "Hämta Feed Flow och börja logga i dag. Det är gratis att logga.", "locale": "sv_SE", "menu": "Öppna menyn", "home": "Feed Flow startsida"},
}
NAV = {
    "sv": [("feeding", "/sv#matning", "Matning"), ("countdown", "/sv#nedrakning", "Nedräkning"), ("print", "/sv#utskrift", "Utskrift"), ("faq", "/sv#faq", "Frågor"), ("nb", "/no", "Norsk"), ("en", "/", "English")],
}


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="/assets/icons.svg#{name}"/></svg>'


def wordmark():
    return f'<a href="/" class="wordmark" aria-label="Feed Flow"><span>Feed</span><span class="flow">Flow</span><span class="bottle" aria-hidden="true"><svg><use href="/assets/icons.svg#bottle"/></svg></span></a>'


# English header. The desktop bar stays short; the hamburger menu is the one complete, grouped list.
# Every English page (generated or hand-edited, see sync_static_pages) gets this same header from here.
DESKTOP_NAV = [("feeding", "/formula-feeding", "Bottles"), ("sleep", "/sleep-tracker", "Sleep"), ("diapers", "/diaper-tracker", "Diapers"), ("growth", "/growth-development", "Growth"), ("health", "/baby-health", "Health"), ("resources", "/resources", "Guides"), ("ambassador", "/ambassador", "Ambassadors")]
MENU_GROUPS = [
    ("Feeding", [("/formula-feeding", "Formula feeding"), ("/nursing-tracker", "Nursing tracker"), ("/pumping-tracker", "Pumping tracker"), ("/solids-allergens", "Solids & allergens"), ("/combo-feeding", "Combo feeding"), ("/bottle-countdown", "Bottle countdown"), ("/tools/milk-timer", "Milk timer"), ("/flowcast", "FlowCast")]),
    ("Sleep & diapers", [("/sleep-tracker", "Sleep tracker"), ("/diaper-tracker", "Diaper tracker"), ("/newborn-tracker", "Newborn tracker")]),
    ("Growth & health", [("/growth-development", "Growth & development"), ("/baby-health", "Baby health"), ("/vitamin-d-tracker", "Vitamin D tracker"), ("/baby-report", "Baby Reports"), ("/share-feeding-log", "Shared baby log")]),
    ("Guides", [("/resources", "All guides"), ("/compare", "Compare apps"), ("/printable-feeding-log", "Printable feeding log"), ("/free-baby-feeding-tracker", "Free tracker")]),
    ("About & support", [("/questions", "Questions & answers"), ("/roadmap", "What the app does"), ("/for-professionals", "For professionals"), ("/professional-collaborations", "Professional collaborations"), ("/support", "Support"), ("/help/sharing-sync", "Sync help"), ("/ambassador", "Ambassadors"), ("/mom-creator-affiliate-program", "Earn as a creator"), ("/privacy", "Privacy"), ("/terms", "Terms")]),
]


# Norwegian variant of the same header: same links, Norwegian labels, one quiet line because the sub-pages are English.
NB_NOTE = "Undersidene er foreløpig på engelsk."
DESKTOP_NAV_NB = [("feeding", "/formula-feeding", "Mating"), ("growth", "/growth-development", "Vekst"), ("health", "/baby-health", "Helse"), ("resources", "/resources", "Guider"), ("ambassador", "/ambassador", "Ambassadører")]
MENU_GROUPS_NB = [
    ("Mating", [("/no/matingslogg", "Matingslogg for amming og flaske"), ("/formula-feeding", "Flaske og morsmelkerstatning"), ("/breastfeeding-pumping", "Amming og pumping"), ("/solids-allergens", "Fast føde og allergener"), ("/combo-feeding", "Delamming"), ("/bottle-countdown", "Nedtelling for flasken"), ("/flowcast", "FlowCast")]),
    ("Vekst og helse", [("/growth-development", "Vekst og utvikling"), ("/baby-health", "Babyens helse"), ("/vitamin-d-tracker", "D-vitamin"), ("/baby-report", "Babyrapport"), ("/share-feeding-log", "Delt matingslogg")]),
    ("Guider", [("/resources", "Alle guider"), ("/compare", "Sammenlign apper"), ("/printable-feeding-log", "Matingslogg til utskrift"), ("/free-baby-feeding-tracker", "Gratis matingslogg")]),
    ("Om oss og hjelp", [("/questions", "Vanlige spørsmål"), ("/support", "Hjelp"), ("/no/hjelp/deling-synkronisering", "Hjelp med synkronisering"), ("/ambassador", "Ambassadører"), ("/mom-creator-affiliate-program", "Tjen som skaper"), ("/privacy", "Personvern"), ("/terms", "Vilkår")]),
]


def header(active, lang="en", en_twin="/"):
    t = L[lang]
    conf = CONFIG.get(lang)  # languages built by the translation engine (scripts/lang_config.py)
    nb = lang == "nb" and not conf  # legacy Norwegian header only while Norwegian has no engine config
    store = APP_STORE if lang == "en" else APP_STORE.replace("ct=website_content", f"ct=website_{lang}")
    items = DESKTOP_NAV_NB if nb else [(k, u.replace("{en}", en_twin), l) for k, u, l in conf["nav"]] if conf else [(k, en_twin if k == "en" else u, l) for k, u, l in NAV[lang]] if lang in NAV else DESKTOP_NAV
    desktop = "".join(f'<a href="{url}"{(" aria-current=\"page\"" if key == active else "")}>{label}</a>' for key, url, label in items)
    if lang in NAV and not nb and not conf:
        mobile = "".join(f'<a href="{url}">{label}<span aria-hidden="true">→</span></a>' for _, url, label in items)
    else:
        menu_groups = MENU_GROUPS_NB if nb else [(title, [(u.replace("{en}", en_twin), l) for u, l in links]) for title, links in conf["menu_groups"]] if conf else MENU_GROUPS
        groups = "".join(f'<div class="menu-group"><p class="menu-h">{title}</p>' + "".join(f'<a href="{url}">{label.replace("&", "&amp;")}</a>' for url, label in links) + "</div>" for title, links in menu_groups)
        note = f'<p class="menu-note">{NB_NOTE}</p>' if nb else ""
        mobile = f'<div class="menu-groups">{groups}</div>{note}'
    if lang == "nb":
        store_header, store_menu = (APP_STORE.replace("ct=website_content", f"ct=website_no_{slot}") for slot in ("header", "mobile_menu"))
    else:
        store_header, store_menu = store.replace("website_content", "website_header"), store.replace("website_content", "website_mobile_menu")
    nav_label, mobile_label, theme_label = ("Hovednavigasjon", "Mobilmeny", "Bruk mørkt tema") if nb else conf["aria"] if conf else (t["nav_label"], t["mobile_label"], t["theme_dark"]) if "theme_dark" in t else ("Primary navigation", "Mobile navigation", "Use dark theme")
    # site.js flips the theme and menu labels on a tap; these attributes give it the page's own language.
    switch_labels = f' data-label-dark="{t["theme_dark"]}" data-label-light="{t["theme_light"]}"' if "theme_dark" in t else ""
    menu_labels = f' data-label-open="{t["menu"]}" data-label-close="{t["menu_close"]}"' if "menu_close" in t else ""
    return f'''<header class="nav"><div class="wrap nav-inner">{wordmark()}<nav class="desktop-nav" aria-label="{nav_label}">{desktop}</nav><div class="nav-right"><button class="theme-toggle" id="themeToggle" type="button" aria-label="{theme_label}"{switch_labels}>{icon('sun','sun')}{icon('moon','moon')}</button><a href="{store_header}" class="btn btn-primary btn-sm nav-download">{icon('apple','apple')}{t['download_sm']}</a><button class="menu-toggle" id="menuToggle" type="button" aria-label="{t['menu']}"{menu_labels} aria-expanded="false" aria-controls="mobileNav">{icon('menu')}</button></div></div><nav class="mobile-nav" id="mobileNav" aria-label="{mobile_label}" hidden>{mobile}<a class="menu-download" href="{store_menu}">{t['download']}<span aria-hidden="true">→</span></a></nav></header>'''


FT_HEADINGS = {"product": "Product", "learn": "Learn", "company": "Feed Flow", "languages": "Languages"}
# Where a translation already existed on the old language footers it is kept; everything else stays English.
FT_NORDIC = {
    "sv": {"privacy": "Integritet (engelska)", "terms": "Villkor (engelska)", "pdf": ("/printables/feeding-log-sv-a4.pdf", "Matningslogg (PDF)"), "blurb": "Feed Flow! är den kompletta bebisappen för iPhone, byggd i Norge av Zeolite. Matning, tillväxt och hälsa i en lugn app med integriteten först."},
}


# Norwegian footer: same links as the English one, labels from scripts/no-home-strings.json (kept in step by hand).
FT_NB_HEADINGS = {"product": "Produkt", "learn": "Lær mer", "company": "Feed Flow", "languages": "Språk"}
FT_NB_LABELS = {"Formula feeding": "Flaske og morsmelkerstatning", "Breast &amp; pumping": "Amming og pumping", "Solids &amp; allergens": "Fast føde og allergener", "Growth &amp; development": "Vekst og utvikling", "Baby health": "Babyens helse", "Baby Reports": "Babyrapport", "Shared feeding log": "Delt matingslogg", "Guides": "Guider", "Vitamin D tracker": "D-vitamin", "Bottle countdown": "Nedtelling for flasken", "Combo feeding": "Delamming", "Printable feeding log": "Matingslogg til utskrift", "Compare apps": "Sammenlign apper", "Free tracker": "Gratis matingslogg", "FAQ": "Vanlige spørsmål", "Support": "Hjelp", "Ambassadors": "Ambassadører", "Earn as a creator": "Tjen som skaper", "Leave a review": "Skriv en anmeldelse", "Privacy": "Personvern", "Terms": "Vilkår"}
# French footer (fr.html and the /fr/ pages): French labels, one quiet line because most links lead to English pages.
FT_FR_HEADINGS = {"product": "Produit", "learn": "En savoir plus", "company": "Feed Flow", "languages": "Langues"}
FT_FR_LABELS = {"Formula feeding": "Lait infantile et biberons", "Breast &amp; pumping": "Allaitement et tire-lait", "Solids &amp; allergens": "Diversification et allergènes", "Growth &amp; development": "Croissance et développement", "Baby health": "Santé de bébé", "Baby Reports": "Rapport bébé", "Shared feeding log": "Suivi partagé", "Guides": "Guides", "Vitamin D tracker": "Vitamine D", "Bottle countdown": "Compte à rebours du biberon", "Combo feeding": "Allaitement mixte", "Printable feeding log": "Fiche de suivi à imprimer", "Compare apps": "Comparer les applis", "Free tracker": "Suivi gratuit", "FAQ": "Questions fréquentes", "Support": "Aide", "Ambassadors": "Ambassadeurs", "Earn as a creator": "Créateurs de contenu", "Leave a review": "Laisser un avis"}
FT_FR_NOTE = "Sauf mention contraire, les autres pages du site sont pour l'instant en anglais."
FT_FR_CALC = ("/fr/outils/calculateur-de-percentiles-bebe", "Calculateur de percentiles")
FT_NB_BLURB = "Feed Flow! er den komplette babyappen for iPhone, laget i Norge av Zeolite. Mating, vekst og helse i én rolig app som tar personvern på alvor."


def footer(lang="en", twins=None):
    """The one footer: four labelled columns, used on every page (generated pages, index and the four legacy pages)."""
    social = [("linkedin", "https://www.linkedin.com/company/feedflow-babyfeedingapp/", "LinkedIn", "Feed Flow on LinkedIn"), ("instagram", "https://www.instagram.com/feedflow_babyfeedingapp", "Instagram", "Feed Flow on Instagram"), ("tiktok", "https://www.tiktok.com/@feedflow_babyfeedingapp", "TikTok", "Feed Flow on TikTok"), ("youtube", "https://www.youtube.com/@FeedFlow-BabyFeedingApp", "YouTube", "Feed Flow on YouTube"), ("facebook", "https://www.facebook.com/feedflowapp", "Facebook", "Feed Flow on Facebook"), ("reddit", "https://www.reddit.com/r/FeedFlowParents/", "Reddit", "Feed Flow Parents on Reddit")]
    icons = "".join(f'<a class="social-link" href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{label}" title="{name}">{icon(key)}</a>' for key, url, name, label in social)
    blurb = "Feed Flow! is the baby tracker for iPhone, built in Norway by Zeolite. Feeding, sleep, diapers, growth and health in one calm, privacy-first app."
    privacy, terms, pdf = "Privacy", "Terms", None
    if lang in FT_NORDIC:
        n = FT_NORDIC[lang]
        blurb, privacy, terms, pdf = n["blurb"], n["privacy"], n["terms"], n["pdf"]
    elif "footer_links" in L.get(lang, {}):
        u = L[lang]
        blurb, privacy, terms, pdf = u["blurb"], u["privacy"], u["terms"], (u["footer_links"][1][0], u["footer_links"][1][1])
    learn = [("/resources", "Guides"), ("/vitamin-d-tracker", "Vitamin D tracker"), ("/bottle-countdown", "Bottle countdown"), ("/tools/baby-growth-percentile-calculator", "Growth percentile calculator"), ("/combo-feeding", "Combo feeding"), ("/printable-feeding-log", "Printable feeding log"), ("/compare", "Compare apps"), ("/free-baby-feeding-tracker", "Free tracker")]
    if lang == "nb":
        learn.insert(0, ("/no/matingslogg", "Matingslogg for amming og flaske"))
    if pdf:
        learn.insert(6, pdf)
    conf = CONFIG.get(lang)
    if conf and ENGINE_HAS_GUIDES.get(lang):
        learn.insert(0, ("/" + conf["guides"]["slug"], conf["guides"]["label"]))
    if lang == "fr":
        learn = [FT_FR_CALC if url == "/tools/baby-growth-percentile-calculator" else (url, label) for url, label in learn]
    # English: the nursing and pumping pages. Other languages keep "/breastfeeding-pumping", which their footer_map turns into their own page.
    breast = [("/breastfeeding-pumping", "Breast &amp; pumping")] if conf or lang != "en" else [("/nursing-tracker", "Nursing tracker"), ("/pumping-tracker", "Pumping tracker")]
    columns = [
        ("product", [("/formula-feeding", "Formula feeding")] + breast + [("/solids-allergens", "Solids &amp; allergens"), ("/growth-development", "Growth &amp; development"), ("/baby-health", "Baby health"), ("/sleep-tracker", "Sleep tracker"), ("/diaper-tracker", "Diaper tracker"), ("/flowcast", "FlowCast"), ("/baby-report", "Baby Reports"), ("/share-feeding-log", "Shared feeding log")]),
        ("learn", learn),
        ("company", [("/questions", "Questions &amp; answers"), ("/roadmap", "What's new"), ("/for-professionals", "For professionals"), ("/professional-collaborations", "Professional collaborations"), ("/support", "Support"), ("/ambassador", "Ambassadors"), ("/mom-creator-affiliate-program", "Earn as a creator"), ("https://apps.apple.com/app/id6782075454?action=write-review", "Leave a review"), ("/privacy", privacy), ("/terms", terms)]),
    ]
    if lang != "en":  # /professional-collaborations is English only for now
        columns = [(key, [i for i in items if i[0] != "/professional-collaborations"]) for key, items in columns]
    if lang == "en":  # the newborn page is in the English product column; other languages have their own links to it
        columns[2] = ("company", [(u, "What the app does" if u == "/roadmap" else name) for u, name in columns[2][1]])
        columns[0][1].insert(0, ("/newborn-tracker", "Newborn tracker"))
        columns[0] = (columns[0][0], [(u, "Shared baby log" if u == "/share-feeding-log" else name) for u, name in columns[0][1]])
        at = next(i for i, (u, _) in enumerate(columns[1][1]) if u == "/tools/baby-growth-percentile-calculator") + 1
        columns[1][1].insert(at, ("/tools/milk-timer", "Milk timer"))
    nb = lang == "nb"
    fr = lang == "fr"
    headings = FT_NB_HEADINGS if nb else conf["footer_headings"] if conf else FT_FR_HEADINGS if fr else FT_HEADINGS
    if fr:
        columns = [(key, [(url, FT_FR_LABELS.get(label, label)) for url, label in items]) for key, items in columns]
        icons = icons.replace("aria-label=\"Feed Flow on ", "aria-label=\"Feed Flow sur ").replace("Feed Flow Parents on Reddit", "Feed Flow Parents sur Reddit")
    if conf:
        columns = [(key, [conf["footer_map"].get(url, (url, conf["footer_labels"].get(label, label))) for url, label in items]) for key, items in columns]
        icons = icons.replace("aria-label=\"Feed Flow on ", "aria-label=\"" + conf["footer_social"][1]).replace("Feed Flow Parents on Reddit", conf["footer_social"][2])
    if nb:
        blurb = FT_NB_BLURB
        columns = [(key, [(url, FT_NB_LABELS.get(label, label)) for url, label in items]) for key, items in columns]
        icons = icons.replace("aria-label=\"Feed Flow on ", "aria-label=\"Feed Flow på ").replace("Feed Flow Parents on Reddit", "Feed Flow Parents på Reddit")
    cols = "".join(f'<nav class="ft-col" aria-labelledby="ft-h-{key}"><h2 class="ft-h" id="ft-h-{key}">{headings[key]}</h2><ul>' + "".join(f'<li><a href="{url}">{label}</a></li>' for url, label in items) + '</ul></nav>' for key, items in columns)
    lang_items = "".join(f'<li><a href="{(twins or {}).get(code, path)}" hreflang="{code}" lang="{code}">{name}</a></li>' for path, name, code, _ in LANGS if not (lang == "en" and code == "en"))
    if lang == "en":  # the American and the British page of a pair link to each other; a page without a British twin leads to the British newborn page
        us = (twins or {}).get("en", "/")
        uk = (twins or {}).get("en-GB", "/uk/newborn-tracker")
        lang_items = f'<li><a href="{us}" hreflang="en-US" lang="en-US">English (US)</a></li><li><a href="{uk}" hreflang="en-GB" lang="en-GB">English (UK)</a></li>' + lang_items
    cols += f'<nav class="ft-col" aria-labelledby="ft-h-languages"><h2 class="ft-h" id="ft-h-languages">{headings["languages"]}</h2><ul>{lang_items}</ul></nav>'
    return f'''<footer class="ft" id="support"><div class="wrap"><div class="ft-inner"><div class="ft-left">{wordmark()}<p>{blurb}</p><a class="ft-mail" href="mailto:support@tryfeedflow.app">support@tryfeedflow.app</a><nav class="social-list" aria-label="{"Feed Flow i sosiale medier" if nb else conf["footer_social"][0] if conf else "Feed Flow sur les réseaux sociaux" if fr else "Feed Flow on social media"}">{icons}</nav></div><div class="ft-cols">{cols}</div></div>{f'<p class="ft-note">{NB_NOTE}</p>' if nb else f'<p class="ft-note">{FT_FR_NOTE}</p>' if fr else ""}<div class="ft-bottom">&copy; Feed Flow!</div></div></footer>'''


def _library_pages():
    """The English pages a reader can open: no other language, and no address that only redirects."""
    gone = {line.split()[0].strip("/") for line in (ROOT / "_redirects").read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")}
    titles = {p["slug"]: p["title"] for p in json.loads((ROOT / "content" / "landing-pages.json").read_text(encoding="utf-8"))["pages"]}  # these pages carry their own titles
    return [{**p, "title": titles.get(p["slug"], p["title"])} for p in PAGES if p.get("lang", "en") == "en" and p["slug"] != "resources" and p["slug"] not in gone]


def schema(page):
    url = "https://tryfeedflow.app/" + page["slug"]
    webpage = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": page["title"], "description": page["description"], "dateModified": page.get("date", "2026-11-12"), "image": "https://tryfeedflow.app" + page["image"], "isPartOf": {"@id": "https://tryfeedflow.app/#website"}, "about": {"@id": "https://tryfeedflow.app/#app"}, "inLanguage": page.get("lang", "en")}
    citations = {
        "guides/formula-safety": ["https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html"],
        "printable-feeding-log": ["https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/how-much-and-how-often.html"],
        "guides/who-growth-percentiles": ["https://www.who.int/tools/child-growth-standards/standards"],
        "growth-development": ["https://www.who.int/tools/child-growth-standards/standards"],
        "guides/allergen-reaction-diary": ["https://www.niaid.nih.gov/diseases-conditions/guidelines-clinicians-and-patients-food-allergy"],
        "solids-allergens": ["https://www.niaid.nih.gov/diseases-conditions/guidelines-clinicians-and-patients-food-allergy"],
        "guides/vitamin-d-for-babies": ["https://www.nhs.uk/conditions/baby/weaning-and-feeding/vitamins-for-children/", "https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html"],
        "vitamin-d-tracker": ["https://www.nhs.uk/conditions/baby/weaning-and-feeding/vitamins-for-children/", "https://www.cdc.gov/infant-toddler-nutrition/vitamins-minerals/vitamin-d.html"],
        "guides/should-you-use-a-feeding-tracker": ["https://www.who.int/news-room/fact-sheets/detail/infant-and-young-child-feeding", "https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/How-Often-and-How-Much-Should-Your-Baby-Eat.aspx", "https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/how-much-and-how-often.html", "https://www.cdc.gov/breastfeeding-data/about/index.html", "https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/preparation-and-storage.html", "https://www.cdc.gov/breastfeeding/breast-milk-preparation-and-storage/handling-breastmilk.html", "https://www.who.int/tools/child-growth-standards/standards", "https://pubmed.ncbi.nlm.nih.gov/31793799/", "https://pubmed.ncbi.nlm.nih.gov/37887451/"]
    }
    citations.update(ARTICLE_CITATIONS)
    citations.update(TOOL_CITATIONS)
    if page.get("citations"):
        webpage["citation"] = page["citations"]
    elif page["slug"] in citations:
        webpage["citation"] = citations[page["slug"]]
    elif page.get("lang_page") and page.get("translation_of") in citations:
        webpage["citation"] = citations[page["translation_of"]]  # same sources as the English page unless the translation names its own
    if page.get("guide"):
        webpage["lastReviewed"] = page["date"] if page.get("article") or page.get("tool") or (page.get("lang", "en") == "en" and page.get("date")) else "2026-11-12"
    conf = CONFIG.get(page.get("ui", page.get("lang", "en")))
    if conf and (page.get("guide") or page.get("lang_index")):
        guides_label, guides_url = conf["crumb_guides"], "https://tryfeedflow.app/" + conf["guides"]["slug"]
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Feed Flow", "item": "https://tryfeedflow.app" + conf["home"]}, {"@type": "ListItem", "position": 2, "name": guides_label, "item": guides_url}]
        if page.get("guide"):
            crumbs.append({"@type": "ListItem", "position": 3, "name": page.get("crumb", page["eyebrow"]), "item": url})
        else:
            crumbs = crumbs[:1] + [{"@type": "ListItem", "position": 2, "name": guides_label, "item": url}]
        graph = [webpage, {"@type": "BreadcrumbList", "itemListElement": crumbs}]
    elif page.get("home"):
        graph = [webpage, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Feed Flow", "item": "https://tryfeedflow.app" + page["home"]}, {"@type": "ListItem", "position": 2, "name": page.get("crumb", page["eyebrow"]), "item": url}]}]
    elif page.get("lang_page"):
        conf = CONFIG[page["lang_page"]]
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Feed Flow", "item": "https://tryfeedflow.app" + conf["home"]}]
        if page.get("compare") and page["slug"] != conf["compare_slug"]:
            crumbs.append({"@type": "ListItem", "position": 2, "name": conf["crumb_compare"], "item": "https://tryfeedflow.app/" + conf["compare_slug"]})
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": page.get("crumb", page["eyebrow"]), "item": url})
        graph = [webpage, {"@type": "BreadcrumbList", "itemListElement": crumbs}]
    else:
        graph = [webpage, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Feed Flow", "item": "https://tryfeedflow.app/"}] + ([{"@type": "ListItem", "position": 2, "name": "Guides", "item": "https://tryfeedflow.app/resources"}, {"@type": "ListItem", "position": 3, "name": page.get("crumb", page["eyebrow"]).replace(" guide", ""), "item": url}] if page.get("guide") else [{"@type": "ListItem", "position": 2, "name": "Compare apps", "item": "https://tryfeedflow.app/compare"}, {"@type": "ListItem", "position": 3, "name": page.get("crumb", page["eyebrow"]), "item": url}] if page["slug"].startswith("compare/") else [{"@type": "ListItem", "position": 2, "name": page.get("crumb", page["eyebrow"]), "item": url}])}]
    if page.get("article") or (page["slug"].startswith("guides/") and page.get("lang", "en") == "en"):
        page = {"date": "2026-11-12", **page}
        graph.append({"@type": "Article", "@id": url + "#article", "headline": page["h1"], "description": page["description"], "datePublished": page["date"], "dateModified": page["date"], "image": "https://tryfeedflow.app" + (page.get("hero") or page["image"]), "mainEntityOfPage": {"@id": url + "#page"}, "author": {"@id": "https://tryfeedflow.app/#org"}, "publisher": {"@id": "https://tryfeedflow.app/#org"}, "inLanguage": page.get("lang", "en")})
    if page.get("tool"):
        graph.append({"@type": "WebApplication", "@id": url + "#tool", "name": page["h1"], "url": url, "description": page["description"], "applicationCategory": "HealthApplication", "operatingSystem": "Any", "browserRequirements": page.get("browser_req", "Requires JavaScript"), "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": "https://tryfeedflow.app/#org"}, "inLanguage": page.get("lang", "en")})
    if page["slug"] == "resources":
        graph.append({"@type": "ItemList", "name": "Feed Flow feature and guide library", "itemListElement": [{"@type": "ListItem", "position": index, "name": item["title"].rsplit(" | ", 1)[0], "url": "https://tryfeedflow.app/" + item["slug"]} for index, item in enumerate(_library_pages(), start=1)]})
    schema_faqs = page.get("schema_faqs", page["faqs"])
    if page.get("lang", "en").startswith("en"):  # no answer about a watch app or widgets in the structured data: Feed Flow has neither
        schema_faqs = [(q, a) for q, a in schema_faqs if not re.search(r"Apple Watch|[Ww]idget", q + a)]
    if schema_faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in schema_faqs]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")


# The site chat, on the English questions page: its text tells the reader to ask there. Same two tags as support.html.
CHAT_TAGS = '<link rel="stylesheet" href="/chat.css"><script defer src="/chat.js"></script>'

# English pictures that replace an older frame. The translated pages take their picture and alt text from the page itself, so they keep the old pair until their alt texts are rewritten.
_HOME = {"image": "/screens/site/home-360.webp", "srcset": "/screens/site/home-360.webp 1x, /screens/site/home-720.webp 2x", "width": 360, "height": 783,
         "alt": "Feed Flow's Home screen for Maya, an example baby: the last and next meal, 10.5 oz of milk so far, and pumped milk, a diaper, a pumping session, a nap and lunch in one timeline."}
_FLOWCAST = {"image": "/screens/how/flowcast-360.webp", "srcset": "/screens/how/flowcast-360.webp 1x, /screens/how/flowcast-720.webp 2x", "width": 360, "height": 783,
             "alt": "The FlowCast screen with the next feed at about 5:10 PM and the feeds expected after it."}
EN_PICTURES = {
    "flowcast": _FLOWCAST, "resources": _HOME, "questions": {**_HOME, "related": [("/roadmap", "What Feed Flow does"), ("/for-professionals", "For professionals"), ("/support", "Support")]},
    "combo-feeding": {"image": "/screens/site/combo-week-360.webp", "srcset": "/screens/site/combo-week-360.webp 1x, /screens/site/combo-week-720.webp 2x", "width": 360, "height": 783,
                      "alt": "Feed Flow's Insights for Maya, an example baby: a week of feeds, with nursing, formula, pumped milk and meals each in its own color.",
                      # The old Breastfeeding & pumping address redirects to one of these two; the translated pages still name it in content/i18n.
                      "related": [("/nursing-tracker", "Nursing tracker"), ("/pumping-tracker", "Pumping tracker"), ("/bottle-countdown", "Bottle countdown"), ("/flowcast", "FlowCast next-feed window")]},
    "compare": _HOME, "compare/baby-daybook": _HOME, "compare/baby-tracker-nighp": _HOME, "compare/glow-baby": _HOME, "compare/nara-baby": _HOME, "compare/sprout-baby": _HOME,
    "compare/huckleberry": {"image": "/screens/landing/p4-1690/sleep-02-430.webp", "srcset": "/screens/landing/p4-1690/sleep-02-430.webp 1x, /screens/landing/p4-1690/sleep-02-860.webp 2x", "width": 430, "height": 932, "alt": "The whole night, wakings included. One waking, still one night"},
}
# The English texts were brought in line with each other on this date.
for _slug in ("flowcast", "questions", "combo-feeding", "bottle-countdown", "free-baby-feeding-tracker", "printable-feeding-log", "vitamin-d-tracker", "roadmap", "for-professionals", "breastfeeding-pumping",
              "compare", "compare/huckleberry", "compare/baby-tracker-nighp", "compare/nara-baby", "compare/baby-daybook", "compare/glow-baby", "compare/sprout-baby"):
    EN_PICTURES[_slug] = {**EN_PICTURES.get(_slug, {}), "date": "2026-12-31"}


# Shown at the end of the Sources section of every guide (§584). The wording is approved: change it only with a new approval.
# This is the English; each translation is "guide_ui" in content/i18n/<lang>.json (see guide_ui below).
SOURCES_NOTE = "We name and link to these organizations so you can check the facts yourself. They have not reviewed, approved or endorsed Feed Flow, and we are not connected to them. Links to CDC, HHS or other US government pages do not imply endorsement by CDC, ATSDR, HHS or the United States Government of Feed Flow, our company or our products."

# One block, word for word the same in every guide of a language: our own text, no sign and no figure from a source. Only the linked pages differ. Text and rule: change both only together.
HELP_HEADING = "When to get help"
HELP_TEXT = "This guide is for keeping a record. It cannot tell you whether your baby is well. If you think your baby may be in danger, call 911 (999 in the UK) now. If you are worried about your baby, call your baby's doctor right away; you do not need a reason from a list."
HELP_LINE = "These pages list signs that need help fast:"
HELP_MORE = "More pages from the health sources"
APP_LINE = "Feed Flow is an iPhone app for logging feeds, sleep, diapers and health."
HELP_FIRST = ("ems", "nhsurgent")  # always visible, in this order; the rest is folded, grouped by source
HELP_PAGES = {
    "bloodin": ("American Academy of Pediatrics (AAP)", "blood in stools (symptom checker)", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Stools+-+Blood+In"),
    "bfq": ("American Academy of Pediatrics (AAP)", "breastfeeding questions (symptom checker)", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Breast-Feeding+Questions"),
    "ffq": ("American Academy of Pediatrics (AAP)", "formula feeding questions (symptom checker)", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Bottle-Feeding+%28Formula%29+Questions"),
    "sc": ("American Academy of Pediatrics (AAP)", "reflux and spitting up (symptom checker)", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Reflux+%28Spitting+Up%29"),
    "ems": ("American Academy of Pediatrics (AAP)", "when your child needs emergency medical services", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/When-Your-Child-Needs-Emergency-Medical-Services.aspx"),
    "dehy": ("American Academy of Pediatrics (AAP)", "signs of dehydration", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/dehydration.aspx"),
    "warn": ("American Academy of Pediatrics (AAP)", "signs of breastfeeding problems", "https://www.healthychildren.org/English/ages-stages/baby/breastfeeding/Pages/Warning-Signs-of-Breastfeeding-Problems.aspx"),
    "bringhome": ("American Academy of Pediatrics (AAP)", "your newborn's first week", "https://www.healthychildren.org/English/ages-stages/prenatal/delivery-beyond/Pages/Bringing-Baby-Home.aspx"),
    "poopcol": ("American Academy of Pediatrics (AAP)", "poop colors", "https://www.healthychildren.org/English/ages-stages/baby/Pages/The-Many-Colors-of-Poop.aspx"),
    "firstdays": ("American Academy of Pediatrics (AAP)", "a baby's first days", "https://www.healthychildren.org/English/ages-stages/baby/Pages/Babys-First-Days-Bowel-Movements-and-Urination.aspx"),
    "anaph": ("American Academy of Pediatrics (AAP)", "severe allergic reactions", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Anaphylaxis.aspx"),
    "fever": ("American Academy of Pediatrics (AAP)", "fever and when to call", "https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/When-to-Call-the-Pediatrician.aspx"),
    "vomsc": ("American Academy of Pediatrics (AAP)", "vomiting without diarrhea (symptom checker)", "https://www.healthychildren.org/English/tips-tools/symptom-checker/Pages/symptomviewer.aspx?symptom=Vomiting+Without+Diarrhea"),
    "abdpain": ("American Academy of Pediatrics (AAP)", "abdominal pain in infants", "https://www.healthychildren.org/English/health-issues/conditions/abdominal/Pages/Abdominal-Pains-in-Infants.aspx"),
    "heat": ("American Academy of Pediatrics (AAP)", "extreme heat", "https://www.healthychildren.org/English/safety-prevention/at-home/Pages/Protecting-Children-from-Extreme-Heat-Information-for-Parents.aspx"),
    "choosewater": ("American Academy of Pediatrics (AAP)", "water and hydration", "https://www.healthychildren.org/English/healthy-living/nutrition/Pages/Choose-Water-for-Healthy-Hydration.aspx"),
    "recall": ("American Academy of Pediatrics (AAP)", "recalled formula", "https://www.healthychildren.org/English/tips-tools/ask-the-pediatrician/Pages/What-should-I-know-about-the-infant-formula-recall.aspx"),
    "spitwhy": ("American Academy of Pediatrics (AAP)", "why babies spit up", "https://www.healthychildren.org/English/ages-stages/baby/feeding-nutrition/Pages/Why-Babies-Spit-Up.aspx"),
    "cdcnb": ("CDC", "newborn breastfeeding basics", "https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html"),
    "nhsurgent": ("NHS (UK)", "urgent medical help for babies and children under 5", "https://www.nhs.uk/baby/health/when-to-get-urgent-medical-help-for-babies-and-children-under-5/"),
    "nhsdehy": ("NHS (UK)", "dehydration", "https://www.nhs.uk/conditions/dehydration/"),
    "jaund": ("NHS (UK)", "jaundice in babies", "https://www.nhs.uk/conditions/jaundice-in-babies/"),
    "nhsrefl": ("NHS (UK)", "reflux in babies", "https://www.nhs.uk/conditions/reflux-in-babies/"),
    "nhsall": ("NHS (UK)", "food allergies in babies", "https://www.nhs.uk/baby/weaning-and-feeding/food-allergies-in-babies-and-young-children/"),
    "nhsfa": ("NHS (UK)", "food allergy", "https://www.nhs.uk/conditions/food-allergy/"),
    "mast": ("NHS (UK)", "mastitis", "https://www.nhs.uk/conditions/mastitis/"),
    "npprob": ("NHS (UK)", "common breastfeeding problems", "https://www.nhs.uk/baby/breastfeeding-and-bottle-feeding/breastfeeding-problems/common-problems/"),
    "nhschoke": ("NHS (UK)", "how to stop a child from choking (UK steps)", "https://www.nhs.uk/baby/first-aid-and-safety/first-aid/how-to-stop-a-child-from-choking/"),
}
GUIDE_HELP = {
    "guides/baby-poop-color-chart": "bloodin bfq ems poopcol firstdays cdcnb jaund nhsurgent",
    "guides/baby-spit-up-or-reflux": "sc vomsc ems spitwhy fever nhsrefl nhsurgent",
    "guides/baby-tracking-without-anxiety": "bfq ffq ems cdcnb nhsurgent",
    "guides/breast-milk-storage": "bfq ems cdcnb nhsurgent",
    "guides/cluster-feeding": "bfq ems warn cdcnb nhsurgent",
    "guides/combination-feeding": "bfq ffq ems warn cdcnb jaund nhsurgent",
    "guides/formula-safety": "ffq ems dehy nhsdehy nhsurgent",
    "guides/how-accurate-is-flowcast": "bfq ffq ems cdcnb nhsurgent",
    "guides/how-long-should-a-baby-nurse": "bfq ems warn cdcnb npprob mast nhsurgent",
    "guides/how-many-wet-and-dirty-diapers": "bfq ffq bloodin ems dehy cdcnb nhsdehy jaund nhsurgent",
    "guides/how-much-do-babies-sleep": "bfq ffq ems bringhome nhsurgent",
    "guides/how-much-formula-by-age": "ffq ems dehy nhsdehy nhsurgent",
    "guides/how-often-to-pump": "bfq ems cdcnb mast npprob nhsurgent",
    "guides/introducing-allergens": "ems anaph nhsfa nhsurgent",
    "guides/is-my-baby-eating-enough": "bfq ffq ems warn dehy cdcnb nhsdehy nhsurgent",
    "guides/newborn-feeding-schedule": "bfq ffq ems warn bringhome cdcnb nhsurgent",
    "guides/paced-bottle-feeding": "ffq sc ems nhsurgent",
    "guides/share-baby-log-with-partner": "bfq ffq ems cdcnb nhsurgent",
    "guides/should-you-wake-a-sleeping-baby-to-feed": "bfq ffq ems bringhome cdcnb jaund nhsurgent",
    "guides/starting-solids": "ems anaph nhschoke nhsfa nhsurgent",
    "guides/switching-formula": "ffq bloodin sc vomsc ems abdpain recall anaph nhsfa nhsurgent",
    "guides/water-for-babies": "ffq ems dehy heat choosewater nhsurgent",
    "guides/what-to-bring-to-pediatrician-visit": "bfq ffq bloodin ems fever cdcnb jaund nhsurgent",
    "guides/what-to-track-newborn-first-weeks": "bfq ffq bloodin ems bringhome fever cdcnb jaund nhsurgent",
    "guides/why-track-baby-diapers": "bfq ffq bloodin ems dehy poopcol firstdays cdcnb nhsdehy jaund nhsurgent",
    "guides/why-track-baby-sleep": "bfq ffq ems bringhome nhsurgent",
    "guides/allergen-reaction-diary": "ems anaph nhsfa nhsurgent",
    "guides/should-you-use-a-feeding-tracker": "bfq ffq ems bringhome dehy cdcnb nhsurgent",
    "guides/vitamin-d-for-babies": "bfq ffq ems cdcnb nhsurgent",
    "guides/who-growth-percentiles": "bfq ffq ems cdcnb nhsurgent",
}


# The words around every English guide: the help block, the app line and the sources note. The linked pages (HELP_PAGES urls) and
# which of them a guide shows (GUIDE_HELP) are the same in every language. The emergency number is not: a translated help_text says "your local emergency
# number" and names a country's number only when it was read on that country's official page (TRANSLATING.md).
GUIDE_UI_EN = {"help_heading": HELP_HEADING, "help_text": HELP_TEXT, "help_line": HELP_LINE, "help_more": HELP_MORE, "org_separator": ": ",
               "orgs": {org: org for org, _, _ in HELP_PAGES.values()}, "topics": {key: topic for key, (_, topic, _) in HELP_PAGES.items()},
               "app_line": APP_LINE, "sources_note": SOURCES_NOTE}
_GUIDE_UI = {"en": GUIDE_UI_EN}


def guide_ui(lang):
    """GUIDE_UI_EN in one language, from "guide_ui" in content/i18n/<lang>.json. A string that is not there stops the build: no guide falls back to English."""
    if lang not in _GUIDE_UI:
        ui = {"org_separator": ": ", **_i18n.load(lang).get("guide_ui", {})}
        gaps = [key for key in GUIDE_UI_EN if not ui.get(key)] + [f"{part}: {key}" for part in ("orgs", "topics") for key in GUIDE_UI_EN[part] if not ui.get(part, {}).get(key)]
        if gaps:
            raise SystemExit(f"i18n[{lang}]: guide_ui in content/i18n/{lang}.json lacks {gaps}")
        _GUIDE_UI[lang] = ui
    return _GUIDE_UI[lang]


def help_block(slug, ui):
    """slug is the English slug of the guide, ui its language's guide_ui."""
    keys = GUIDE_HELP[slug].split()
    missing = [key for key in HELP_FIRST if key not in keys]
    if missing:
        raise SystemExit(f"{slug}: the help block lacks {missing}")

    def link(key):
        return f'<a href="{escape(HELP_PAGES[key][2], quote=True)}" target="_blank" rel="noopener">{escape(ui["topics"][key], quote=False)}</a>'

    first = "".join(f"<li>{ui['orgs'][HELP_PAGES[key][0]]}{ui['org_separator']}{link(key)}</li>" for key in HELP_FIRST)
    groups = {}
    for key in keys:
        if key not in HELP_FIRST:
            groups.setdefault(HELP_PAGES[key][0], []).append(key)
    more = "".join(f'<p>{ui["orgs"][org]}</p><ul>{"".join(f"<li>{link(key)}</li>" for key in group)}</ul>' for org, group in groups.items())
    more = f"<details><summary>{escape(ui['help_more'], quote=False)}</summary>{more}</details>" if more else ""
    return (f'<section id="when-to-get-help"><div class="note help-note"><h2>{escape(ui["help_heading"], quote=False)}</h2><p>{escape(ui["help_text"], quote=False)}</p>'
            f'<p>{escape(ui["help_line"], quote=False)}</p><ul>{first}</ul>{more}</div></section>')


def render(page):
    if page.get("en_only") and page.get("lang", "en") == "en":  # pictures and links of the English page; the translations keep theirs until they are redone
        page = {**page, **page["en_only"]}
    if page["slug"] in EN_PICTURES and page.get("lang", "en") == "en":
        page = {**page, **EN_PICTURES[page["slug"]]}
    if page["slug"] == "vitamin-d-tracker" and page.get("lang", "en") == "en":  # English only: the other languages keep their picture until their alt texts are rewritten
        page = {**page, "image": "/screens/how/vitamin-d-card-450.webp", "srcset": "/screens/how/vitamin-d-card-450.webp 1x, /screens/how/vitamin-d-card-900.webp 2x", "width": 450, "height": 92}
    html_lang = page.get("lang", "en")
    lang = page.get("ui", html_lang)
    t = L[lang]
    store = APP_STORE if lang == "en" else APP_STORE.replace("ct=website_content", f"ct=website_{lang}")
    url = "https://tryfeedflow.app/" + page["slug"]
    conf = CONFIG.get(lang)
    en_twin = "/" + _lang_pages.EN_MOVED.get(page["translation_of"], page["translation_of"]) if (html_lang == "fr" or conf) and page.get("translation_of") else "/"
    twins = page.get("twins") or ({"en": en_twin, "fr": "/" + page["slug"]} if en_twin != "/" else {"es": page["es_twin"]} if page.get("es_twin") else None)
    if html_lang == "en":  # "English (US)" in the footer is the page itself
        twins = {**(twins or {}), "en": "/" + page["slug"]}
    hreflang = "".join(f'<link rel="alternate" hreflang="{code}" href="{href}">' for code, href in page.get("hreflang", []))
    faqs = ""
    if page["faqs"]:
        details = "".join(f'<details><summary>{escape(q)}</summary><div>{escape(a)}</div></details>' for q, a in page["faqs"])
        faqs = f'<section id="faq"><h2>{t['faq']}</h2><div class="faq-list">{details}</div></section>'
    related = "".join(f'<a class="resource-card" href="{link}"><span class="tag">{t['explore']}</span><h3>{escape(label)}</h3>{icon("arrow")}</a>' for link, label in page["related"])
    aside_links = "".join(f'<a href="{link}">{escape(label)} →</a>' for link, label in page["related"])
    h1 = escape(page["h1"])
    for word, parts in (conf or {}).get("h1_breaks", {}).items():
        h1 = h1.replace(word, parts)
    if conf:
        guide_crumb = (f'<a href="/{conf["guides"]["slug"]}">{conf["crumb_guides"]}</a><span>/</span>' if page.get("guide") else "") if (page.get("guide") or page.get("lang_index")) else ""
        home_url = conf["home"]
    else:
        home_url = page.get("home") or ("/no" if html_lang == "nb" else "/")
    hero = page.get("hero")
    og_image, og_height = ("https://tryfeedflow.app" + hero, 670) if hero else ("https://tryfeedflow.app/og.png", 630)
    og_alt = escape(page["og_alt"], quote=True) if page.get("og_alt") else escape(page.get("hero_alt", ""), quote=True) if hero else (conf["og_alt"] if conf else t["og_alt"] if "og_alt" in t else "Feed Flow! Baby Tracker: five App Store slides for logging, sleep, diapers, weight and health")
    hero_figure = ""
    if hero:
        small = hero[: -len("-1200.webp")] + "-800.webp"
        sources = (f"{small} 800w, " if (ROOT / small.lstrip("/")).is_file() else "") + f"{hero} 1200w"
        hero_figure = f'<figure class="guide-hero"><img src="{hero}" width="1200" height="670" loading="eager" decoding="async" srcset="{sources}" sizes="(max-width: 800px) 100vw, 800px" alt="{escape(page.get("hero_alt", ""), quote=True)}"></figure>'
    shot_figure = f'<figure class="shot"><img src="{page['image']}" srcset="{page['srcset']}" width="{page['width']}" height="{page['height']}" {{prio}} decoding="async" alt="{escape(page['alt'], quote=True)}"></figure>'
    body_html = page["body"]
    guide_meta = ""
    # Every guide, in every language: no month that ages, the help block after the lead, one line about the app, the note beside the sources.
    en_guide = html_lang == "en" and page["slug"].startswith("guides/")
    guide_slug = page["slug"] if en_guide else page.get("translation_of", "") if page.get("guide") else ""
    help_html = app_line = ""
    if guide_slug in GUIDE_HELP:
        ui = guide_ui(page.get("lang_page", "en"))
        body_html = re.sub(r'(<section id="sources">.*?)(</section>)', lambda m: f"{m[1]}<p>{escape(ui['sources_note'], quote=False)}</p>{m[2]}", body_html, count=1, flags=re.S)
        help_html = help_block(guide_slug, ui)
        app_line = f'<p class="meta">{escape(ui["app_line"], quote=False)}</p>'
    elif en_guide:
        raise SystemExit(f"{guide_slug}: no help pages in GUIDE_HELP")
    if hero:
        # Guides with an illustration read as articles: the drawing leads, the app screenshot moves down to the section about the app.
        lead_figure = hero_figure.replace('class="guide-hero"', 'class="guide-art"').replace('loading="eager"', 'fetchpriority="high"').replace('sizes="(max-width: 800px) 100vw, 800px"', 'sizes="(max-width: 980px) 100vw, 560px"')
        in_body = shot_figure.replace("{prio}", 'loading="lazy"').replace('class="shot"', 'class="shot guide-shot"')
        marks = [m for m in re.finditer(r'<section id="(?:feed-flow|how-feed-flow-helps)">\s*<h2>[^<]*</h2>', body_html)]
        if marks and not page["image"].startswith("/images/guides/"):
            at = marks[-1].end()
            body_html = body_html[:at] + in_body + body_html[at:]
        words = len(re.sub(r"<[^>]+>", " ", body_html).split())
        minutes = max(2, round(words / 220))
        guide_meta = (f'<p class="guide-meta"><span>{conf["guide_meta"][0].format(n=minutes)} <b style="color:var(--accent);margin:0 5px">·</b> {conf["guide_meta"][1]}</span></p>' if conf
                      else f'<p class="guide-meta">{f'<span>Updated {page.get("updated", "November 2026")}</span>' if not en_guide else ""}<span>{minutes} min read</span>{"" if en_guide and '<section id="sources">' not in body_html else f'<span>{"Every source is listed on this page" if en_guide else "Every figure links to its source"}</span>'}</p>')
    else:
        lead_figure = shot_figure.replace("{prio}", 'fetchpriority="high"')
    hero_cta = f'<div class="hero-cta"><a class="btn btn-primary" href="{store}">{icon('apple','apple')}{t['download']}</a>{qr_block("website_qr_guide", html_lang) if page.get("guide") else ""}</div>'
    if page["slug"] == "printable-feeding-log" and page.get("lang", "en") == "en":
        # The visitor came for the paper: the PDF first, the app second.
        hero_cta = f'<div class="hero-cta"><a class="btn btn-primary" href="/printables/feeding-log-en-letter.pdf" target="_blank" rel="noopener">Open the printable log (PDF)</a><a class="text-link" href="{store}">{t["download"]} {icon("arrow")}</a></div>'
    closing_btn = f'<a class="btn btn-primary" href="{store.replace('website_content','website_closing')}">{icon('apple','apple')}{t['download']}</a>'
    if page.get("guide"):
        closing_btn = f'<div class="cta-actions">{closing_btn}{qr_block("website_qr_tool" if page.get("tool") else "website_qr_guide", html_lang)}</div>'
    # English pages carry the related links once, in the cards at the foot. The legal pages and the release notes keep the box.
    aside_card = "" if html_lang == "en" and page["slug"] not in ("privacy", "terms", "releases") else f'<div class="aside-card"><h2>{t["aside1"]}</h2><p>{t["aside1p"]}</p><div class="aside-links">{aside_links}</div></div>'
    guide_crumb = guide_crumb if (conf and (page.get("guide") or page.get("lang_index"))) else '' if page.get("home") else '<a href="/resources">Guides</a><span>/</span>' if page.get("guide") else (f'<a href="/{conf["compare_slug"]}">{conf["crumb_compare"]}</a><span>/</span>' if conf and page.get("compare") and page["slug"] != conf["compare_slug"] else '<a href="/compare">Compare apps</a><span>/</span>' if page.get("compare") and not conf and page["slug"] != "compare" else '')
    return f'''<!DOCTYPE html>
<html lang="{html_lang}" data-theme="light"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="apple-itunes-app" content="app-id=6782075454">
<title>{escape(page['title'])}</title><meta name="description" content="{escape(page['description'], quote=True)}"><meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#2F7886">
<link rel="canonical" href="{url}">{hreflang}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&amp;display=swap"><link rel="stylesheet" href="/site.css">
<script defer data-domain="tryfeedflow.app" src="https://plausible.io/js/script.outbound-links.tagged-events.js"></script><script defer src="/analytics.js"></script><script defer src="/site.js"></script>{CHAT_TAGS if page["slug"] == "questions" else ""}<script>try{{var t=localStorage.getItem('ff-web-theme');if(t!=='light'&&t!=='dark')t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 96'%3E%3Crect width='96' height='96' rx='22' fill='%232F7886'/%3E%3Crect x='27' y='28' width='7' height='40' rx='3' fill='%23fff'/%3E%3Crect x='27' y='28' width='22' height='7' rx='3' fill='%23fff'/%3E%3Ccircle cx='63.5' cy='55' r='12' fill='%23E87352'/%3E%3C/svg%3E">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{escape(page['title'], quote=True)}"><meta property="og:description" content="{escape(page['description'], quote=True)}"><meta property="og:image" content="{og_image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="{og_height}"><meta property="og:image:alt" content="{og_alt}"><meta property="og:site_name" content="Feed Flow!"><meta property="og:locale" content="{t['locale']}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(page['title'], quote=True)}"><meta name="twitter:description" content="{escape(page['description'], quote=True)}"><meta name="twitter:image" content="{og_image}"><meta name="twitter:image:alt" content="{og_alt}">
<script type="application/ld+json">{schema(page)}</script></head><body><a class="skip-link" href="#main">{t['skip']}</a>{header(page['active'], lang, en_twin)}
<main id="main"><section class="content-hero{" guide-lead" if hero else ""}{" tool-lead" if page.get("tool") else ""}"><div class="wrap"><nav class="breadcrumbs" aria-label="{t.get('breadcrumb', 'Breadcrumb')}"><a href="{home_url}">Feed Flow</a><span>/</span>{guide_crumb}<span>{escape(page.get('crumb', page['eyebrow']).replace(' guide',''))}</span></nav><div class="content-hero-grid"><div><p class="eyebrow">{escape(page['eyebrow'])}</p><h1>{h1}</h1><p class="intro">{escape(page['intro'])}</p>{help_html}{"" if page.get("tool") else hero_cta + f'<p class="meta">{page.get("meta") or t["meta"]}</p>{app_line}'}{guide_meta}</div>{"" if page.get("tool") else lead_figure}</div></div></section>{page.get("tool_html", "")}
<div class="wrap content-layout"><article class="article-body">{body_html}{faqs}</article><aside class="article-aside" aria-label="{t.get('related_info', 'Related information')}">{aside_card}<div class="aside-card"><h2>{t['aside2']}</h2><p>{t['aside2p']}</p></div></aside></div>
<section class="related-section{" related-compact" if page.get("tool") and html_lang == "fr" else ""}"><div class="wrap"><h2>{t['more']}</h2><div class="resource-grid">{related}</div></div></section>
<section class="cta"><div class="wrap"><div class="cta-banner"><p class="lead">{t['lead']}</p>{"" if page.get("no_tiers") else f'<p class="tiers">{page.get("tiers") or t["tiers"]}</p>'}{closing_btn}</div></div></section></main>{footer(lang, twins)}<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token":"066ad3912fc4436c8f31f2f912b89230"}}'></script></body></html>'''


import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from compare_pages import COMPARE, COMPARE_QUERIES
from question_pages import QUESTION, QUESTION_QUERIES
from knowledge_pages import KNOWLEDGE, KNOWLEDGE_QUERIES
from nordic_pages import NORDIC, NORDIC_QUERIES
from intl_pages import INTL, INTL_QUERIES, INTL_UI, INTL_NAV, LANGS, EXTRA_UI
from article_pages import ARTICLES, ARTICLE_QUERIES, ARTICLE_CITATIONS, inject_article_links, resource_cards


def _sentence_case_cards(html):
    """The guide cards on /resources in one style: sentence case. Names and abbreviations (CDC, FlowCast) and the first word after
    a full stop or question mark keep their capital."""
    def title(m):
        words, start = [], True
        for word in m.group(1).split(" "):
            words.append(word if start or word.rstrip(":") in ("I", "D") or re.search(r"[a-z(]?[A-Z]{2}|[a-z][A-Z]", word) else word.lower())
            start = word[-1:] in ".?!"
        return "<h3>" + " ".join(words) + "</h3>"
    return re.sub(r"<h3>([^<]*)</h3>", title, html).replace("cuts the did-she-eat texts", "means fewer “did she eat?” texts")

from tool_pages import TOOLS, TOOL_QUERIES, TOOL_CITATIONS, qr_block, tool_card, inject_tool_links
from percentile_pages import PERCENTILE_TOOLS, PERCENTILE_QUERIES, inject_percentile_links, percentile_card
TOOLS = PERCENTILE_TOOLS + TOOLS
TOOL_QUERIES.update(PERCENTILE_QUERIES)
TOOL_CITATIONS.update({_p["slug"]: _p["citations"] for _p in PERCENTILE_TOOLS})
L.update(INTL_UI)
for _k, _v in EXTRA_UI.items():
    L.setdefault(_k, {}).update(_v)
NAV.update(INTL_NAV)
PAGES += COMPARE + QUESTION + KNOWLEDGE + NORDIC + INTL + ARTICLES
inject_article_links(PAGES)
import i18n as _i18n
import lang_pages as _lang_pages
import landing_pages as _landing_pages
import landing_uk as _landing_uk
_landing_uk.check()  # before anything is written: a stale British page stops the build with nothing half-written
from knowledge_pages import roadmap_items as _roadmap_items, QA_UI as _QA_UI, qa_rows as _qa_rows
_lang_pages.auto_hero(PAGES)  # a guide picks up images/guides/<slug>-1200.webp the day the file exists
_I18N_SOURCES = _i18n.english_sources(PAGES, _qa_rows()[0], _roadmap_items(), _QA_UI, GUIDE_UI_EN)
import os as _os
if _os.environ.get("FF_I18N_CMD"):
    _i18n.command(_os.environ["FF_I18N_CMD"], _I18N_SOURCES)
    _sys.exit(0)
_i18n.check(_I18N_SOURCES)
LANG_BUILDS = {}  # lang -> translated pages (feature pages, guides, comparisons, the guides index)
LANG_QUERIES = {}
for _lang in _i18n.LANGS:
    _pages, _queries, _urls = _lang_pages.build(_lang, PAGES)
    _queries.update(_landing_pages.extend_lang(_lang, _pages))  # the landing pages in this language (scripts/landing_pages.py)
    _guides = CONFIG[_lang]["guides"]
    _tool_cards = (percentile_card("es") + tool_card("es")) if _lang == "es" else ""  # tool pages exist in Spanish only so far
    _index = _lang_pages.guides_index(_lang, _pages, _tool_cards)
    if _index:
        _pages.append(_index)
        ENGINE_HAS_GUIDES[_lang] = True
        _urls["/resources"] = "/" + _guides["slug"]
    for _page in PAGES:
        if _page["slug"] == CONFIG[_lang]["home"].lstrip("/"):
            _page["body"] += _lang_pages.home_section(_lang, _pages)
            _page["related"] = [_page["related"][0], ("/" + _guides["slug"], _guides["card_title"]), ("/", "In English")]
    if _lang == "nb":  # no.html is derived from index.html (make-no-home.py), not an engine page: keep a marked grid of the Norwegian pages in it
        _grid = f'<!--ff:engine-grid--><div class="wrap" style="padding-block:56px">{_lang_pages.home_section(_lang, _pages)}</div><!--/ff:engine-grid-->'
        _no_home = ROOT / "no.html"
        _txt = _no_home.read_text(encoding="utf-8")
        if "<!--ff:engine-grid-->" in _txt:
            _txt = re.sub(r"<!--ff:engine-grid-->.*?<!--/ff:engine-grid-->", lambda m: _grid, _txt, flags=re.S)
        else:
            _txt = _txt.replace("</main>", _grid + "</main>", 1)
        _no_home.write_text(_txt, encoding="utf-8")
    LANG_BUILDS[_lang] = _pages
    LANG_QUERIES.update(_queries)
_lang_pages.link_versions(PAGES, LANG_BUILDS)
for _pages in LANG_BUILDS.values():
    PAGES += _pages
PAGES += TOOLS
inject_tool_links(PAGES)
inject_percentile_links(PAGES)
# The groups of the guides grid on /resources, in the order a parent meets them. A guide in no group lands in the last one.
_GUIDE_GROUPS = [
    ("Start here", "start", ["should-you-use-a-feeding-tracker", "baby-tracking-without-anxiety", "what-to-track-newborn-first-weeks", "newborn-feeding-schedule", "is-my-baby-eating-enough"]),
    ("Breastfeeding and pumping", "breastfeeding", ["how-long-should-a-baby-nurse", "cluster-feeding", "how-often-to-pump", "breast-milk-storage", "combination-feeding"]),
    ("Formula and bottles", "formula", ["formula-safety", "how-much-formula-by-age", "paced-bottle-feeding", "switching-formula", "baby-spit-up-or-reflux", "how-accurate-is-flowcast"]),
    ("Solids and allergens", "solids", ["starting-solids", "introducing-allergens", "allergen-reaction-diary", "water-for-babies"]),
    ("Sleep", "sleep", ["how-much-do-babies-sleep", "should-you-wake-a-sleeping-baby-to-feed", "why-track-baby-sleep"]),
    ("Diapers", "diapers", ["how-many-wet-and-dirty-diapers", "baby-poop-color-chart", "why-track-baby-diapers"]),
    ("Growth and health", "growth-health", ["who-growth-percentiles", "vitamin-d-for-babies"]),
    ("Tools", "tools", ["baby-growth-percentile-calculator", "milk-timer"]),
    ("Sharing and visits", "sharing", ["share-baby-log-with-partner", "what-to-bring-to-pediatrician-visit"]),
]


# The hub's own line for a card whose guide description repeats the card's title or cannot be read alone.
_HUB_BLURBS = {
    "baby-tracking-without-anxiety": "What to log, what you can skip, and when to put the phone down for a while.",
    "what-to-track-newborn-first-weeks": "Feeds and diapers first, weight when it is taken, sleep if you want it, and what can wait.",
    "cluster-feeding": "Why feeds bunch together, what the NHS, CDC and AAP say about growth spurts and supply, and when to ask for help.",
    "how-often-to-pump": "How long a session takes, why what you pump is not a measure of your supply, and when to ask for help.",
    "paced-bottle-feeding": "An upright baby, a flat bottle, pauses, and stopping when your baby is full.",
    "baby-spit-up-or-reflux": "What the AAP and NHS say about spit-up and vomit, burping and holding your baby upright.",
    "how-accurate-is-flowcast": "How FlowCast estimates the next feed, when the estimate gets closer, when it is weaker, and what it cannot know about your baby.",
    "should-you-wake-a-sleeping-baby-to-feed": "The AAP says a breastfed newborn should not go longer than about four hours at night without a feed, and the CDC says you may need to wake your baby. How to do it gently, and when you can stop.",
    "newborn-feeding-schedule": "The CDC says most newborns eat 8 to 12 times in 24 hours. What the AAP, NHS and WHO add about hunger cues, cluster feeds and night feeds.",
    "how-long-should-a-baby-nurse": "The AAP says to let your baby nurse until they seem full. How often to nurse, when to switch sides, and when to ask for help.",
    "breast-milk-storage": "The CDC says fresh breast milk keeps 4 hours at room temperature and 4 days in the fridge, and is best within about 6 months in the freezer. Thawed and leftover times too.",
    "how-much-do-babies-sleep": "The NHS says some newborns sleep around 8 hours a day and others up to around 18. Figures by age, and why the sources differ.",
}


def _hub_blurbs(html):
    for slug, blurb in _HUB_BLURBS.items():
        html, n = re.subn(rf'(<a class="resource-card" href="/guides/{slug}">.*?<p>).*?(</p>)', lambda m: m.group(1) + blurb + m.group(2), html, count=1, flags=re.S)
        if not n:
            raise SystemExit(f"resources: no card for {slug}")
    return html


def _grouped_guides(head):
    """The flat grid as short groups under their own headings, with a list to jump by."""
    intro, _, cards = head.partition('<div class="resource-grid">')
    found = {m.group(1): m.group(0) for m in re.finditer(r'<a class="resource-card" href="/(?:[\w-]+/)*([\w-]+)">.*?</a>', cards, re.S)}
    groups = [(name, gid, [found.pop(s) for s in slugs if s in found]) for name, gid, slugs in _GUIDE_GROUPS]
    groups[-1][2].extend(found.values())
    jump = "".join(f'<a href="#{gid}-guides">{name}</a>' for name, gid, items in groups if items)
    return intro + f'<nav class="jump-list" aria-label="Guide topics">{jump}</nav>' + "".join(
        f'<h3 class="group-h" id="{gid}-guides">{name}</h3><div class="resource-grid">{"".join(items)}</div>' for name, gid, items in groups if items) + "</section>"


for _page in PAGES:
    if _page["slug"] == "resources" and ARTICLES:
        _marker = '</div></section>'
        _head, _sep, _tail = _page["body"].partition(_marker)
        _page["body"] = _grouped_guides(_hub_blurbs(_sentence_case_cards(_head + percentile_card("en") + tool_card("en") + resource_cards()))) + _tail

import re as _re


def sync_static_pages():
    """Hand-edited pages keep their body, but their header and footer come from here (between ff: markers)."""
    block = lambda name, html: f"<!--ff:{name}-->{html}<!--/ff:{name}-->"
    # (file, active nav key for the header's aria-current)
    pages = [("index.html", ""), ("no.html", ""), ("ambassador.html", "ambassador"), ("professional-collaborations.html", ""), ("mom-creator-affiliate-program.html", ""),
             ("support.html", ""), ("privacy.html", ""), ("terms.html", ""), ("features.html", ""), ("404.html", ""),
             ("help/sharing-sync.html", ""), ("no/hjelp/deling-synkronisering.html", "")]
    for name, active in pages:
        path = ROOT / name
        ui = "nb" if name == "no.html" or name.startswith("no/") else "es" if name.startswith("es/") else "en"
        en_twin = "/"
        twins = {"en": "/" + name.removesuffix(".html")} if ui == "en" and name not in ("index.html", "404.html", "features.html") else None
        text = path.read_text(encoding="utf-8")
        if "<!--ff:header-->" not in text:
            text = _re.sub(r'<header class="nav">.*?</header>', lambda m: block("header", m.group(0)), text, count=1, flags=_re.S)
        if "<!--ff:footer-->" not in text:
            text = _re.sub(r'<footer class="ft".*?</footer>', lambda m: block("footer", m.group(0)), text, count=1, flags=_re.S)
        for part, html in (("header", header(active, ui, en_twin)), ("footer", footer(ui, twins))):
            text = _re.sub(rf"<!--ff:{part}-->.*?<!--/ff:{part}-->", lambda m: block(part, html), text, flags=_re.S)
        for slot in ("hero", "closing"):
            # A QR code beside an App Store button, wide screens only (site.css .store-qr). Opt-in per page via the marker.
            text = _re.sub(rf"<!--ff:qr-{slot}-->.*?<!--/ff:qr-{slot}-->", lambda m: block(f"qr-{slot}", qr_block(f"website_qr_{slot}")), text, flags=_re.S)
        path.write_text(text, encoding="utf-8")
        print(f"Synced {path.relative_to(ROOT)}")


_LANDING = _landing_pages._landing_data()
_ANGLES = {p["slug"] for p in _LANDING["pages"]} | {"baby-report", "share-feeding-log"}


def angle_store_links(page, html):
    """A feature page that answers one angle opens that angle's product page: ct=<angle>-<lang> and the ppid once it exists."""
    angle = page.get("angle") or page.get("translation_of") or page["slug"]
    angle = _lang_pages.EN_MOVED.get(angle, angle)
    if angle not in _ANGLES:
        return html
    lang = page.get("ct_lang") or page.get("lang_page") or page.get("ui") or page.get("lang", "en")
    link = _landing_pages.store_link(angle + ("" if lang == "en" else f"-{lang}"), _LANDING.get("ppid", {}).get(angle, ""))
    return re.sub(r'href="https://apps\.apple\.com/app/apple-store/[^"]*"(?: data-keep-ct)?', lambda m: f'href="{link}" data-keep-ct', html)


for item in PAGES:
    if item.get("landing_only"):  # a translated landing page: written by landing_pages.build() below
        continue
    target = ROOT / item["file"]
    target.parent.mkdir(parents=True, exist_ok=True)
    _html = angle_store_links(item, render(item))
    _ui = item.get("ui", item.get("lang", "en"))
    if _ui == "en":  # English links to a moved page go straight to its new address (the old one is a 301)
        for _old, _new in _lang_pages.EN_MOVED.items():
            _html = _html.replace(f'href="/{_old}"', f'href="/{_new}"')
        if not item.get("translation_of"):
            _html = _landing_pages.add_slides(_html, item, "https://tryfeedflow.app/" + item["slug"])
        if item["slug"] == "for-professionals":  # English only: /professional-collaborations is not translated yet
            _html = _html.replace('</p></section>\n<section id="professional-edition">', '</p><a class="text-link" href="/professional-collaborations">See how it works and apply ' + icon("arrow") + '</a></section>\n<section id="professional-edition">')
    target.write_text(_lang_pages.localize_screens(_html, _ui) if _ui != "en" else _html, encoding="utf-8")
    print(f"Built {target.relative_to(ROOT)}")

import landing_pages as _landing
_landing.build({"header": header, "footer": footer, "icon": icon, "L": L, "schema": schema}, {p["slug"]: p for p in PAGES}, LANG_BUILDS)
_landing.link_newborn()

query_map = {
    "guides/should-you-use-a-feeding-tracker": ["should I use a baby feeding tracker", "do I need a baby tracker app", "feeding tracker anxiety", "is tracking baby feeds necessary"],
    "formula-feeding": ["formula feeding tracker", "baby bottle timer app", "formula brand comparison", "formula nutrition tracker"],
    "breastfeeding-pumping": ["breastfeeding tracker app", "pumping log app", "mixed feeding tracker", "breast and formula feeding app"],
    "solids-allergens": ["baby allergen tracker", "solid food tracker for babies", "baby food reaction diary", "egg allergy food log"],
    "growth-development": ["baby growth tracker", "WHO growth chart app", "baby weight percentile tracker", "height and head circumference app"],
    "baby-health": ["baby medicine tracker", "baby vaccine record app", "baby health tracker", "baby reaction and symptom log"],
    "flowcast": ["next feed prediction app", "next feed notification", "baby feeding schedule app", "smart baby meal planning"],
    "vitamin-d-tracker": ["baby vitamin D tracker", "vitamin D formula calculator", "infant vitamin D app", "vitamin D drops and formula tracker"],
    "baby-report": ["baby feeding report PDF", "feeding and growth report app", "pediatrician baby report", "WHO growth report for babies"],
    "resources": ["baby feeding guides", "baby health resources", "infant feeding app resources", "baby growth tracking guides"],
    "guides/formula-safety": ["how long can formula stay out", "prepared formula storage guidelines", "baby bottle safety timer"],
    "guides/who-growth-percentiles": ["what does baby weight percentile mean", "WHO baby growth percentiles", "head circumference percentile explained"],
    "guides/allergen-reaction-diary": ["baby allergen reaction diary", "baby reaction after egg next day", "what to record after baby food reaction"],
    **COMPARE_QUERIES,
    **QUESTION_QUERIES,
    **KNOWLEDGE_QUERIES,
    **NORDIC_QUERIES,
    **INTL_QUERIES,
    **ARTICLE_QUERIES,
    **LANG_QUERIES,
    **{CONFIG[_l]["guides"]["slug"]: CONFIG[_l]["guides"]["queries"] for _l in _i18n.LANGS if "queries" in CONFIG[_l]["guides"]},
    **TOOL_QUERIES,
    "es/guias": ["guías para alimentar a tu bebé", "guías de lactancia y fórmula", "alimentación del bebé guía"],
    **{CONFIG[_l]["guides"]["slug"]: CONFIG[_l]["guides"].get("queries", [CONFIG[_l]["guides"]["h1"]]) for _l in _i18n.LANGS if _l != "es"},
    "guides/vitamin-d-for-babies": ["vitamin D for babies", "baby vitamin D drops and formula", "infant vitamin D supplement guide"]
}
(ROOT / "seo").mkdir(exist_ok=True)
(ROOT / "seo" / "content-map.json").write_text(json.dumps({
    "source": "OpenSEO keyword-research and keyword-clustering workflows, using public search evidence without live provider metrics",
    "domain": "tryfeedflow.app",
    "note": "Query clusters are editorial hypotheses until validated with OpenSEO/DataForSEO or Search Console. No search-volume, keyword-difficulty or ranking claims are made.",
    "pages": [{"url": "https://tryfeedflow.app/" + p["slug"], "title": p["title"], "intent": p["eyebrow"], "role": "guide" if p.get("guide") else "hub", "primaryQueries": query_map[p["slug"]], "relatedLinks": [link for link, _ in p["related"]]} for p in PAGES]
}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
sync_static_pages()


def sync_article_discovery():
    """Keep sitemap.xml and llms.txt in step with scripts/articles (idempotent: our lines are removed and re-added)."""
    # per enabled language: (home path, guides + index pages, every other page) so each language gets its own sitemap and llms.txt block
    langs = []
    for lang, pages in LANG_BUILDS.items():
        conf = CONFIG[lang]
        langs.append((lang, conf, [p for p in pages if p.get("guide") or p.get("lang_index")],
                      [p for p in pages if not (p.get("guide") or p.get("lang_index"))] + [p for p in TOOLS if p.get("lang") == conf["html"]]))
    if not ARTICLES and not langs:
        return
    sitemap = ROOT / "sitemap.xml"
    llms = ROOT / "llms.txt"
    en_tools = [p for p in TOOLS if p.get("lang", "en") == "en"]
    urls = {"https://tryfeedflow.app/" + a["slug"] for a in ARTICLES + en_tools}
    prefixes = [f"<loc>https://tryfeedflow.app{conf['home']}/" for _, conf, _, _ in langs]
    lines = [l for l in sitemap.read_text(encoding="utf-8").split("\n") if not any(f"<loc>{u}</loc>" in l for u in urls) and not any(prefix in l for prefix in prefixes)]
    if ARTICLES:
        new = [f'  <url><loc>https://tryfeedflow.app/{a["slug"]}</loc><lastmod>{(a.get("en_only") or {}).get("date", a["date"])}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' for a in ARTICLES + en_tools]
        at = max(i for i, l in enumerate(lines) if "/guides/" in l) + 1
        lines[at:at] = new
    for lang, conf, guide_pages, more in langs:
        new = [f'  <url><loc>https://tryfeedflow.app/{a["slug"]}</loc><lastmod>{a["date"]}</lastmod><changefreq>monthly</changefreq><priority>{"0.7" if a.get("lang_index") else "0.8"}</priority></url>' for a in sorted(guide_pages, key=lambda a: (not a.get("lang_index"), a["slug"])) + sorted(more, key=lambda a: a["slug"])]
        home_loc = f"<loc>https://tryfeedflow.app{conf['home']}</loc>"
        at = max((i for i, l in enumerate(lines) if home_loc in l), default=max(i for i, l in enumerate(lines) if "<loc>" in l)) + 1
        lines[at:at] = new
    fr_tools = [p for p in TOOLS if p.get("lang") == "fr"]
    fr_urls = {"https://tryfeedflow.app/" + p["slug"] for p in fr_tools}
    lines = [l for l in lines if not any(f"<loc>{u}</loc>" in l for u in fr_urls)]
    if fr_tools:
        at = next(i for i, l in enumerate(lines) if "<loc>https://tryfeedflow.app/fr</loc>" in l) + 1
        lines[at:at] = [f'  <url><loc>https://tryfeedflow.app/{p["slug"]}</loc><lastmod>{p["date"]}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' for p in fr_tools]
    # Norwegian pages outside the language engine: the /no/ prefix sweep above would otherwise drop them
    no_extra = [(p["slug"], p["date"]) for p in NORDIC if p["slug"].startswith("no/")] + [("no/hjelp/deling-synkronisering", "2026-12-31")]
    lines = [l for l in lines if not any(f"<loc>https://tryfeedflow.app/{s}</loc>" in l for s, _ in no_extra)]
    at = next(i for i, l in enumerate(lines) if "<loc>https://tryfeedflow.app/no</loc>" in l) + 1
    lines[at:at] = [f'  <url><loc>https://tryfeedflow.app/{s}</loc><lastmod>{d}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' for s, d in no_extra]
    sitemap.write_text("\n".join(lines), encoding="utf-8")
    text = llms.read_text(encoding="utf-8")
    text = _re.sub(r"## Pages en français\n(?:- .*\n)*\n?", "", text)
    for _, conf, _, _ in langs:
        for heading in conf["discovery"]:
            text = _re.sub(rf"## {_re.escape(heading)}\n(?:- .*\n)*\n?", "", text)
    lines = [l for l in text.split("\n") if not any(l.endswith(u) for u in urls)]
    if ARTICLES:
        new = [f'- {a["title"].rsplit(" | ", 1)[0]} ({a["description"]}): https://tryfeedflow.app/{a["slug"]}' for a in ARTICLES + en_tools]
        at = max(i for i, l in enumerate(lines) if "tryfeedflow.app/guides/" in l) + 1
        lines[at:at] = new
    for lang, conf, guide_pages, more in langs:
        block = [f"## {conf['discovery'][0]}"] + [f'- {a["title"].rsplit(" | ", 1)[0]}: https://tryfeedflow.app/{a["slug"]}' for a in sorted(guide_pages, key=lambda a: (not a.get("lang_index"), a["slug"]))] + [""]
        block += [f"## {conf['discovery'][1]}"] + [f'- {a["title"].rsplit(" | ", 1)[0]}: https://tryfeedflow.app/{a["slug"]}' for a in sorted(more, key=lambda a: a["slug"])] + [""]
        at = next((i for i, l in enumerate(lines) if l.strip() == "## Languages"), len(lines))
        lines[at:at] = block
    if fr_tools:
        at = next((i for i, l in enumerate(lines) if l.strip() == "## Languages"), len(lines))
        lines[at:at] = ["## Pages en français"] + [f'- {p["title"].rsplit(" | ", 1)[0]}: https://tryfeedflow.app/{p["slug"]}' for p in fr_tools] + [""]
    llms.write_text("\n".join(lines), encoding="utf-8")
    print(f"Synced sitemap.xml and llms.txt for {len(ARTICLES)} guides and {sum(len(g) + len(m) for _, _, g, m in langs)} pages in {len(langs)} language(s)")


sync_article_discovery()
