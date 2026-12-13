#!/usr/bin/env python3
"""Builds /ai-classes/<slug>/ pages for non-US cities (pop >= 50k) from GeoNames data (pip geonamescache).
Usage: python3 -I scripts/build_intl_cities.py CA [limit]. Idempotent; never touches existing pages except sitemap.xml append.
Each page gets real local data: population, region, time zone, class times converted to local time, nearby cities by distance."""
import re, os, sys, math, html, datetime, unicodedata
from zoneinfo import ZoneInfo
import geonamescache
e=lambda x:html.escape(x,quote=True)
CC=sys.argv[1]; LIMIT=int(sys.argv[2]) if len(sys.argv)>2 else 10**6
CFG={'CA':dict(name='Canada',slug='canada',cur='Canadian dollars',price='US$46 a month (roughly C$60 to C$65, depending on the exchange rate)',
  regions={'01':('Alberta','ab'),'02':('British Columbia','bc'),'03':('Manitoba','mb'),'04':('New Brunswick','nb'),'05':('Newfoundland and Labrador','nl'),'07':('Nova Scotia','ns'),'08':('Ontario','on'),'09':('Prince Edward Island','pe'),'10':('Quebec','qc'),'11':('Saskatchewan','sk'),'12':('Yukon','yt'),'13':('Northwest Territories','nt'),'14':('Nunavut','nu')},
  scams=[('Fake CRA or tax calls.','Someone claiming to be from the Canada Revenue Agency threatens arrest or demands payment in gift cards or crypto. The real CRA does not do that. Hang up and call the number on the CRA website.'),('Fake AI voices.','Scammers can copy a voice from a short clip. If a call sounds like someone you know but asks for money, call them back on a number you trust.'),('Grandparent scams.','A caller says a grandchild is in jail or hurt and needs cash now. Hang up and call your family member on the number you already have. Agree on a family code word ahead of time.')],
  help=[('Public library.','Most Canadian public libraries offer free computer help, classes and Wi-Fi. Ask at the front desk what is offered near {c}.'),('Report fraud.','Report scams to the <a href="https://antifraudcentre-centrecantifraude.ca/" rel="noopener">Canadian Anti-Fraud Centre</a> or call 1-888-495-8501.'),('Everyday needs.','Dial 211 or visit <a href="https://211.ca/" rel="noopener">211.ca</a> to find local services such as food, housing and transportation.'),('Government services.','Find federal benefits and services at <a href="https://www.canada.ca/" rel="noopener">canada.ca</a>.')])}
