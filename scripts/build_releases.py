#!/usr/bin/env python3
"""Rebuild releases.html and releases.json (the hidden release log, agents' source of truth).

Needs the App Store Connect helper in ~/.appstoreconnect (module `asc`).
Run from the repo root:  python3 scripts/build_releases.py
Live date = start of the phased release recorded in App Store Connect. Versions without
that record say "unverified". The "coming next" list is copied by hand from roadmap.html.
"""
import json, sys, os, re, html, urllib.request, urllib.error, datetime

sys.path.insert(0, os.path.expanduser('~/.appstoreconnect'))
import asc  # noqa: E402

APP_ID = '6782075454'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = asc.token()

def get(path):
    req = urllib.request.Request('https://api.appstoreconnect.apple.com' + path,
                                 headers={'Authorization': 'Bearer ' + TOKEN})
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError:
        return {}

COMING = [
    {"title": "Pause the nursing timer", "note": "Built in version 1.68.0, which is approved but not released yet."},
    {"title": "Energy in kJ as well as kcal", "note": "Built in version 1.68.0, which is approved but not released yet."},
    {"title": "Choose or change your formula from every place you log", "note": "In progress."},
    {"title": "A clearer view of a feed that happens during a sleep", "note": "In progress."},
    {"title": "A clearer vitamin D entry for drops, spray or your own amount", "note": "In progress."},
    {"title": "Medicine reminders after you log a dose", "note": "In progress. The app gives no dosing advice."},
    {"title": "Food texture for solids", "note": "Exploring. Not in the app. No date."},
    {"title": "An allergen timeline", "note": "Exploring. No date."},
    {"title": "Widgets and Apple Watch", "note": "Exploring. No date."},
    {"title": "Growth after two years", "note": "Exploring. No date."},
    {"title": "Android", "note": "Planned. No date."},
    {"title": "A professional edition", "note": "Being defined with professionals. No date, no price."},
]

STATE = {
    'READY_FOR_SALE': ('live', 'On the App Store'),
    'PENDING_DEVELOPER_RELEASE': ('approved_not_released', 'Approved by Apple, not released yet (not public)'),
}

def split_notes(text):
    text = (text or '').replace(' \u2014 ', ': ').replace('\u2014', ', ')  # house rule: no em dash on the site
    lines = [l.strip() for l in text.replace('\r', '').split('\n') if l.strip()]
    headline, changes = '', []
    for l in lines:
        if l.startswith('•'):
            changes.append(l.lstrip('• ').strip())
        elif not headline and not changes:
            headline = l
        elif changes:
            changes[-1] += ' ' + l
        else:
            changes.append(l)
    return headline, changes

versions = get('/v1/apps/%s/appStoreVersions?limit=50' % APP_ID)['data']
releases = []
for v in versions:
    a = v['attributes']; vid = v['id']
    loc = get('/v1/appStoreVersions/%s/appStoreVersionLocalizations?limit=50' % vid).get('data', [])
    notes = next((x['attributes'].get('whatsNew') for x in loc if x['attributes']['locale'] == 'en-US'), '') or ''
    phased = (get('/v1/appStoreVersions/%s/appStoreVersionPhasedRelease' % vid).get('data') or {}).get('attributes', {}).get('startDate')
    build = (get('/v1/appStoreVersions/%s/build' % vid).get('data') or {}).get('attributes', {}).get('version')
    headline, changes = split_notes(notes)
    code, label = STATE.get(a['appStoreState'], (a['appStoreState'].lower(), a['appStoreState']))
    live_date, status = None, 'not_applicable'
    if code == 'live':
        if phased:
            live_date, status = phased[:10], 'verified'
        else:
            status = 'unverified'
    releases.append({
        'version': a['versionString'], 'build': build, 'state': code, 'state_label': label,
        'app_store_state': a['appStoreState'], 'live_date': live_date, 'live_date_status': status,
        'version_created': a['createdDate'][:10], 'headline': headline,
        'changes': changes if changes else ([] if not headline else [headline]),
        'source': 'App Store Connect API, en-US What\'s New text, version record %s' % vid[:8],
    })

def vkey(r): return tuple(int(x) for x in r['version'].split('.'))
releases.sort(key=vkey, reverse=True)
current = next(r['version'] for r in releases if r['state'] == 'live')
today = datetime.date.today().isoformat()

data = {
    'name': 'Feed Flow! release log',
    'purpose': 'Source of truth for what is public. Read this before answering what is live or new.',
    'checked': today,
    'app_store_id': APP_ID,
    'current_live_version': current,
    'live_date_rule': 'live_date is the start of the phased release recorded in App Store Connect. live_date_status "unverified" means no such record exists for that version; version_created is only the day the version was created.',
    'releases': releases,
    'coming_next': COMING,
    'coming_next_source': 'https://tryfeedflow.app/roadmap (plans only, no dates)',
    'features_overview_status': 'https://tryfeedflow.app/features exists but is not public yet',
}
json.dump(data, open(os.path.join(ROOT, 'releases.json'), 'w'), indent=2, ensure_ascii=False)
open(os.path.join(ROOT, 'releases.json'), 'a').write('\n')

# ---------- HTML ----------
road = open(os.path.join(ROOT, 'roadmap.html'), encoding='utf-8').read()
header = road[road.find('<body>'):road.find('<main id="main">')]
footer = road[road.find('<footer'):]
header = header.replace(' aria-current="page"', '')
theme_js = road[road.find('<script>try{var t'):road.find('</script>', road.find('<script>try{var t')) + 9]
icon = re.search(r'<link rel="icon"[^>]*>', road).group(0)
E = html.escape

def fmt(d):
    return datetime.date.fromisoformat(d).strftime('%-d %b %Y')

