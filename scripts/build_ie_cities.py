#!/usr/bin/env python3
"""Builds /ai-classes/<slug>/ pages for Irish towns and cities (curated TOWNS list) from GeoNames data (pip geonamescache).
Usage: python3 -I scripts/build_ie_cities.py IE [limit]. Idempotent; never touches existing pages except sitemap.xml append.
Each page gets real local data: population, region, time zone, class times converted to local time, nearby cities by distance."""
import re, os, sys, math, html, datetime, unicodedata
from zoneinfo import ZoneInfo
import geonamescache
e=lambda x:html.escape(x,quote=True)
CC=sys.argv[1]; LIMIT=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2].isdigit() else 10**6; FORCE='--force' in sys.argv
CFG={'IE':dict(name='Ireland',slug='ireland',price='US$46 a month (roughly 40 to 45 euro, depending on the exchange rate)',
  regions={'L':('Leinster','ie'),'M':('Munster','ie'),'C':('Connacht','ie'),'U':('County Donegal','ie')},
  scams=[('An Post and parcel texts.','A text says a parcel is held and asks for a small redelivery fee. Do not tap the link. Check on the An Post or courier website yourself, and report the text to your mobile provider.'),('Revenue and bank messages.','Emails and texts claim you are owed a tax refund or that your bank account is at risk. Revenue and your bank will not ask you to confirm card details or move money through a link. Log in to MyAccount or your banking app by typing the address yourself.'),('"Hi Mum" messages.','A WhatsApp or text from an unknown number claims to be your child with a new phone and needs money now. Ring your child on the number you already have before sending anything.'),('Bank "safe account" calls.','A caller says your account is under attack and you must move money to a "safe account". Your bank will never ask for this. Hang up and ring the number on the back of your card.'),('Fake investment ads.','Online ads using a famous Irish face promise quick returns from a trading platform. Do not enter your details, and check any firm against the Central Bank of Ireland register before paying anything.'),('Fake AI voices.','Scammers can copy a voice from a short clip. If a call sounds like someone you know but asks for money, call them back on a number you trust and agree a family code word.')],
  help=[('FraudSMART.','FraudSMART (fraudsmart.ie), run by Banking and Payments Federation Ireland, explains current scams in plain words.'),('Health information.','HSE Live (1800 700 700) answers questions about HSE services, and hse.ie explains how to find a GP and what you are entitled to.'),('Public library.','Public libraries across Ireland offer free computer access and help. Ask at the front desk what is on near {c}.')])}