cfg=CFG[CC]
def slugify(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')
gc=geonamescache.GeonamesCache()
cities=[c for c in gc.get_cities().values() if c['countrycode']==CC and c['population']>=50000 and c['admin1code'] in cfg['regions']]
cities.sort(key=lambda c:-c['population'])
seen={}
for c in cities:
    rn,ra=cfg['regions'][c['admin1code']]
    c['region'],c['ra']=rn,ra
    c['slug']='%s-%s'%(slugify(c['name']),ra)
cities=[c for i,c in enumerate(cities) if c['slug'] not in {d['slug'] for d in cities[:i]}]
tpl=open('ai-classes/beaumont-tx/index.html').read()
head_style=re.search(r'<link rel="icon".*?</head>',tpl,re.S).group(0)  # icons, fonts, style
foot=tpl[tpl.index('</main>'):]
def hav(a,b):
    p=math.pi/180; dl=(b['longitude']-a['longitude'])*p; x=math.sin((b['latitude']-a['latitude'])*p/2)**2+math.cos(a['latitude']*p)*math.cos(b['latitude']*p)*math.sin(dl/2)**2
    return 12742*math.asin(math.sqrt(x))
ref=datetime.datetime(2027,1,12,19,0,tzinfo=ZoneInfo('America/New_York'))  # a Tuesday, standard time
def local_times(tz):
    z=ZoneInfo(tz); rows=[]
    for day,h,m in (('Tuesday',19,0),('Thursday',19,0),('Saturday backup',10,0)):
        off={'Tuesday':0,'Thursday':2,'Saturday backup':4}[day]
        d=(ref+datetime.timedelta(days=off)).replace(hour=h,minute=m).astimezone(z)
        rows.append((day,d.strftime('%-I:%M %p').replace(':00','').lower(),d.strftime('%A') if d.strftime('%A')!=(ref+datetime.timedelta(days=off)).strftime('%A') else ''))
    return rows
def tzname(tz):
    o=ref.astimezone(ZoneInfo(tz)).utcoffset().total_seconds()/3600
    h=int(abs(o)); m=int(round((abs(o)-h)*60))
    return 'UTC%s%d%s'%('-' if o<0 else '+',h,(':%02d'%m) if m else '')
today=datetime.date.today().isoformat(); sm=open('sitemap.xml').read(); smadd=''; made=0
os.makedirs('ai-classes/'+cfg['slug'],exist_ok=True)
GUIDES=[('is-ai-safe-to-use','Is AI Safe to Use?'),('what-is-chatgpt','What Is ChatGPT?'),('how-to-spot-an-ai-scam-text','How to Spot an AI Scam Text'),('free-ai-classes-for-beginners-online','Free AI Classes for Beginners Online: 6 Ways to Start Today'),('what-to-expect-in-your-first-live-ai-class','What to Expect in Your First Live AI Class')]
for c in cities:
    if made>=LIMIT: break
    d=c['slug']
    if os.path.exists('ai-classes/'+d): continue
    n,r,pop,tz=c['name'],c['region'],c['population'],c['timezone']
    near=sorted((x for x in cities if x is not c),key=lambda x:hav(c,x))[:6]
    ptxt='about {:,}'.format(round(pop,-3))
    rows=local_times(tz); tn=tzname(tz)
    trs=''.join('<tr><td>%s</td><td>%s%s</td></tr>'%(day,t,(' (the next day)' if nd else '')) for day,t,nd in rows)
    title='Free AI Classes for Adults in %s, %s (Online)'%(n,r)
    desc="Free live AI class for adults in %s, %s. Online on Zoom, small groups, no experience needed. Class times shown in your local time."%(n,r)
    url='https://riside.com/ai-classes/%s/'%d
    faq=[('Are the classes in person in %s?'%n,'No. Classes are live on Zoom, so you join from home in %s on a phone, tablet or computer. Groups are small so you can ask questions out loud.'%n),
         ('What does it cost?','Your first class is free. After that, membership is %s, locked in for as long as you stay.'%cfg['price']),
         ('What time are classes in %s?'%n,'Tuesday and Thursday at %s %s, with a Saturday backup at %s %s. Times convert automatically to your device on the sign-up form.'%(rows[0][1],tn,rows[2][1],tn)),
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
    page=('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s | Riside</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s"><meta name="robots" content="index,follow,max-image-preview:large">\n<meta property="og:type" content="website"><meta property="og:site_name" content="Riside Learning"><meta property="og:title" content="%s | Riside"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="https://riside.com/images/og-image.jpg?v=2">\n<meta name="twitter:card" content="summary_large_image">\n'%(e(title),e(desc),url,e(title),e(desc),url)
      +head_style[:head_style.index('</head>')].replace('\n','',0).split('\n',0)[0]
      +'<script type="application/ld+json">%s</script></head>'%json.dumps(ld)
      +'<body><div class="wrap"><header><a class="logo" href="/" aria-label="Riside Learning">riside<i class="sun"></i><small>learning</small></a><nav><a href="/guides/">Guides</a><a href="/?src=city-hub#reserve">Free class</a></nav></header><main>'
      +'<p class="crumb"><a href="/">Home</a> / <a href="/ai-classes/">Classes by city</a> / <a href="/ai-classes/%s/">%s</a> / %s, %s</p>'%(cfg['slug'],cfg['name'],e(n),e(r))
      +'<article><h1>AI Classes Near Me in %s, %s: Free Live Online Class for Adults</h1>'%(e(n),e(r))
      +'<p class="lede">%s is a city of %s people in %s, %s. If you live there, you can join a small live class that teaches everyday AI in plain words. Your first class is free and everything happens on Zoom from home.</p>'%(e(n),ptxt,e(r),cfg['name'])
      +'<div class="cta"><h2>Reserve a free seat</h2><p>One hour, small group, no experience needed.</p><a class="btn" href="/?src=city-%s#reserve">Join the free class</a></div>'%d
      +'<p>Looking for AI classes near you? Riside is live and online, so there is nothing to travel to in %s. Join the free first class from home, ask questions out loud, and leave with something you can use the same day. See <a href="/guides/free-ai-classes-for-beginners-online/">free ways to start learning AI</a> or <a href="/guides/what-to-expect-in-your-first-live-ai-class/">what happens in your first class</a>.</p>'%e(n)
      +'<h2>Class times in %s</h2><table><tr><th>Day</th><th>Your time (%s)</th></tr>%s</table><p class="fine">Shown for the %s time zone. Prices are in US dollars: %s. Groups hold 12 people, so every question gets answered.</p>'%(e(n),tn,trs,e(tz.replace('_',' ')),e(cfg['price']))
      +'<h2>What you will learn</h2><p>You will learn to use tools like ChatGPT, Claude and Gemini for real life: understanding a confusing letter, planning a trip, checking whether a message is a scam, and writing a note you are proud of. The best way to learn is to try things on questions from your own day.</p>'
      +'<h2>Try these questions today</h2><p>Paste any of these into ChatGPT, Claude or Gemini:</p><div class="prompt"><small>Copy and paste</small><p>I live in %s, %s. Help me plan a free weekend afternoon this month. Ask me what I enjoy first.</p></div><div class="prompt"><small>Copy and paste</small><p>Help me understand a letter I received. I will paste it with my name and account numbers removed.</p></div>'%(e(n),e(r))
      +'<h2>Scams to watch for in %s</h2><ul class="loc">%s</ul>'%(e(n),sc)
      +'<h2>Free help for %s residents</h2><ul class="loc">%s</ul>'%(e(n),hp)
      +'<div class="tip"><b>Good to know.</b> Riside Learning is online, so you do not need to travel anywhere. A phone, tablet or laptop with a camera and internet is all it takes.</div>'
      +'<h2>Common questions</h2>%s'%fq
      +'<div class="cta"><h2>Ready to try it?</h2><p>Join a free live class on Zoom from %s. No sign-up fee.</p><a class="btn" href="/?src=city-%s#reserve">Reserve a free seat</a></div>'%(e(n),d)
      +'<h2>Nearby cities</h2><p class="fine">Browse <a href="/ai-classes/%s/">every %s city page</a>.</p><ul class="related">%s</ul>'%(cfg['slug'],cfg['name'],li)
      +'<h2>More guides</h2><ul class="related">%s</ul></article>'%''.join('<li><a href="/guides/%s/">%s</a></li>'%g for g in GUIDES)
      +foot)
    os.makedirs('ai-classes/'+d); open('ai-classes/%s/index.html'%d,'w').write(page); made+=1
    smadd+='  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.5</priority></url>\n'%(url,today)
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
