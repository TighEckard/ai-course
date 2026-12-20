#!/usr/bin/env python3
"""Builds /ai-classes/<slug>/ pages for New Zealand cities and larger towns (curated CITIES list, GeoNames data via pip geonamescache).
Usage: python3 -I scripts/build_nz_cities.py NZ [limit]. Idempotent; never touches existing pages except sitemap.xml append.
Each page gets real local data: population, region, time zone, class times converted to local time, nearby cities by distance."""
import re, os, sys, math, html, datetime, unicodedata
from zoneinfo import ZoneInfo
import geonamescache
e=lambda x:html.escape(x,quote=True)
CC=sys.argv[1]; LIMIT=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2].isdigit() else 10**6; FORCE='--force' in sys.argv
ONLY=[a[7:].split(',') for a in sys.argv if a.startswith('--only=')]; ONLY=ONLY[0] if ONLY else None
CFG={'NZ':dict(name='New Zealand',slug='new-zealand',price='US$46 a month (the New Zealand dollar price moves with the exchange rate)',
  regions={'E7':('Auckland','nz'),'E8':('Bay of Plenty','nz'),'E9':('Canterbury','nz'),'F1':('Gisborne','nz'),'F2':("Hawke's Bay",'nz'),'F3':('Manawatu-Whanganui','nz'),'F4':('Marlborough','nz'),'F5':('Nelson','nz'),'F6':('Northland','nz'),'F7':('Otago','nz'),'F8':('Southland','nz'),'F9':('Taranaki','nz'),'G1':('Waikato','nz'),'G2':('Wellington','nz')},
  scams=[('NZ Post and parcel texts.','A text says a parcel is held and asks for a small redelivery fee. Do not tap the link. Check on the NZ Post website or app yourself, and forward the text for free to 7726, the number run by the Department of Internal Affairs for reporting spam and scam texts.'),('Inland Revenue and bank messages.','Emails and texts claim you are owed a refund or that your account is locked and ask you to log in. Type the address of your bank or Inland Revenue yourself, and never share a password or a one-time code with anyone who contacts you.'),('Tech support calls.','A caller says they are from your internet provider or Microsoft, that your connection will be cut off or your computer has a virus, and asks to connect to it. Hang up. Real providers do not ask for remote access to your computer out of the blue.'),('Fake invoices and bank change requests.','An email arrives that looks like it is from a tradesperson or a family member and asks you to pay into a new bank account. Ring them on a number you already have before you send any money.'),('"Hi Mum" messages.','A text or WhatsApp from an unknown number says it is your child with a new phone and needs money urgently. Ring your child on the number you already have before sending anything.'),('Fake AI voices.','Scammers can copy a voice from a short clip. If a call sounds like someone you know but asks for money, call them back on a number you trust and agree a family code word.')],
  help=[('Report scams.','Report scams to Netsafe (netsafe.org.nz, 0508 638 723), which gives free help. If you have lost money, tell your bank straight away.'),('SeniorNet.','SeniorNet is a New Zealand network of learning centres where older people get friendly computer and phone lessons. Look for a centre near {c} at seniornet.nz.')])}
