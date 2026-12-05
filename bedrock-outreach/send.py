#!/usr/bin/env python3
"""Send today's slice of the queue over SMTP, within the warm-up ramp.

Lead details come from work/leads.json (Actions cache, not public). The repo's
send/ folder holds only SHA-256 hashes of addresses, because the repo is public:
  approved.txt      hash per line: leads reviewed and OK to email (order = send order)
  sent.txt          "hash date" per line
  suppress.txt      hash of an email or of "@domain": never contact (opt-outs, bounces)
  ramp_start.txt    date of the first real send (YYYY-MM-DD)
Env: SMTP_HOST SMTP_PORT SMTP_USER SMTP_PASS FROM_ADDR FOOTER_ADDRESS [DRY_RUN=1] [MAX_TODAY]
"""
import datetime as dt, hashlib, json, os, random, smtplib, ssl, sys, time
from email.message import EmailMessage
from email.utils import formataddr, make_msgid, formatdate
sys.path.insert(0, os.path.dirname(__file__))
import compose

ST = sys.argv[1] if len(sys.argv) > 1 else "state"
IMG = sys.argv[2] if len(sys.argv) > 2 else "img"
# warm-up: per-day cap by days since first send
RAMP = [(3, 20), (7, 30), (14, 50), (21, 80), (28, 120), (10**6, 150)]


def cap(start):
    days = (dt.date.today() - start).days
    for until, n in RAMP:
        if days < until: return n


def h(x): return hashlib.sha256(x.strip().lower().encode()).hexdigest()


def lines(p):
    p = os.path.join(ST, p)
    return [l.split() for l in open(p) if l.strip() and not l.startswith("#")] if os.path.exists(p) else []


def suppressed(email, sup):
    e = email.lower(); return h(e) in sup or h("@" + e.split("@")[1]) in sup


def main():
    dry = os.environ.get("DRY_RUN") == "1"
    leads = {h(L["email"]): L for L in json.load(open(os.path.join(IMG, "leads.json")))}
    approved = [x[0] for x in lines("approved.txt")]
    queue = [leads[a] for a in approved if a in leads]
    sent = {x[0]: x[1] for x in lines("sent.txt")}
    sup = {x[0] for x in lines("suppress.txt")}
    sent_domains = {x[2] for x in lines("sent.txt") if len(x) > 2}
    rs = os.path.join(ST, "ramp_start.txt")
    start = dt.date.fromisoformat(open(rs).read().strip()) if os.path.exists(rs) else dt.date.today()
    today = dt.date.today().isoformat()
    n_today = sum(1 for v in sent.values() if v[:10] == today)
    limit = min(cap(start), int(os.environ.get("MAX_TODAY", 10**6))) - n_today
    todo = []
    for L in queue:
        dh = h("@" + L["email"].split("@")[1])
        if h(L["email"]) in sent or suppressed(L["email"], sup) or dh in sent_domains: continue
        todo.append(L); sent_domains.add(dh)
    todo = todo[:max(limit, 0)]
    tick = open(os.path.join(ST, "tick.txt")).read().strip() if os.path.exists(os.path.join(ST, "tick.txt")) else ""
    test_to = tick[5:].strip() if tick.startswith("test:") else ""
    if test_to:  # one test message: first approved lead's email, sent to our own inbox, logs nothing
        todo = [dict(todo[0] if todo else queue[0], email=test_to)]
    print(f"cap {cap(start)}, already today {n_today}, sending {len(todo)}, dry={dry}")
    if not todo: return
    frm = os.environ["FROM_ADDR"]
    srv = None
    if not dry:
        port = int(os.environ.get("SMTP_PORT", "465"))
        if port == 465: srv = smtplib.SMTP_SSL(os.environ["SMTP_HOST"], port, context=ssl.create_default_context())
        else:
            srv = smtplib.SMTP(os.environ["SMTP_HOST"], port); srv.starttls(context=ssl.create_default_context())
        srv.login(os.environ["SMTP_USER"], os.environ["SMTP_PASS"])
    for L in todo:
        m = compose.build(L)
        msg = EmailMessage()
        msg["From"] = formataddr((compose.FROM_NAME, frm)); msg["To"] = L["email"]
        msg["Reply-To"] = compose.REPLY_TO; msg["Subject"] = m["subject"]
        msg["Date"] = formatdate(localtime=False); msg["Message-ID"] = make_msgid(domain=frm.split("@")[1])
        msg["List-Unsubscribe"] = f"<{m['unsub']}>"
        msg.set_content(m["text"])
        msg.add_alternative(m["html"], subtype="html")
        ip = os.path.join(IMG, "img", L["image"]) if L.get("image") else ""
        if ip and os.path.exists(ip):
            msg.get_payload()[1].add_related(open(ip, "rb").read(), "image", "jpeg", cid="<roofimg>")
        if dry:
            print("DRY", m["subject"])
        else:
            try:
                srv.send_message(msg)
            except smtplib.SMTPRecipientsRefused:
                sup.add(h(L["email"])); print("refused"); continue
            if not test_to: time.sleep(random.uniform(45, 120))  # spread out, look like a person not a blast
        if not dry and not test_to:
            with open(os.path.join(ST, "sent.txt"), "a") as f:
                f.write(f"{h(L['email'])} {dt.datetime.utcnow().isoformat(timespec='seconds')} {h('@' + L['email'].split('@')[1])}\n")
    if srv: srv.quit()
    if not os.path.exists(rs) and not dry and not test_to: open(rs, "w").write(today)
    open(os.path.join(ST, "suppress.txt"), "w").write("\n".join(sorted(sup)) + "\n")


if __name__ == "__main__":
    main()
