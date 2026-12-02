#!/usr/bin/env python3
"""Build the email (subject, plain text, simple HTML) for one lead.
Plain and helpful on purpose: a short note, the aerial + illustration, three
practical roof checks, and a soft offer. No damage claims.
"""
import json, os, urllib.parse

FOOTER_ADDRESS = os.environ.get("FOOTER_ADDRESS", "")  # required before any send
FROM_NAME = "Bedrock Roof"
REPLY_TO = os.environ.get("REPLY_TO", "hello@bedrockroof.com")
COLD = {"AK","CO","CT","DE","IA","ID","IL","IN","KS","MA","MD","ME","MI","MN","MO","MT","ND","NE","NH","NJ","NY","OH","PA","RI","SD","UT","VT","WA","WI","WV","WY"}


def tips(state):
    if state in COLD:
        return ["Drains and scuppers: make sure they're clear before hard freezes. Ice at a blocked drain is the most common cause of winter ponding and leaks.",
                "Snow load: after a big storm, drifts pile up next to parapets and rooftop units. Watch for new ceiling stains or doors that start to stick.",
                "Seams and flashing around HVAC units and vents: that's where most commercial roof leaks start, and they're cheap to fix early."]
    return ["Standing water: if water is still sitting on the roof 48 hours after rain, that ponding shortens a membrane's life quickly.",
            "Drains and scuppers: leaves and debris build up over fall. A clogged drain is a cheap fix that prevents expensive leaks.",
            "Seams and flashing around HVAC units and vents: that's where most commercial roof leaks start, and they're cheap to fix early."]


def link(L):
    q = urllib.parse.urlencode({"utm_source": "email", "utm_medium": "outreach",
                                "utm_campaign": "commercial-" + L.get("batch", "b1"), "utm_content": "aerial-v1"})
    return f"https://bedrockroof.com/commercial-roofing/?{q}"


def unsub_mailto(L):
    return "mailto:%s?%s" % (REPLY_TO, urllib.parse.urlencode({"subject": "unsubscribe", "body": f"Please remove {L['email']}"}, quote_via=urllib.parse.quote))


def build(L):
    if not FOOTER_ADDRESS: raise SystemExit("FOOTER_ADDRESS not set")
    where = L["street"] or "your building"
    city = L["city"]
    subject = f"A few roof notes for {L['street']}" if L["street"] else f"A few roof notes for your {city} building"
    sq = f"about {int(L['sqft']):,} sq ft" if L.get("sqft") else "this size"
    t = tips(L["state"])
    greet = f"Hi {L['business']} team," if L.get("business") else "Hi there,"
    text = f"""{greet}

We're Bedrock Roof. We help commercial building owners get honest roof inspections and quotes from local roofers, and we came across {where} in {city} while looking at public aerial photos. We put that photo below next to an illustration of the same building with a new white membrane roof. To be clear, we can't tell your roof's condition from a photo, and the second image is only an illustration.

A commercial roof of {sq} is a big asset, and a few minutes of checking each season heads off most expensive surprises:

1. {t[0]}
2. {t[1]}
3. {t[2]}

If you'd ever like a second opinion, we can set up a free, no-obligation inspection with a local commercial roofer. Just reply to this email, or use {link(L)}

And if someone else looks after the building, we'd be grateful if you passed this along.

Thanks,
The Bedrock Roof team
bedrockroof.com

--
Aerial photo: USDA NAIP imagery (public domain). The right-hand image is an illustration, not a photo of work done.
Bedrock Roof, {FOOTER_ADDRESS}
Don't want to hear from us? Reply "unsubscribe" and we won't email you again.
"""
    img = '<p><img src="cid:roofimg" alt="Left: public aerial photo of the building. Right: illustration of a new white roof." width="560" style="max-width:100%;height:auto;border:0"></p>' if L.get("image") else ""
    tips_html = "".join(f"<li style='margin-bottom:6px'>{x}</li>" for x in t)
    html = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.5;color:#222;max-width:600px">
<p>{greet}</p>
<p>We're Bedrock Roof. We help commercial building owners get honest roof inspections and quotes from local roofers, and we came across {where} in {city} while looking at public aerial photos. We put that photo below next to an illustration of the same building with a new white membrane roof. To be clear, we can't tell your roof's condition from a photo, and the second image is only an illustration.</p>
{img}
<p>A commercial roof of {sq} is a big asset, and a few minutes of checking each season heads off most expensive surprises:</p>
<ol>{tips_html}</ol>
<p>If you'd ever like a second opinion, we can set up a free, no-obligation inspection with a local commercial roofer. Just reply to this email, or <a href="{link(L)}">request one here</a>.</p>
<p>And if someone else looks after the building, we'd be grateful if you passed this along.</p>
<p>Thanks,<br>The Bedrock Roof team<br><a href="https://bedrockroof.com/?utm_source=email&utm_medium=outreach&utm_campaign=commercial-{L.get("batch","b1")}&utm_content=signature">bedrockroof.com</a></p>
<p style="font-size:12px;color:#777;border-top:1px solid #ddd;padding-top:8px">Aerial photo: USDA NAIP imagery (public domain). The right-hand image is an illustration, not a photo of work done.<br>
Bedrock Roof, {FOOTER_ADDRESS}<br>
Don't want to hear from us? Reply "unsubscribe" or <a href="{unsub_mailto(L)}">click here</a> and we won't email you again.</p>
</div>"""
    return {"subject": subject, "text": text, "html": html, "unsub": unsub_mailto(L)}


if __name__ == "__main__":
    import sys
    L = json.load(open(sys.argv[1]))[int(sys.argv[2]) if len(sys.argv) > 2 else 0]
    m = build(L); print(m["subject"]); print(m["text"])
