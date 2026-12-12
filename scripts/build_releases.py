#!/usr/bin/env python3
"""Rebuild releases.html and releases.json (the hidden release log, agents' source of truth).

Needs the App Store Connect helper in ~/.appstoreconnect (module `asc`).
Run from the repo root:  python3 scripts/build_releases.py
Live date = start of the phased release recorded in App Store Connect. Versions without
that record say "unverified".

Sources: App Store Connect (versions and What's New), roadmap.json (coming next and what the app does not
have, one source for the roadmap page too) and content/features.json (the version each feature first
appears in). History is kept forever: a version already in releases.json is never dropped, even if
App Store Connect stops returning it. The file is only rewritten when something changed (the checked
date alone is not a change), so a daily run makes no commit on a quiet day.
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

listing = get('/v1/apps/%s/appStoreVersions?limit=50' % APP_ID)
versions = listing.get('data') or []
if not versions:
    sys.exit('App Store Connect returned no versions: leaving releases.json untouched')
OLD_PATH = os.path.join(ROOT, 'releases.json')
old = json.load(open(OLD_PATH, encoding='utf-8')) if os.path.exists(OLD_PATH) else {}
old_by_version = {r['version']: r for r in old.get('releases', [])}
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

# History is forever: keep any version App Store Connect no longer lists, and any verified live date it lost.
seen = {r['version'] for r in releases}
for r in releases:
    prev = old_by_version.get(r['version'])
    if prev and prev.get('live_date_status') == 'verified' and r['live_date_status'] != 'verified' and r['state'] == 'live':
        r['live_date'], r['live_date_status'] = prev['live_date'], 'verified'
releases += [r for v, r in old_by_version.items() if v not in seen]

def vkey(r): return tuple(int(x) for x in r['version'].split('.'))
releases.sort(key=vkey, reverse=True)
current = next(r['version'] for r in releases if r['state'] == 'live')
today = datetime.date.today().isoformat()
live_versions = {r['version'] for r in releases if r['state'] == 'live'}

def vnum(v): return tuple(int(x) for x in v.split('.'))

roadmap = json.load(open(os.path.join(ROOT, 'roadmap.json'), encoding='utf-8'))
features = json.load(open(os.path.join(ROOT, 'content', 'features.json'), encoding='utf-8'))['features']
# One source for "coming": roadmap.json. An item that names the version it ships in leaves the list once that version is live.
COMING = [c for c in roadmap['coming'] if c.get('ships_in') not in live_versions]
by_version = {r['version']: r for r in releases}
for f in features:
    r = by_version.get(f['first_in'])
    f['first_in_live_date'] = r['live_date'] if r else None
    f['live'] = f['first_in'] in live_versions

data = {
    'name': 'Feed Flow! release log',
    'purpose': 'Source of truth for what is public. Read this before answering what is live or new, and before claiming any feature.',
    'checked': today,
    'app_store_id': APP_ID,
    'current_live_version': current,
    'live_date_rule': 'live_date is the start of the phased release recorded in App Store Connect. live_date_status "unverified" means no such record exists for that version; version_created is only the day the version was created.',
    'history_rule': 'Every version stays here forever with its What\'s New text. features[].first_in is the first version whose What\'s New text names the feature (it can be older than that mention, never newer). A feature with live false is not public yet.',
    'releases': releases,
    'features': features,
    'coming_next': [{k: c[k] for k in ('title', 'note', 'status') if k in c} for c in COMING],
    'coming_next_source': 'roadmap.json (shown on https://tryfeedflow.app/roadmap). Plans only, never give a date.',
    'not_in_app': roadmap['not_in_app'],
    'not_in_app_rule': roadmap['not_in_app_rule'],
    'features_overview_status': 'https://tryfeedflow.app/features exists but is not public yet',
}

def comparable(d):
    return {k: v for k, v in d.items() if k != 'checked'}

if old and comparable(old) == comparable(data):
    print('unchanged: releases.json and releases.html left as they are (current live version %s)' % current)
    sys.exit(0)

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
feat_rows = ''.join('<li><strong>%s</strong> <span>first in %s%s</span></li>' % (E(f['name']), E(f['first_in']), '' if f['live'] else ' (not public yet)') for f in sorted(features, key=lambda f: vnum(f['first_in']), reverse=True))
notin = ''.join('<li><strong>%s</strong> <span>%s. %s</span></li>' % (E(n['name']), E(n['status'].replace('_', ' ')), E(n['say'])) for n in roadmap['not_in_app'])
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
<p class="rl-stamp">Current App Store version: <strong>''' + E(current) + '''</strong>. Last updated ''' + fmt(today) + ''' from App Store Connect. Feature list: <a href="/roadmap">roadmap</a>.</p>
<div class="rl-list">''' + ''.join(cards) + '''</div>
<section class="rl-sec" id="features"><h2>Features and the version each first appears in</h2><p>From the What's New text. A feature can be older than its first mention, never newer.</p><ul>''' + feat_rows + '''</ul></section>
<section class="rl-sec" id="not-in-app"><h2>What the app does not have</h2><p>Say "not yet" or "no", never a date. Source: <a href="/roadmap.json">roadmap.json</a>.</p><ul>''' + notin + '''</ul></section>
<section class="rl-sec" id="coming"><h2>Coming next</h2><p>Plans only, from <a href="/roadmap.json">roadmap.json</a> (also on the <a href="/roadmap">roadmap</a>). Not in the app today. Never give a date.</p><ul>''' + coming + '''</ul></section>
<p class="rl-small">How the dates work: "Live since" is the start of the phased release recorded in App Store Connect. Where there is no such record the date says unverified, and the day the version was created is shown instead. The change lists are the What's New text published with each version. A daily job runs scripts/build_releases.py and pushes when something changed; the full history stays here.</p>
</div></main>
''' + footer

open(os.path.join(ROOT, 'releases.html'), 'w', encoding='utf-8').write(page)
print('releases:', len(releases), 'unverified:', [r['version'] for r in releases if r['live_date_status'] == 'unverified'])
