#!/usr/bin/env python3
"""Footy video + download tracker.
Usage: echo '<snapshot json>' | python3 scripts/footy_videos.py [YYYY-MM-DD]
Hand-entered videos (trial reels): add rows to tigh/footy-videos/manual.json, then run this script.
Snapshot: {"videos":[{"id":"ig:DgdemghpM_W","platform":"Instagram","account":"tryfooty","title":"optional","url":"...","views":320,"likes":null,"comments":null}],
           "downloads":{"ios":107,"android":11}}   # cumulative totals, either optional
Keeps tigh/footy-videos/history.json (daily snapshots, aggregate public numbers only) and
rebuilds tigh/biz/footy-videos.json (the dashboard tab "Footy Videos")."""
import json, sys, os, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = os.path.join(root, 'tigh/footy-videos/history.json')
OUT = os.path.join(root, 'tigh/biz/footy-videos.json')
today = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
hist = json.load(open(H)) if os.path.exists(H) else {'videos': {}, 'days': {}}
if not sys.stdin.isatty():
    raw = sys.stdin.read().strip()
    if raw:
        snap = json.loads(raw)
        for v in snap.get('videos', []):
            m = hist['videos'].setdefault(v['id'], {})
            for k in ('platform', 'account', 'title', 'url'):
                if v.get(k): m[k] = v[k]
            m.setdefault('first_seen', today)
            m.setdefault('views', {})[today] = v['views']
            for k in ('likes', 'comments'):
                if v.get(k) is not None: m.setdefault(k, {})[today] = v[k]
        d = hist['days'].setdefault(today, {})
        d['views_total'] = sum(m['views'][max(m['views'])] for m in hist['videos'].values() if m.get('views'))
        for k in ('ios', 'android'):
            if snap.get('downloads', {}).get(k) is not None: d['dl_' + k] = snap['downloads'][k]
# Hand-entered videos (e.g. Radheya's trial reels): tigh/footy-videos/manual.json, a list of
# {"url": "...", "date": "YYYY-MM-DD", "views": 1234, "account": "radheya.marca", "platform": "Instagram trial reel", "title": "optional", "likes": 0, "comments": 0}
# Add a new row (or a new date for the same url) whenever you have fresh numbers, then run this script.
M = os.path.join(root, 'tigh/footy-videos/manual.json')
if os.path.exists(M):
    import re
    for e in json.load(open(M)):
        sc = re.search(r'/(?:reel|p|video)/([^/?]+)', e['url'])
        vid = ('manual:' + (sc.group(1) if sc else e['url']))
        m = hist['videos'].setdefault(vid, {})
        for k in ('platform', 'account', 'title', 'url'):
            if e.get(k): m[k] = e[k]
        m.setdefault('first_seen', e['date'])
        m.setdefault('views', {})[e['date']] = e['views']
        for k in ('likes', 'comments'):
            if e.get(k) is not None: m.setdefault(k, {})[e['date']] = e[k]
json.dump(hist, open(H, 'w'), indent=1, sort_keys=True)

def latest(m, k='views'):
    d = m.get(k) or {}
    return d[max(d)] if d else 0
def delta_series(key):
    ds = sorted(d for d in hist['days'] if hist['days'][d].get(key) is not None)
    return {b: max(0, hist['days'][b][key] - hist['days'][a][key]) for a, b in zip(ds, ds[1:])}
vids = sorted(hist['videos'].items(), key=lambda kv: -latest(kv[1]))
total = sum(latest(m) for _, m in vids)
dl_i = delta_series('dl_ios'); dl_a = delta_series('dl_android')
dl = {d: dl_i.get(d, 0) + dl_a.get(d, 0) for d in set(dl_i) | set(dl_a)}
vw = delta_series('views_total')
last = max(hist['days']) if hist['days'] else today
ld = hist['days'].get(last, {})
by_plat = {}
for _, m in vids: by_plat[m.get('platform', '?')] = by_plat.get(m.get('platform', '?'), 0) + latest(m)
out = {
 'name': 'Footy Videos',
 'updated': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
 'notes': 'Public view counts per video; daily views/downloads are the change between daily snapshots.',
 'headline': [
  {'label': 'Total views', 'value': total, 'sub': '%d videos tracked' % len(vids)},
  {'label': 'Videos', 'value': len(vids), 'sub': ', '.join('%s %d' % (p, n) for p, n in sorted(by_plat.items()))},
  {'label': 'iOS downloads', 'value': ld.get('dl_ios', 'n/a'), 'sub': 'total, latest snapshot ' + last},
  {'label': 'Android installs', 'value': ld.get('dl_android', 'n/a'), 'sub': 'total, latest snapshot ' + last}],
 'sections': [
  {'title': 'Views vs downloads',
   'series': [{'title': 'Daily views (blue) vs daily downloads (orange)', 'data': vw, 'title2': 'Downloads', 'data2': dl, 'days': 30}]},
  {'title': 'Every video', 'tables': [{'title': 'Views per video (%s)' % last, 'rows':
    [['%s @%s: %s' % (m.get('platform', '?'), m.get('account', '?'), m.get('title') or k.split(':', 1)[-1]), latest(m)] for k, m in vids] or [['No videos yet', 0]]}]}]}
json.dump(out, open(OUT, 'w'), indent=1)
print('ok', len(vids), 'videos', total, 'views')