cards = []
for r in releases:
    if r['state'] == 'live':
        badge = '<span class="rl-badge live">LIVE on the App Store</span>' if r['version'] == current else '<span class="rl-badge old">Released, replaced by a newer version</span>'
        if r['live_date_status'] == 'verified':
            when = 'Live since <strong>%s</strong>' % fmt(r['live_date'])
        else:
            when = '<span class="rl-unv">Live date unverified</span> (version created %s)' % fmt(r['version_created'])
    else:
        badge = '<span class="rl-badge wait">Approved, not released yet. NOT public</span>'
        when = 'Version created %s. Not on the App Store for parents.' % fmt(r['version_created'])
    items = ''.join('<li>%s</li>' % E(c) for c in r['changes']) or '<li class="rl-unv">No What\'s New text recorded.</li>'
    cards.append(
        '<article class="rl-card %s" id="v%s"><header><h2>%s <small>build %s</small></h2>%s</header>'
        '<p class="rl-when">%s</p>%s<ul>%s</ul></article>' % (
            r['state'], r['version'].replace('.', '-'), E(r['version']), E(str(r['build'] or 'unknown')), badge, when,
            ('<p class="rl-head">%s</p>' % E(r['headline'])) if r['headline'] else '', items))
coming = ''.join('<li><strong>%s</strong> <span>%s</span></li>' % (E(c['title']), E(c['note'])) for c in COMING)

page = '''<!DOCTYPE html>
<html lang="en" data-theme="light"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Release log (internal) | Feed Flow</title>
<meta name="description" content="Internal release log: what is live on the App Store and what is not.">
<meta name="robots" content="noindex, nofollow"><meta name="theme-color" content="#2F7886">
<link rel="canonical" href="https://tryfeedflow.app/releases">
<link rel="stylesheet" href="/site.css"><script defer src="/site.js"></script>
''' + theme_js + icon + '''
<style>
.rl-wrap{max-width:820px;margin:0 auto;padding:40px 20px 72px}
.rl-wrap h1{font-size:clamp(32px,6vw,48px);margin:10px 0 14px}
.rl-intro{color:var(--ink-2);font-size:17px}
.rl-stamp{display:inline-block;margin-top:14px;padding:8px 14px;border-radius:12px;background:var(--note-bg);border:1px solid var(--border);font-size:14px;color:var(--ink)}
.rl-stamp a{color:var(--accent)}
.rl-list{display:grid;gap:18px;margin-top:30px}
.rl-card{padding:22px 22px 18px;border:1px solid var(--border);border-radius:var(--r-md);background:var(--surface)}
.rl-card.live:first-of-type{border-color:var(--accent)}
.rl-card.approved_not_released{border:2px dashed #c8892b}
.rl-card header{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px}
.rl-card h2{font-size:26px;margin:0}
.rl-card h2 small{font-size:14px;font-weight:600;color:var(--ink-2);margin-left:6px}
.rl-badge{display:inline-block;padding:4px 11px;border-radius:999px;font-size:12px;font-weight:800;letter-spacing:.03em}
.rl-badge.live{background:#d9f2e2;color:#0b5a2b}
.rl-badge.old{background:var(--chip-bg);color:var(--ink-2)}
.rl-badge.wait{background:#fbe8c8;color:#7a4a05}
html[data-theme="dark"] .rl-badge.live{background:#123a24;color:#8be0ac}
html[data-theme="dark"] .rl-badge.wait{background:#47310b;color:#f6cf8a}
.rl-when{margin-top:8px;color:var(--ink-2);font-size:15px}
.rl-unv{color:#a3480f;font-weight:700}
html[data-theme="dark"] .rl-unv{color:#f2a870}
.rl-head{margin-top:12px;font-weight:700;color:var(--ink)}
.rl-card ul{margin:10px 0 0;padding-left:22px;display:grid;gap:7px;color:var(--ink-2);font-size:16px}
.rl-sec{margin-top:44px}
.rl-sec h2{font-size:28px;margin-bottom:6px}
.rl-sec>p{color:var(--ink-2)}
.rl-sec ul{margin:14px 0 0;padding-left:22px;display:grid;gap:9px;color:var(--ink)}
.rl-sec li span{color:var(--ink-2)}
.rl-small{margin-top:36px;padding-top:18px;border-top:1px solid var(--border-2);color:var(--ink-2);font-size:14px}
</style></head>
''' + header + '''
<main id="main"><div class="rl-wrap">
<p class="eyebrow">Internal. Not linked from the site.</p>
<h1>Release log</h1>
<p class="rl-intro">What is public, what is not, and what changed for parents in each App Store release, newest first. Read this before you answer what is live or new. The same data is in <a href="/releases.json">releases.json</a>.</p>
<p class="rl-stamp">Current App Store version: <strong>''' + E(current) + '''</strong>. Checked ''' + fmt(today) + ''' against App Store Connect. Feature list: <a href="/roadmap">roadmap</a>.</p>
<div class="rl-list">''' + ''.join(cards) + '''</div>
<section class="rl-sec" id="coming"><h2>Coming next</h2><p>Plans only, from the <a href="/roadmap">roadmap</a>. Not in the app today. Never give a date.</p><ul>''' + coming + '''</ul></section>
<p class="rl-small">How the dates work: "Live since" is the start of the phased release recorded in App Store Connect. Where there is no such record the date says unverified, and the day the version was created is shown instead. The change lists are the What's New text published with each version. To refresh this page, run scripts/build_releases.py in the website repo and push.</p>
</div></main>
''' + footer

open(os.path.join(ROOT, 'releases.html'), 'w', encoding='utf-8').write(page)
print('releases:', len(releases), 'unverified:', [r['version'] for r in releases if r['live_date_status'] == 'unverified'])