cfg=CFG[CC]
NATION={'ie':dict(health='the HSE',reg='the National Driver Licence Service (NDLS)',cons='the Competition and Consumer Protection Commission (ccpc.ie)',txt='texts and emails pretending to be from the HSE, Revenue, An Post or your bank',age=('Age Action Ireland','ageaction.ie','Age Action Ireland'),police='Call 999 or 112 if someone is in danger or the crime is happening now. To report fraud that is not an emergency, contact your local Garda station.')}
CONS={'ie':'The Competition and Consumer Protection Commission explains your consumer rights at <a href="https://www.ccpc.ie" rel="noopener">ccpc.ie</a>, and Citizens Information (<a href="https://www.citizensinformation.ie" rel="noopener">citizensinformation.ie</a>) gives free, plain advice on everyday problems.'}
FRAUD={'ie':'Report fraud to the Gardaí and tell your bank straight away if you have sent money. FraudSMART (fraudsmart.ie) lists the scams currently going around.'}
TOWNS=['Cork','Limerick','Galway','Waterford','Drogheda','Dundalk','Navan','Bray','Ennis','Carlow','Tralee','Portlaoise','Athlone','Droichead Nua','Letterkenny','Greystones','Kilkenny','Wexford','Naas','Sligo','Cluain Meala','Carrigaline','Tullamore','Swords','Maynooth','Tallaght','Dún Laoghaire','Douglas']
SLUGFIX={'Droichead Nua':'Newbridge','Cluain Meala':'Clonmel'}
BLOCK0={'Brent','Islington','Archway','Bexley','Barking','Sutton','Croydon','Ilford','Enfield Town','Harrow','Tottenham','Saint Peters','City of Westminster'}  # London boroughs and districts, not towns
def slugify(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')
gc=geonamescache.GeonamesCache()
cities=[c for c in gc.get_cities().values() if c['countrycode']==CC and c['population']>=15000 and c['admin1code'] in cfg['regions'] and c['name'] in TOWNS]
for c in cities: c['name']=SLUGFIX.get(c['name'],c['name'])
cities.sort(key=lambda c:-c['population'])
seen={}
for c in cities:
    rn,ra=cfg['regions'][c['admin1code']]
    c['region'],c['ra']=rn,ra
    c['slug']='%s-ie'%slugify(c['name'])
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
    for day,h,m,off in (('Saturday',10,0,4),('Tuesday',19,0,0),('Thursday',19,0,2)):
        d=(ref+datetime.timedelta(days=off)).replace(hour=h,minute=m).astimezone(z)
        t=d.strftime('%-I:%M %p').replace(':00','').lower()
        t={'12 am':'midnight','12 pm':'midday'}.get(t,t)
        shifted=d.strftime('%A')!=(ref+datetime.timedelta(days=off)).strftime('%A')
        rows.append((day,t,d.strftime('%A') if shifted else ''))
    return rows
def tzname(tz):
    return 'Irish time, GMT in winter and IST in summer'
LIB={}
POOL=['Explain in plain words how to book a GP appointment and use {health}, and what I should have ready before I ring.','I am choosing between two broadband and mobile deals in {n}. Ask me about my usage, then compare them in a simple table.','Help me write a polite email to my landlord or housing association in {n} about a repair that has not been done.','I got a text that looks like it is from {reg}. I will paste it with my details removed. Is it likely a scam?','Plan a relaxed day out from {n} by train or bus for someone who does not like long journeys. Ask me my interests first.','Help me make a monthly budget. I will describe my pension, bills and spending and you ask what is missing.','Explain the difference between the State Pension and a private pension in simple terms, and tell me what to double-check with the official service.','Write a friendly note inviting my neighbours in {n} to a small get-together.','Help me prepare questions for my next GP or hospital appointment about a medication I take.','Teach me, one small step at a time, how to video call my family from my phone.']
NOTES={'cork-ie': 'Cork is the largest city in Munster and the second largest in the Republic of Ireland, built around the River Lee in County Cork.', 'limerick-ie': 'Limerick sits on the River Shannon in County Limerick and is the main city of the Mid-West.', 'galway-ie': 'Galway is the main city of Connacht, on Galway Bay in County Galway, and is known for its festivals and its Irish-language culture.', 'waterford-ie': "Waterford, in County Waterford, is Ireland's oldest city and sits on the River Suir.", 'drogheda-ie': 'Drogheda is a port town on the River Boyne in County Louth.', 'dundalk-ie': 'Dundalk is the county town of County Louth, about halfway between Dublin and Belfast.', 'navan-ie': 'Navan is the county town of County Meath, where the Boyne and Blackwater rivers meet.', 'bray-ie': 'Bray is a seaside town in County Wicklow, just south of Dublin, with a DART station.', 'ennis-ie': 'Ennis is the county town of County Clare, on the River Fergus.', 'carlow-ie': 'Carlow is the county town of County Carlow, on the River Barrow.', 'tralee-ie': 'Tralee is the county town of County Kerry and the gateway to the Dingle peninsula.', 'portlaoise-ie': 'Portlaoise is the county town of County Laois.', 'athlone-ie': 'Athlone straddles the River Shannon in County Westmeath, close to the middle of the country.', 'newbridge-ie': 'Newbridge (Droichead Nua) is a County Kildare town on the River Liffey.', 'letterkenny-ie': 'Letterkenny is the largest town in County Donegal.', 'greystones-ie': 'Greystones is a coastal town in County Wicklow with a DART station.', 'kilkenny-ie': 'Kilkenny is the medieval county town of County Kilkenny, on the River Nore.', 'wexford-ie': 'Wexford is the county town of County Wexford, on the south-east coast beside the River Slaney.', 'naas-ie': 'Naas is the county town of County Kildare.', 'sligo-ie': 'Sligo is the county town of County Sligo, in the north-west, beneath Benbulbin.', 'clonmel-ie': 'Clonmel (Cluain Meala) is the county town of County Tipperary, on the River Suir.', 'carrigaline-ie': 'Carrigaline is a large commuter town south of Cork city in County Cork.', 'tullamore-ie': 'Tullamore is the county town of County Offaly.', 'swords-ie': 'Swords is the county town of Fingal, in north County Dublin, close to Dublin Airport.', 'maynooth-ie': 'Maynooth is a County Kildare university town on the Royal Canal.', 'tallaght-ie': 'Tallaght is the county town of South Dublin, at the foot of the Dublin Mountains, with a Luas tram stop and Tallaght University Hospital.', 'dun-laoghaire-ie': 'Dún Laoghaire is a seaside town on the south side of Dublin Bay, with a large harbour, a long pier and a DART station.', 'douglas-ie': 'Douglas is a large suburb on the south side of Cork city, in County Cork, with a well-known shopping centre.'}
import hashlib
def ranks(c,cities):
    reg=[x for x in cities if x['region']==c['region']]; reg.sort(key=lambda x:-x['population'])
    return reg.index(c)+1,len(reg)
today=datetime.date.today().isoformat(); sm=open('sitemap.xml').read(); smadd=''; made=0
os.makedirs('ai-classes/'+cfg['slug'],exist_ok=True)
GUIDES=[('is-ai-safe-to-use','Is AI Safe to Use?'),('what-is-chatgpt','What Is ChatGPT?'),('how-to-spot-an-ai-scam-text','How to Spot an AI Scam Text'),('free-ai-classes-for-beginners-online','Free AI Classes for Beginners Online: 6 Ways to Start Today'),('what-to-expect-in-your-first-live-ai-class','What to Expect in Your First Live AI Class')]
for c in cities:
    if made>=LIMIT: break
    d=c['slug']
    if os.path.exists('ai-classes/'+d) and not FORCE: continue
    n,r,pop,tz=c['name'],c['region'],c['population'],c['timezone']
    near=sorted((x for x in cities if x is not c),key=lambda x:hav(c,x))[:6]
    ptxt='about {:,}'.format(round(pop,-3))
    rows=local_times(tz); tn=tzname(tz)
    trs=''.join('<tr><td>%s</td><td>%s%s</td></tr>'%(day+(' (best fit for Ireland)' if day=='Saturday' else ' evening (US time)'),t,(' (early %s)'%nd if nd else '')) for day,t,nd in rows)
    title='Free AI Classes for Adults in %s, %s (Online)'%(n,r)
    desc="Free live AI class for adults in %s, %s. Online on Zoom, small groups, no experience needed. Class times shown in your local time."%(n,r)
    url='https://riside.com/ai-classes/%s/'%d
    faq=[('Are the classes in person in %s?'%n,'No. Classes are live on Zoom, so you join from home in %s on a phone, tablet or computer. Groups are small so you can ask questions out loud.'%n),
         ('What does it cost?','Your first class is free. After that, membership is %s, locked in for as long as you stay.'%cfg['price']),
         ('What time are classes in %s?'%n,'The Saturday class suits Ireland best: it runs at %s Irish time. The Tuesday and Thursday classes are in the US evening, which falls at %s in Ireland, so most people in %s join on Saturday. Times convert automatically to your device on the sign-up form.'%(rows[0][1],rows[1][1],n)),
         ('Do I need experience?','No. If you can open a web page, you can start. Our first six weeks are made for beginners.')]
    ld=[{"@context":"https://schema.org","@type":"Course","name":"Everyday AI for Adults (live online, for learners in %s, %s)"%(n,r),"description":"A free first class, then a weekly live beginner class on ChatGPT, Claude and Gemini. Taught on Zoom in groups of 12 or fewer.","provider":{"@id":"https://riside.com/#org"},"educationalLevel":"Beginner","inLanguage":"en","offers":{"@type":"Offer","category":"Free first class, then a monthly membership","price":"0","priceCurrency":"USD","url":"https://riside.com/#reserve","availability":"https://schema.org/InStock"},"hasCourseInstance":{"@type":"CourseInstance","courseMode":"online","courseWorkload":"PT1H","instructor":{"@type":"Person","name":"Holden Eckard"}}},
        {"@context":"https://schema.org","@type":"WebPage","name":"AI Classes for Adults in %s, %s"%(n,r),"description":desc,"url":url,"inLanguage":"en","publisher":{"@id":"https://riside.com/#org"}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://riside.com/"},{"@type":"ListItem","position":2,"name":"Classes by city","item":"https://riside.com/ai-classes/"},{"@type":"ListItem","position":3,"name":cfg['name'],"item":"https://riside.com/ai-classes/%s/"%cfg['slug']},{"@type":"ListItem","position":4,"name":"%s, %s"%(n,r),"item":url}]}]
    import json
    li=''.join('<li><a href="/ai-classes/%s/">%s, %s</a> <small>(%d km)</small></li>'%(x['slug'],e(x['name']),e(x['region']),round(hav(c,x))) for x in near)
    sc=''.join('<li><b>%s</b> %s</li>'%s for s in cfg['scams'])
    hp=''.join('<li><b>%s</b> %s</li>'%(a,b.format(c=e(n))) for a,b in cfg['help'])
    fq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(e(q),e(a)) for q,a in faq)
    pv=NATION[c['ra']]; rk,nreg=ranks(c,cities)
    bigger=[x for x in cities if x['population']>pop*1.5 and x['region']==c['region'] and x is not c]
    big=min(bigger,key=lambda x:hav(c,x)) if bigger else None
    gl=[]
    if d in NOTES: gl.append(NOTES[d])
    gl.append(('%s is the only place in %s that we cover so far.'%(e(n),e(r)) if nreg==1 else '%s is the largest of the %d places in %s that we cover.'%(e(n),nreg,e(r)) if rk==1 else '%s is number %d of the %d places in %s that we cover, ranked by size.'%(e(n),rk,nreg,e(r))))
    if big and hav(c,big)<400: gl.append('The nearest larger place in %s is <a href="/ai-classes/%s/">%s</a>, about %d km away.'%(e(r),big['slug'],e(big['name']),round(hav(c,big))))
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
    sc2=[cfg['scams'][(k+i*2)%len(cfg['scams'])] for i in range(3)]
    sc2=list(dict.fromkeys(sc2))
    sc2+= [x for x in cfg['scams'] if x not in sc2][:3-len(sc2)]
    sc2=sc2+[('Fake official messages.','Watch for %s. Do not click links in unexpected messages. Go to the official website by typing its address yourself.'%pv['txt'])]
    sc=''.join('<li><b>%s</b> %s</li>'%s for s in sc2)
    hp2=[(a,b) for a,b in cfg['help'] if not a.startswith('Public library')]
    hp2.insert(0,('Public library.',('Free computer help, classes and Wi-Fi are available at %s. '%lib if lib else 'Most public libraries near %s offer free computer help, classes and Wi-Fi. '%n)+'Ask at the front desk what is offered.'))
    hp2.insert(1,(pv['age'][2]+'.','%s offers free information and digital skills training for older people (%s), including help with phones and computers near {c}.'%(pv['age'][0],pv['age'][1])))
    hp2.insert(2,('Advice on consumer problems.',CONS[c['ra']]))
    hp2.insert(3,('Where to report fraud.',FRAUD[c['ra']]))
    hp2.append(('Reporting and official services.','%s For health services see %s, for driving and vehicle services see %s, and for consumer problems contact %s.'%(pv['police'],pv['health'],pv['reg'],pv['cons'])))
    hp=''.join('<li><b>%s</b> %s</li>'%(a,b.format(c=e(n))) for a,b in hp2)
    page=('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s | Riside</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s"><meta name="robots" content="index,follow,max-image-preview:large">\n<meta property="og:type" content="website"><meta property="og:site_name" content="Riside Academy"><meta property="og:title" content="%s | Riside"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="https://riside.com/images/og-image.jpg?v=2">\n<meta name="twitter:card" content="summary_large_image">\n'%(e(title),e(desc),url,e(title),e(desc),url)
      +head_style[:head_style.index('</head>')].replace('\n','',0).split('\n',0)[0]
      +'<script type="application/ld+json">%s</script></head>'%json.dumps(ld)
      +'<body><div class="wrap"><header><a class="logo" href="/" aria-label="Riside Academy">riside<i class="sun"></i></a><nav><a href="/guides/">Guides</a><a href="/?src=city-hub#reserve">Free class</a></nav></header><main>'
      +'<p class="crumb"><a href="/">Home</a> / <a href="/ai-classes/">Classes by city</a> / <a href="/ai-classes/%s/">%s</a> / %s, %s</p>'%(cfg['slug'],cfg['name'],e(n),e(r))
      +'<article><h1>AI Classes Near Me in %s, %s: Free Live Online Class for Adults</h1>'%(e(n),e(r))
      +'<p class="lede">%s is home to %s people in %s, %s. If you live there, you can join a small live class that teaches everyday AI in plain words. Your first class is free and everything happens on Zoom from home.</p>'%(e(n),ptxt,e(r),cfg['name'])
      +'<div class="cta"><h2>Reserve a free seat</h2><p>One hour, small group, no experience needed.</p><a class="btn" href="/?src=city-%s#reserve">Join the free class</a></div>'%d
      +'<p>Looking for AI classes near you? Riside is live and online, so there is nothing to travel to in %s. Join the free first class from home, ask questions out loud, and leave with something you can use the same day. See <a href="/guides/free-ai-classes-for-beginners-online/">free ways to start learning AI</a> or <a href="/guides/what-to-expect-in-your-first-live-ai-class/">what happens in your first class</a>.</p>'%e(n)
      +glance+'<h2>Class times in %s</h2><table><tr><th>Day</th><th>Your time (%s)</th></tr>%s</table><p class="fine">Shown in %s time. Prices are in US dollars: %s. Groups hold 12 people, so every question gets answered.</p>'%(e(n),tn,trs,'Irish',e(cfg['price']))
      +'<h2>What you will learn</h2><p>You will learn to use tools like ChatGPT, Claude and Gemini for real life: understanding a confusing letter, planning a trip, checking whether a message is a scam, and writing a note you are proud of. The best way to learn is to try things on questions from your own day.</p>'
      +'<h2>Try these questions today</h2><p>Paste any of these into ChatGPT, Claude or Gemini:</p>'+pr
      +'<h2>Scams to watch for in %s</h2><ul class="loc">%s</ul>'%(e(n),sc)
      +'<h2>Free help for %s residents</h2><ul class="loc">%s</ul>'%(e(n),hp)
      +'<div class="tip"><b>Good to know.</b> Riside Academy is online, so you do not need to travel anywhere. A phone, tablet or laptop with a camera and internet is all it takes.</div>'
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
   +head_style[:head_style.index('</head>')]+'</head><body><div class="wrap"><header><a class="logo" href="/" aria-label="Riside Academy">riside<i class="sun"></i></a><nav><a href="/guides/">Guides</a><a href="/?src=city-hub#reserve">Free class</a></nav></header><main><p class="crumb"><a href="/">Home</a> / <a href="/ai-classes/">Classes by city</a> / %s</p><article><h1>%s</h1><p class="lede">Riside runs a free live AI class for adults on Zoom. Pick your city to see class times in your own time zone.</p>%s</article></main>'%(cfg['name'],e(ht),hub)
   +foot[foot.index('</main>')+7:])
open('ai-classes/%s/index.html'%cfg['slug'],'w').write(hd)
if hurl not in sm: smadd+='  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>\n'%(hurl,today)
if smadd: open('sitemap.xml','w').write(sm.replace('</urlset>',smadd+'</urlset>'))
print('made',made,'total cities',len(allc))