cfg=CFG[CC]
_police='Call 111 if someone is in danger or it is happening now. To report a crime that is not an emergency, call 105 or report online at police.govt.nz.'
NATION={k:dict(health='your GP and Health New Zealand | Te Whatu Ora (Healthline is free on 0800 611 116)',reg='the NZ Transport Agency Waka Kotahi (for driver licences and vehicle registration)',cons='Consumer Protection (consumerprotection.govt.nz)',txt='texts and emails pretending to be from Inland Revenue, NZ Post, Work and Income or your bank',age=('Age Concern New Zealand','https://www.ageconcern.org.nz','Age Concern'),police=_police,cons_url='consumerprotection.govt.nz') for k in ('nz',)}
CONS={'nz':'Consumer Protection (<a href="https://www.consumerprotection.govt.nz" rel="noopener">consumerprotection.govt.nz</a>) explains your rights when a business will not fix a problem, and your local Citizens Advice Bureau (cab.org.nz, 0800 367 222) gives free advice. Tenants can also use Tenancy Services (tenancy.govt.nz).'}
FRAUD={'nz':'Report scams and online fraud to Netsafe (netsafe.org.nz), and report fraud to the Police on 105. Tell your bank straight away if you have sent money.'}
CITIES=['Auckland','Christchurch','Wellington','Hamilton','Tauranga','Dunedin','Lower Hutt','Palmerston North','New Plymouth','Hastings','Napier','Rotorua','Porirua','Invercargill','Nelson','Whangarei','Whanganui','Upper Hutt','Gisborne','Rolleston','Paraparaumu','Blenheim','Timaru','Masterton','Taupo']
def slugify(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')
gc=geonamescache.GeonamesCache()
cities=[c for c in gc.get_cities().values() if c['countrycode']==CC and c['population']>=25000 and c['admin1code'] in cfg['regions'] and c['name'] in CITIES]
cities.sort(key=lambda c:-c['population'])
seen={}
for c in cities:
    rn,ra=cfg['regions'][c['admin1code']]
    c['region'],c['ra']=rn,ra
    c['slug']='%s-nz'%slugify(c['name'])
cities=[c for i,c in enumerate(cities) if c['slug'] not in {d['slug'] for d in cities[:i]}]
tpl=open('ai-classes/beaumont-tx/index.html').read()
head_style=re.search(r'<link rel="icon".*?</head>',tpl,re.S).group(0)  # icons, fonts, style
head_style=re.sub(r'<script type="application/ld\+json">.*?</script>','',head_style,flags=re.S)  # drop the template city's own JSON-LD so each page only carries its own
foot=tpl[tpl.index('</main>'):]
def hav(a,b):
    p=math.pi/180; dl=(b['longitude']-a['longitude'])*p; x=math.sin((b['latitude']-a['latitude'])*p/2)**2+math.cos(a['latitude']*p)*math.cos(b['latitude']*p)*math.sin(dl/2)**2
    return 12742*math.asin(math.sqrt(x))
ref=datetime.datetime(2027,1,12,19,0,tzinfo=ZoneInfo('America/New_York'))  # a Tuesday, standard time
def local_times(tz):
    z=ZoneInfo(tz); rows=[]
    for day,h,m,off in (('Tuesday',19,0,0),('Thursday',19,0,2)):
        d=(ref+datetime.timedelta(days=off)).replace(hour=h,minute=m).astimezone(z)
        t=d.strftime('%-I:%M %p').replace(':00','').lower()
        t={'12 am':'midnight','12 pm':'midday'}.get(t,t)
        shifted=d.strftime('%A')!=(ref+datetime.timedelta(days=off)).strftime('%A')
        rows.append((day,t,d.strftime('%A') if shifted else ''))
    return rows
def tzname(tz):
    return 'New Zealand time, NZDT in summer and NZST in winter'
LIB={'auckland-nz':'Auckland Libraries','christchurch-nz':'Christchurch City Libraries','wellington-nz':'Wellington City Libraries','hamilton-nz':'Hamilton City Libraries','tauranga-nz':'Tauranga City Libraries','dunedin-nz':'Dunedin Public Libraries','lower-hutt-nz':'Hutt City Libraries','upper-hutt-nz':'Upper Hutt City Library','palmerston-north-nz':'Palmerston North City Library','new-plymouth-nz':'Puke Ariki Library','napier-nz':'Napier Libraries','hastings-nz':'Hastings District Libraries','rotorua-nz':'Rotorua Library','porirua-nz':'Porirua Libraries','invercargill-nz':'Invercargill City Libraries','nelson-nz':'Nelson Public Libraries','whangarei-nz':'Whangarei District Libraries','whanganui-nz':'Whanganui District Library','masterton-nz':'Masterton District Library','timaru-nz':'Timaru District Libraries'}
NOTES={'auckland-nz':'Auckland is the largest city in New Zealand, built around two harbours on the North Island.','christchurch-nz':'Christchurch is the largest city on the South Island and the main city of Canterbury.','wellington-nz':'Wellington is the capital of New Zealand, on the southern tip of the North Island.','hamilton-nz':'Hamilton is the main city of the Waikato and sits on the Waikato River.','tauranga-nz':'Tauranga is a port city on the Bay of Plenty coast.','dunedin-nz':'Dunedin is the main city of Otago, built around Otago Harbour and known for its Scottish heritage.','lower-hutt-nz':'Lower Hutt is a Wellington region city in the Hutt Valley, just north-east of Wellington.','palmerston-north-nz':'Palmerston North is the main city of the Manawatu and home to Massey University.','new-plymouth-nz':'New Plymouth sits on the Taranaki coast beneath Mount Taranaki.','napier-nz':'Napier is a Hawke\'s Bay city known for its Art Deco buildings.','hastings-nz':'Hastings is a Hawke\'s Bay city in a major fruit and wine growing area.','rotorua-nz':'Rotorua is known for its geothermal activity and Maori culture.','porirua-nz':'Porirua is a coastal city just north of Wellington.','invercargill-nz':'Invercargill is the main city of Southland and the southernmost city in New Zealand.','nelson-nz':'Nelson is a sunny city at the top of the South Island, beside Tasman Bay.','whangarei-nz':'Whangarei is the largest city in Northland.','whanganui-nz':'Whanganui sits on the Whanganui River on the west coast of the lower North Island.','taupo-nz':'Taupo sits on the shore of Lake Taupo in the central North Island.','gisborne-nz':'Gisborne is on the east coast of the North Island and is one of the first cities in the world to see the sunrise.','blenheim-nz':'Blenheim is the main town of Marlborough, New Zealand\'s largest wine region.','masterton-nz':'Masterton is the main town of the Wairarapa, east of Wellington.','timaru-nz':'Timaru is a port city in South Canterbury.','paraparaumu-nz':'Paraparaumu is on the Kapiti Coast, north of Wellington.','rolleston-nz':'Rolleston is a fast-growing town in the Selwyn district, south-west of Christchurch.'}
POOL=['Explain in plain words how to book a GP appointment, and when to call Healthline instead. Tell me what I should have ready before I ring.','I am choosing between two fibre internet plans in {n}. Ask me about my usage, then compare them in a simple table.','Help me write a polite email to my landlord or property manager in {n} about a repair that has not been done.','I got a text that looks like it is from Inland Revenue, NZ Post or my bank. I will paste it with my details removed. Is it likely a scam?','Plan a relaxed day trip from {n} for someone who does not like long drives. Ask me my interests first.','Help me make a monthly budget. I will describe my NZ Superannuation income, bills and spending and you ask what is missing.','Explain the difference between NZ Superannuation and KiwiSaver in simple terms, and tell me what to double-check with Work and Income.','Write a friendly note inviting my neighbours in {n} to a small get-together.','Help me prepare questions for my next GP or specialist appointment about a medication I take.','Teach me, one small step at a time, how to video call my family from my phone.']
import hashlib
def ranks(c,live):
    reg=[x for x in cities if x['region']==c['region']]; reg.sort(key=lambda x:-x['population'])
    return reg.index(c)+1,len(reg)
today=datetime.date.today().isoformat(); sm=open('sitemap.xml').read(); smadd=''; made=0
os.makedirs('ai-classes/'+cfg['slug'],exist_ok=True)
GUIDES=[('is-ai-safe-to-use','Is AI Safe to Use?'),('what-is-chatgpt','What Is ChatGPT?'),('how-to-spot-an-ai-scam-text','How to Spot an AI Scam Text'),('free-ai-classes-for-beginners-online','Free AI Classes for Beginners Online: 6 Ways to Start Today'),('what-to-expect-in-your-first-live-ai-class','What to Expect in Your First Live AI Class')]
todo=[c for c in cities if FORCE or not os.path.exists('ai-classes/'+c['slug'])][:LIMIT]
live=[c for c in cities if os.path.exists('ai-classes/'+c['slug']) or c in todo]
SC=lambda ra:[x for x in cfg['scams'] if not (x[0].startswith('Toll') and ra not in ('nsw','vic','qld'))]
for c in cities:
    if made>=LIMIT: break
    d=c['slug']
    if ONLY is not None and d not in ONLY: continue
    if os.path.exists('ai-classes/'+d) and not FORCE and ONLY is None: continue
    n,r,pop,tz=c['name'],c['region'],c['population'],c['timezone']
    same=(n==r); nr=n if same else '%s, %s'%(n,r)  # capital cities sharing the region name: no 'Nelson, Nelson'; say 'the Nelson region'
    rr=('the %s region'%r) if same else r
    near=sorted((x for x in live if x is not c),key=lambda x:hav(c,x))[:6]
    ptxt='about {:,}'.format(round(pop,-3))
    rows=local_times(tz); tn=tzname(tz)
    trs=''.join('<tr><td>%s</td><td>%s%s</td></tr>'%(day+' (7 pm US Eastern)',t,(' (%s local time)'%nd if nd else '')) for day,t,nd in rows)
    title='Free AI Classes for Adults in %s (Online)'%nr
    desc="Free live AI class for adults in %s. Online on Zoom, small groups, no experience needed. Class times shown in your local time."%nr
    url='https://riside.com/ai-classes/%s/'%d
    faq=[('Are the classes in person in %s?'%n,'No. Classes are live on Zoom, so you join from home in %s on a phone, tablet or computer. Groups are small so you can ask questions out loud.'%n),
         ('What does it cost?','Your first class is free. After that, membership is %s, locked in for as long as you stay.'%cfg['price']),
         ('What time are classes in %s?'%n,'Our regular classes run Tuesday and Thursday at 7 pm US Eastern time. In %s that is %s on %s and %s on %s, so most people in %s join a daytime class. Times shift by an hour when clocks change in the US or New Zealand, and the sign-up form converts them to your device.'%(n,rows[0][1],rows[0][2] or 'Tuesday',rows[1][1],rows[1][2] or 'Thursday',n)),
         ('Do I need experience?','No. If you can open a web page, you can start. Our first six weeks are made for beginners.')]
    ld=[{"@context":"https://schema.org","@type":"Course","name":"Everyday AI for Adults (live online, for learners in %s)"%nr,"description":"A free first class, then a weekly live beginner class on ChatGPT, Claude and Gemini. Taught on Zoom in groups of 12 or fewer.","provider":{"@id":"https://riside.com/#org"},"educationalLevel":"Beginner","inLanguage":"en","offers":{"@type":"Offer","category":"Free first class, then a monthly membership","price":"0","priceCurrency":"USD","url":"https://riside.com/#reserve","availability":"https://schema.org/InStock"},"hasCourseInstance":{"@type":"CourseInstance","courseMode":"online","courseWorkload":"PT1H","instructor":{"@type":"Person","name":"Holden Eckard"}}},
        {"@context":"https://schema.org","@type":"WebPage","name":"AI Classes for Adults in %s"%nr,"description":desc,"url":url,"inLanguage":"en","publisher":{"@id":"https://riside.com/#org"}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://riside.com/"},{"@type":"ListItem","position":2,"name":"Classes by city","item":"https://riside.com/ai-classes/"},{"@type":"ListItem","position":3,"name":cfg['name'],"item":"https://riside.com/ai-classes/%s/"%cfg['slug']},{"@type":"ListItem","position":4,"name":nr,"item":url}]}]
    import json
    li=''.join('<li><a href="/ai-classes/%s/">%s</a> <small>(%d km)</small></li>'%(x['slug'],e(x['name'] if x['name']==x['region'] else '%s, %s'%(x['name'],x['region'])),round(hav(c,x))) for x in near)
    sc=''.join('<li><b>%s</b> %s</li>'%s for s in cfg['scams'])
    hp=''.join('<li><b>%s</b> %s</li>'%(a,b.format(c=e(n))) for a,b in cfg['help'])
    fq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(e(q),e(a)) for q,a in faq)
    pv=NATION[c['ra']]; rk,nreg=ranks(c,live)
    bigger=[x for x in live if x['population']>pop*1.5 and x['region']==c['region'] and x is not c]
    big=min(bigger,key=lambda x:hav(c,x)) if bigger else None
    gl=[]
    if d in NOTES: gl.append(NOTES[d])
    gl.append(('%s is the only place in %s that we cover so far.'%(e(n),e(rr)) if nreg==1 else '%s is the largest of the %d places in %s that we cover.'%(e(n),nreg,e(rr)) if rk==1 else '%s is number %d of the %d places in %s that we cover, ranked by size.'%(e(n),rk,nreg,e(rr))))
    if big and hav(c,big)<900: gl.append('The nearest larger place in %s is <a href="/ai-classes/%s/">%s</a>, about %d km away.'%(e(rr),big['slug'],e(big['name']),round(hav(c,big))))
    elif rk>1: gl.append('Its nearest cities of similar size are listed at the bottom of this page.')
    gl.append('Class times convert to your local time (%s) so you never have to do the math.'%tn)
    lib=LIB.get(d)
    gl.append(('Free computer help is available at %s and other branches.'%lib) if lib else 'Ask your local public library branch about free computer help and Wi-Fi.')
    glance='<h2>%s at a glance</h2><ul class="loc">%s</ul>'%(e(n),''.join('<li>%s</li>'%g for g in gl))
    k=int(hashlib.md5(d.encode()).hexdigest(),16)
    pool=[POOL[(k+i*3)%len(POOL)] for i in range(3)]
    pool=list(dict.fromkeys(pool))
    while len(pool)<3: pool.append(POOL[(k+len(pool)*7+1)%len(POOL)]); pool=list(dict.fromkeys(pool))
    pr=''.join('<div class="prompt"><small>Copy and paste</small><p>%s</p></div>'%e(q.format(n=n,r=r,reg=pv['reg'],health=pv['health'])) for q in pool)
    sc2=[SC(c['ra'])[(k+i*2)%len(SC(c['ra']))] for i in range(3)]
    sc2=list(dict.fromkeys(sc2))
    sc2+= [x for x in SC(c['ra']) if x not in sc2][:3-len(sc2)]
    sc2=sc2+[('Fake official messages.','Watch for %s. Do not click links in unexpected messages. Go to the official website by typing its address yourself.'%pv['txt'])]
    sc=''.join('<li><b>%s</b> %s</li>'%s for s in sc2)
    hp2=[(a,b) for a,b in cfg['help'] if not a.startswith('Public library')]
    hp2.insert(0,('Public library.',('Free computer help, classes and Wi-Fi are available at %s. '%lib if lib else 'Most public libraries near %s offer free computer help, classes and Wi-Fi. '%n)+'Ask at the front desk what is offered.'))
    hp2.insert(1,(pv['age'][2]+'.','%s is a national organisation that supports older people (<a href="%s" rel="noopener">website</a>) and can point you to seniors programs and IT help near {c}.'%(pv['age'][0],pv['age'][1])))
    hp2.insert(2,('Advice on consumer problems.',CONS[c['ra']]))
    hp2.insert(3,('Where to report fraud.',FRAUD[c['ra']]))
    hp2.append(('Reporting and official services.','%s For health services see %s, for driving and vehicle services see %s, and for consumer problems contact %s.'%(pv['police'],pv['health'],pv['reg'],pv['cons'])))
    hp=''.join('<li><b>%s</b> %s</li>'%(a,b.format(c=e(n))) for a,b in hp2)
    page=('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s | Riside</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s"><meta name="robots" content="index,follow,max-image-preview:large">\n<meta property="og:type" content="website"><meta property="og:site_name" content="Riside Learning"><meta property="og:title" content="%s | Riside"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="https://riside.com/images/og-image.jpg?v=2">\n<meta name="twitter:card" content="summary_large_image">\n'%(e(title),e(desc),url,e(title),e(desc),url)
      +head_style[:head_style.index('</head>')].replace('\n','',0).split('\n',0)[0]
      +'<script type="application/ld+json">%s</script></head>'%json.dumps(ld)
      +'<body><div class="wrap"><header><a class="logo" href="/" aria-label="Riside Learning">riside<i class="sun"></i><small>learning</small></a><nav><a href="/guides/">Guides</a><a href="/?src=city-hub#reserve">Free class</a></nav></header><main>'
      +'<p class="crumb"><a href="/">Home</a> / <a href="/ai-classes/">Classes by city</a> / <a href="/ai-classes/%s/">%s</a> / %s</p>'%(cfg['slug'],cfg['name'],e(nr))
      +'<article><h1>AI Classes Near Me in %s: Free Live Online Class for Adults</h1>'%e(nr)
      +'<p class="lede">%s is home to %s people in %s, %s. If you live there, you can join a small live class that teaches everyday AI in plain words. Your first class is free and everything happens on Zoom from home.</p>'%(e(n),ptxt,e(rr),cfg['name'])
      +'<div class="cta"><h2>Reserve a free seat</h2><p>One hour, small group, no experience needed.</p><a class="btn" href="/?src=city-%s#reserve">Join the free class</a></div>'%d
      +'<p>Looking for AI classes near you? Riside is live and online, so there is nothing to travel to in %s. Join the free first class from home, ask questions out loud, and leave with something you can use the same day. See <a href="/guides/free-ai-classes-for-beginners-online/">free ways to start learning AI</a> or <a href="/guides/what-to-expect-in-your-first-live-ai-class/">what happens in your first class</a>.</p>'%e(n)
      +glance+'<h2>Class times in %s</h2><table><tr><th>Class</th><th>Your time (%s)</th></tr>%s</table><p class="fine">Shown in %s. Prices are in US dollars: %s. Groups hold 12 people, so every question gets answered.</p>'%(e(n),tn,trs,tn,e(cfg['price']))
      +'<h2>What you will learn</h2><p>You will learn to use tools like ChatGPT, Claude and Gemini for real life: understanding a confusing letter, planning a trip, checking whether a message is a scam, and writing a note you are proud of. The best way to learn is to try things on questions from your own day.</p>'
      +'<h2>Try these questions today</h2><p>Paste any of these into ChatGPT, Claude or Gemini:</p>'+pr
      +'<h2>Scams to watch for in %s</h2><ul class="loc">%s</ul>'%(e(n),sc)
      +'<h2>Free help for %s residents</h2><ul class="loc">%s</ul>'%(e(n),hp)
      +'<div class="tip"><b>Good to know.</b> Riside Learning is online, so you do not need to travel anywhere. A phone, tablet or laptop with a camera and internet is all it takes.</div>'
      +'<h2>Common questions</h2>%s'%fq
      +'<div class="cta"><h2>Ready to try it?</h2><p>Join a free live class on Zoom from %s. No sign-up fee.</p><a class="btn" href="/?src=city-%s#reserve">Reserve a free seat</a></div>'%(e(n),d)
      +'<h2>Nearby cities</h2><p class="fine">Browse <a href="/ai-classes/%s/">every %s city page</a>.</p><ul class="related">%s</ul>'%(cfg['slug'],cfg['name'],li)
      +'<h2>More guides</h2><ul class="related">%s</ul></article>'%''.join('<li><a href="/guides/%s/">%s</a></li>'%g for g in GUIDES)
      +foot)
    os.makedirs('ai-classes/'+d,exist_ok=True); open('ai-classes/%s/index.html'%d,'w').write(page); made+=1
    if url not in sm: smadd+='  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.5</priority></url>\n'%(url,today)
# country hub
allc=[c for c in cities if os.path.exists('ai-classes/'+c['slug'])]
byreg={}
for c in allc: byreg.setdefault(c['region'],[]).append(c)
hub=''.join('<h2>%s</h2><ul class="related">%s</ul>'%(rg,''.join('<li><a href="/ai-classes/%s/">%s</a></li>'%(c['slug'],e(c['name'])) for c in sorted(l,key=lambda c:c['name']))) for rg,l in sorted(byreg.items()))
ht='AI Classes in %s: Free Live Online Class for Adults'%cfg['name']
hurl='https://riside.com/ai-classes/%s/'%cfg['slug']
hd=('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s | Riside</title>\n<meta name="description" content="Free live AI classes for adults in %s. Online on Zoom, small groups, no experience needed. Find your city."><link rel="canonical" href="%s"><meta name="robots" content="index,follow">\n'%(e(ht),cfg['name'],hurl)
   +head_style[:head_style.index('</head>')]+'</head><body><div class="wrap"><header><a class="logo" href="/" aria-label="Riside Learning">riside<i class="sun"></i><small>learning</small></a><nav><a href="/guides/">Guides</a><a href="/?src=city-hub#reserve">Free class</a></nav></header><main><p class="crumb"><a href="/">Home</a> / <a href="/ai-classes/">Classes by city</a> / %s</p><article><h1>%s</h1><p class="lede">Riside runs a free live AI class for adults on Zoom. Pick your city to see class times in your own time zone.</p>%s</article></main>'%(cfg['name'],e(ht),hub)
   +foot[foot.index('</main>')+7:])
open('ai-classes/%s/index.html'%cfg['slug'],'w').write(hd)
if hurl not in sm: smadd+='  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>\n'%(hurl,today)
if smadd: open('sitemap.xml','w').write(sm.replace('</urlset>',smadd+'</urlset>'))
print('made',made,'total cities',len(allc))
