"""Riside class emails, sent from support@riside.com through Resend.
Every 5 min (.github/workflows/class-emails.yml):
  1. welcome email to each new signup (class day/time + agenda)
  2. reminder 1 hour before class to every signup for that class
State (ids only, no personal data) lives in dash/feed/email_state.json.
Env: SUPABASE_SERVICE_KEY, RESEND_API_KEY. Set DRY_RUN=1 to print instead of send."""
import json, os, re, html, urllib.request, urllib.error, datetime as dt
from zoneinfo import ZoneInfo
ET = ZoneInfo('America/New_York')
SB = 'https://yhsxxblilclylzgejehk.supabase.co'
SKEY = os.environ.get('SUPABASE_SERVICE_KEY', '')
RKEY = os.environ.get('RESEND_API_KEY', '')
DRY = os.environ.get('DRY_RUN') == '1'
FROM = 'Riside Learning <support@riside.com>'
REPLY = 'support@riside.com'
ZOOM = os.environ.get('ZOOM_LINK', 'https://zoom.us/j/87959078499')
STATE = 'dash/feed/email_state.json'
ADDR = 'Riside Learning, 2550 Van Ness Ave, San Francisco, CA 94109'
# weekday -> (hour ET, class name, agenda)
CLASSES = {
  1: (19, 'Free intro AI class', ['Meet your teacher and a small, friendly group (12 or fewer)', 'See what AI like ChatGPT, Gemini and Copilot actually is, in plain English', 'Try it yourself on real things: an email, a recipe, a question you have', 'Leave with 3 things you can use tomorrow, and time for your questions']),
  3: (19, 'Free intro AI class', ['Meet your teacher and a small, friendly group (12 or fewer)', 'See what AI like ChatGPT, Gemini and Copilot actually is, in plain English', 'Try it yourself on real things: an email, a recipe, a question you have', 'Leave with 3 things you can use tomorrow, and time for your questions']),
  5: (10, 'Free Scam Check class', ['How today\'s phone, text and email scams really work', 'Spot the warning signs, including AI voice and fake-message tricks', 'Use AI to check a suspicious message in seconds', 'What to do if you already clicked or replied']),
}
DAYS = {'monday': 0, 'tuesday': 1, 'wednesday': 2, 'thursday': 3, 'friday': 4, 'saturday': 5, 'sunday': 6}

def http(url, data=None, headers=None, method=None):
    r = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(r, timeout=30) as f:
        return f.read()

def class_time(slot, created):
    """Next occurrence of the signup's slot after the moment they signed up."""
    m = re.match(r'(\w+),\s*(\d+):(\d+)\s*(AM|PM)', slot or '', re.I)
    if not m or m.group(1).lower() not in DAYS: return None
    wd, h = DAYS[m.group(1).lower()], int(m.group(2)) % 12 + (12 if m.group(4).upper() == 'PM' else 0)
    c = created.astimezone(ET)
    for k in range(8):
        d = (c + dt.timedelta(days=k)).date()
        if d.weekday() != wd: continue
        t = dt.datetime(d.year, d.month, d.day, h, int(m.group(3)), tzinfo=ET)
        if t > c: return t
    return None

def fmt(t): return t.strftime('%A, %B %-d at %-I:%M %p') + ' Eastern'

def gcal(t):
    f = lambda x: x.astimezone(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=Free+AI+class+(Riside)&dates=%s/%s&details=%s' % (f(t), f(t + dt.timedelta(hours=1)), urllib.parse.quote('Join: ' + ZOOM))

import urllib.parse
def page(name, lead, t, agenda, kind):
    n = html.escape(name)
    ag = ''.join('<li style="margin:0 0 6px">%s</li>' % html.escape(a) for a in agenda)
    btn = '<p style="margin:22px 0"><a href="%s" style="background:#E8A317;color:#14213D;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:8px;display:inline-block">Join on Zoom</a></p>' % ZOOM
    cal = '' if kind == 'reminder' else '<p><a href="%s">Add it to your Google Calendar</a></p>' % gcal(t)
    return ('<div style="font-family:Arial,sans-serif;font-size:17px;line-height:1.55;color:#222;max-width:560px">'
      '<p>Hi %s,</p><p>%s</p><p><b>%s</b></p>%s'
      '<p><b>What you will learn</b></p><ul style="padding-left:20px">%s</ul>%s'
      '<p>No experience needed and nothing to prepare. Just click the button a few minutes early.</p>'
      '<p>See you there,<br>Holden and the Riside team</p>'
      '<p style="font-size:13px;color:#777;margin-top:28px">Questions? Just reply to this email. %s</p></div>') % (n, lead, fmt(t), btn if kind == 'reminder' else '<p>We will email you again an hour before it starts, with the Zoom link.</p>' + btn, ag, cal, html.escape(ADDR))

def send(to, subject, body):
    if DRY:
        print('DRY send to', to, '|', subject); return True
    p = json.dumps({'from': FROM, 'to': [to], 'reply_to': REPLY, 'subject': subject, 'html': body}).encode()
    try:
        http('https://api.resend.com/emails', p, {'Authorization': 'Bearer ' + RKEY, 'Content-Type': 'application/json', 'User-Agent': 'riside-class-emails/1.0'})
        return True
    except urllib.error.HTTPError as e:
        print('send failed', e.code, e.read()[:200]); return False

def main():
    if not SKEY or (not RKEY and not DRY):
        print('Secrets not set yet (SUPABASE_SERVICE_KEY, RESEND_API_KEY); nothing sent'); return
    try: st = json.load(open(STATE))
    except Exception: st = None
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=9)).isoformat()
    q = '/rest/v1/signups?select=id,created_at,name,email,slot,source&created_at=gte.%s&order=id' % urllib.parse.quote(since)
    rows = json.loads(http(SB + q, headers={'apikey': SKEY, 'Authorization': 'Bearer ' + SKEY}))
    rows = [r for r in rows if r.get('source') != 'roofing' and not str(r.get('source', '')).startswith('roof') and '@' in (r.get('email') or '')]
    if st is None:  # first run: do not email people who signed up before this system existed
        st = {'welcomed': [r['id'] for r in rows], 'reminded': [r['id'] for r in rows]}
        os.makedirs(os.path.dirname(STATE), exist_ok=True); json.dump(st, open(STATE, 'w')); print('initialised', len(rows)); return
    now = dt.datetime.now(dt.timezone.utc)
    for r in rows:
        created = dt.datetime.fromisoformat(r['created_at'].replace('Z', '+00:00'))
        t = class_time(r['slot'], created)
        if not t: continue
        first = (r['name'].split() or ['there'])[0].title()
        cls = CLASSES.get(t.weekday())
        if not cls: continue
        _, cname, agenda = cls
        if r['id'] not in st['welcomed']:
            body = page(first, 'Thanks for signing up. Your free seat is saved. Your class is:', t, agenda, 'welcome')
            if send(r['email'], 'You are in! Your free AI class is %s' % t.strftime('%A at %-I:%M %p ET'), body):
                st['welcomed'].append(r['id'])
        if r['id'] not in st['reminded'] and t - dt.timedelta(minutes=70) <= now.astimezone(ET) < t:
            body = page(first, 'Your free class starts in about an hour. Here is your Zoom link:', t, agenda, 'reminder')
            if send(r['email'], 'Starting in 1 hour: your free AI class (Zoom link inside)', body):
                st['reminded'].append(r['id'])
        elif r['id'] not in st['reminded'] and t < now.astimezone(ET):
            st['reminded'].append(r['id'])
    json.dump(st, open(STATE, 'w'))
    print('done', len(rows), 'rows')
main()
