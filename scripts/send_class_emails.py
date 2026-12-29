"""Riside show-up sequence, sent from support@riside.com through Resend.
Every 5 min (.github/workflows/class-emails.yml): welcome (right away), day-before, 1 hour before,
"we are live" at start time, and a follow-up after class with the next date to rebook.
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
MEETING_ID, PASSCODE = '879 5907 8499', '209561'
PASS_NOTE = '<p style="background:#f6f1e4;border-radius:8px;padding:10px 14px">If Zoom asks for it, the <b>Meeting ID is %s</b> and the <b>passcode is %s</b>.</p>' % (MEETING_ID, PASSCODE)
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
import urllib.parse

def gcal(t):
    f = lambda x: x.astimezone(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=Free+AI+class+(Riside)&dates=%s/%s&details=%s' % (f(t), f(t + dt.timedelta(hours=1)), urllib.parse.quote('Join: ' + ZOOM + ' (passcode ' + PASSCODE + ')'))

def ocal(t):
    f = lambda x: x.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    return 'https://outlook.live.com/calendar/0/deeplink/compose?path=/calendar/action/compose&rru=addevent&subject=Free+AI+class+(Riside)&startdt=%s&enddt=%s&body=%s' % (f(t), f(t + dt.timedelta(hours=1)), urllib.parse.quote('Join: ' + ZOOM + ' (passcode ' + PASSCODE + ')'))

def next_class(after):
    for k in range(8):
        d = (after + dt.timedelta(days=k)).date()
        if d.weekday() in CLASSES:
            t = dt.datetime(d.year, d.month, d.day, CLASSES[d.weekday()][0], tzinfo=ET)
            if t > after: return t

def p(x): return '<p>%s</p>' % x
def btn(url, label): return '<p style="margin:20px 0"><a href="%s" style="background:#E8A317;color:#14213D;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:8px;display:inline-block">%s</a></p>' % (url, label)
def agenda_html(agenda): return p('<b>What you will learn</b>') + '<ul style="padding-left:20px">%s</ul>' % ''.join('<li style="margin:0 0 6px">%s</li>' % html.escape(a) for a in agenda)
def wrap(inner):
    return ('<div style="font-family:Arial,sans-serif;font-size:17px;line-height:1.55;color:#222;max-width:560px">%s'
            '<p style="font-size:13px;color:#777;margin-top:28px">Questions? Just reply to this email. %s</p></div>') % (inner, html.escape(ADDR))

def build(kind, name, t, agenda, cname):
    n = html.escape(name); when = '<b>%s</b>' % fmt(t); sign = p('See you there,<br>Holden and the Riside team')
    page_link = p('<a href="https://riside.com/your-class/?t=%d">Your class page</a> (countdown, Zoom link, a 2-minute warm-up)' % int(t.timestamp() * 1000))
    cal = p('Add it to your calendar: <a href="%s">Google</a> &middot; <a href="%s">Outlook</a>' % (gcal(t), ocal(t)))
    if kind == 'welcome':
        return ('You are in! Your free AI class is %s' % t.strftime('%A at %-I:%M %p ET'),
            wrap(p('Hi %s,' % n) + p('Thanks for signing up. Your free seat is saved. Your class:') + p(when) +
                 cal + page_link + agenda_html(agenda) +
                 p('No experience needed and nothing to prepare. It is small (12 or fewer), so you will get to ask your own questions.') +
                 p('<b>One quick thing:</b> hit reply and tell us the one thing you would love AI to help you with. We will build it into the class.') +
                 p('We will email you the Zoom link the day before and again an hour before it starts.') + sign))
    if kind == 'daybefore':
        return ('Tomorrow: your free AI class (%s)' % t.strftime('%a %-I:%M %p ET'),
            wrap(p('Hi %s,' % n) + p('Your free class is tomorrow:') + p(when) + btn(ZOOM, 'Zoom link for tomorrow') + PASS_NOTE + page_link + agenda_html(agenda) +
                 p('Have a phone or laptop with the Zoom app (or just a browser). Cannot make it? Reply and we will move you to another time.') + sign))
    if kind == 'hour':
        return ('Starting in 1 hour: your free AI class (Zoom link inside)',
            wrap(p('Hi %s,' % n) + p('Your free class starts in about an hour, at %s.' % t.strftime('%-I:%M %p ET')) + btn(ZOOM, 'Join on Zoom') + PASS_NOTE +
                 p('Tip: click it a few minutes early so you are not rushing. Grab a glass of water and bring one question.') + sign))
    if kind == 'live':
        return ('We are live now: join your free AI class',
            wrap(p('Hi %s,' % n) + p('Class is starting. Click here and come right in, even if you are a few minutes late:') + btn(ZOOM, 'Join the class now') + PASS_NOTE + sign))
    if kind == 'after':
        nt = next_class(t + dt.timedelta(hours=2))
        return ('Thanks for stopping by, or we missed you',
            wrap(p('Hi %s,' % n) + p('If you joined us, thank you, we hope it was useful. If life got in the way, no problem at all.') +
                 p('Our next free class is:') + p('<b>%s</b>' % fmt(nt)) + btn(ZOOM, 'Join the next class') + PASS_NOTE +
                 p('Just reply with "yes" and we will keep your seat. Any questions, reply here and a real person will answer.') + sign))

def send(to, subject, body):
    if DRY:
        print('DRY send to', to, '|', subject); return True
    d = json.dumps({'from': FROM, 'to': [to], 'reply_to': REPLY, 'subject': subject, 'html': body}).encode()
    try:
        http('https://api.resend.com/emails', d, {'Authorization': 'Bearer ' + RKEY, 'Content-Type': 'application/json', 'User-Agent': 'riside-class-emails/1.0'})
        print('sent', subject)
        return True
    except urllib.error.HTTPError as e:
        print('send failed', e.code, e.read()[:200]); return False

def main():
    if not SKEY or (not RKEY and not DRY):
        print('Secrets not set yet (SUPABASE_SERVICE_KEY, RESEND_API_KEY); nothing sent'); return
    kinds = ['welcome', 'daybefore', 'hour', 'live', 'after']
    try: st = json.load(open(STATE))
    except Exception: st = None
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=9)).isoformat()
    q = '/rest/v1/signups?select=id,created_at,name,email,slot,source&created_at=gte.%s&order=id' % urllib.parse.quote(since)
    rows = json.loads(http(SB + q, headers={'apikey': SKEY, 'Authorization': 'Bearer ' + SKEY}))
    rows = [r for r in rows if not str(r.get('source') or '').startswith('roof') and '@' in (r.get('email') or '')]
    if st is None:  # first run: do not email people who signed up before this system existed
        st = {k: [r['id'] for r in rows] for k in kinds}
        os.makedirs(os.path.dirname(STATE), exist_ok=True); json.dump(st, open(STATE, 'w')); print('initialised', len(rows)); return
    for k in kinds: st.setdefault(k, [])
    now = dt.datetime.now(dt.timezone.utc).astimezone(ET)
    M = lambda m: dt.timedelta(minutes=m)
    for r in rows:
        created = dt.datetime.fromisoformat(r['created_at'].replace('Z', '+00:00'))
        t = class_time(r['slot'], created)
        cls = CLASSES.get(t.weekday()) if t else None
        if not cls: continue
        _, cname, agenda = cls
        first = (r['name'].split() or ['there'])[0].title()
        # (kind, window start, window end): send once while now is inside the window
        win = {'welcome': (created.astimezone(ET), t), 'daybefore': (t - M(26 * 60), t - M(22 * 60)),
               'hour': (t - M(75), t - M(5)), 'live': (t - M(3), t + M(12)), 'after': (t + M(90), t + M(24 * 60))}
        for k in kinds:
            if r['id'] in st[k]: continue
            a, b = win[k]
            if now >= b or (k == 'daybefore' and created.astimezone(ET) > a):
                # window missed, or signed up after day-before window opened: never send late
                if k != 'welcome' or now >= b: st[k].append(r['id'])
                continue
            if now < a: continue
            subj, body = build(k, first, t, agenda, cname)
            if send(r['email'], subj, body): st[k].append(r['id'])
    json.dump(st, open(STATE, 'w'))
    print('done', len(rows), 'rows')
import time
if __name__ == '__main__':
    # GitHub's cron is slow and uneven, so each run keeps checking every 2 minutes for up to ~25 minutes
    end = time.time() + int(os.environ.get('LOOP_SECONDS', '1500'))
    while True:
        try: main()
        except Exception as e: print('error', repr(e))
        if time.time() + 120 > end: break
        time.sleep(120)
