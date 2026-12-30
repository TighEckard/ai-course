#!/usr/bin/env python3
"""Builds /ai-classes/<slug>/ pages for Australian cities and large regional towns (curated CITIES list, GeoNames data via pip geonamescache).
Usage: python3 -I scripts/build_au_cities.py AU [limit]. Idempotent; never touches existing pages except sitemap.xml append.
Each page gets real local data: population, region, time zone, class times converted to local time, nearby cities by distance."""
import re, os, sys, math, html, datetime, unicodedata
from zoneinfo import ZoneInfo
import geonamescache
e=lambda x:html.escape(x,quote=True)
CC=sys.argv[1]; LIMIT=int(sys.argv[2]) if len(sys.argv)>2 else 10**6; FORCE='--force' in sys.argv
CFG={'AU':dict(name='Australia',slug='australia',price='US$46 a month (roughly A$70 to A$72, depending on the exchange rate)',
  regions={'01':('Australian Capital Territory','act'),'02':('New South Wales','nsw'),'03':('Northern Territory','nt'),'04':('Queensland','qld'),'05':('South Australia','sa'),'06':('Tasmania','tas'),'07':('Victoria','vic'),'08':('Western Australia','wa')},
  scams=[('Australia Post and parcel texts.','A text says a parcel is held and asks for a small redelivery fee. Do not tap the link. Check on the Australia Post website or app yourself, and forward the text to 0429 999 888 (the Australian Communications and Media Authority takes scam texts on this number) and report it to Scamwatch.'),('Toll road texts.','A message says you owe an unpaid toll and links to a payment page. Open your toll account on the real website or app, never through the link.'),('myGov, ATO and Medicare impersonation.','Emails and texts claim your myGov, tax or Medicare account has a problem and ask you to log in. Type my.gov.au yourself, and never share your password or a one-time code with anyone who contacts you.'),('NBN and tech support calls.','A caller says your internet will be cut off or your computer has a virus, and asks to connect to it. NBN Co does not make unsolicited calls asking for remote access to your computer. Hang up.'),('"Hi Mum" messages.','A WhatsApp or text from an unknown number says it is your child with a new phone and needs money. Ring your child on the number you already have before sending anything.'),('Fake AI voices.','Scammers can copy a voice from a short clip. If a call sounds like someone you know but asks for money, call them back on a number you trust and agree a family code word.')],
  help=[('Report scams.','Report scams to Scamwatch at scamwatch.gov.au. If you have lost money, tell your bank straight away and contact IDCARE (idcare.org, 1800 595 160) for free help if your identity was stolen.'),('Be Connected.','Be Connected is a free Australian Government program that helps people over 50 build digital skills, with online courses and local help near {c}. Find it at beconnected.esafety.gov.au.')])}
cfg=CFG[CC]
_police='Report a crime that is not an emergency on 131 444 (Police Assistance Line), or call 000 if someone is in danger or it is happening now.'
def _n(health,cons,cons_url,seniors,reg):
    return dict(health=health,reg='Service NSW or your state road authority' if False else reg,cons=cons,txt='texts and emails pretending to be from myGov, the ATO, Medicare or Services Australia',age=seniors,police=_police,cons_url=cons_url)
NATION={
'act':_n('your GP and the ACT Health Directorate (with Medicare through Services Australia)','Access Canberra (consumer affairs)','accesscanberra.act.gov.au',('COTA ACT','https://cotaact.org.au','COTA ACT'),'Access Canberra (for driver licences and vehicle registration)'),
'nsw':_n('your GP and NSW Health (with Medicare through Services Australia)','NSW Fair Trading','fairtrading.nsw.gov.au',('COTA NSW','https://www.cotansw.com.au','COTA NSW'),'Service NSW (for driver licences and vehicle registration)'),
'nt':_n('your GP and NT Health (with Medicare through Services Australia)','NT Consumer Affairs','nt.gov.au',('COTA NT','https://cotant.org.au','COTA NT'),'MVR Northern Territory (for driver licences and vehicle registration)'),
'qld':_n('your GP and Queensland Health (with Medicare through Services Australia)','Queensland Office of Fair Trading','qld.gov.au/fairtrading',('COTA Queensland','https://cotaqld.org.au','COTA Queensland'),'the Department of Transport and Main Roads (for driver licences and vehicle registration)'),
'sa':_n('your GP and SA Health (with Medicare through Services Australia)','Consumer and Business Services (CBS)','cbs.sa.gov.au',('COTA SA','https://cotasa.org.au','COTA SA'),'Service SA (for driver licences and vehicle registration)'),
'tas':_n('your GP and the Tasmanian Health Service (with Medicare through Services Australia)','Consumer, Building and Occupational Services (CBOS)','cbos.tas.gov.au',('COTA Tasmania','https://cotatas.org.au','COTA Tasmania'),'Service Tasmania (for driver licences and vehicle registration)'),
'vic':_n('your GP and Victoria\'s Department of Health (with Medicare through Services Australia)','Consumer Affairs Victoria','consumer.vic.gov.au',('COTA Victoria','https://www.cota.org.au','COTA Victoria'),'VicRoads (for driver licences and vehicle registration)'),
'wa':_n('your GP and WA Health (with Medicare through Services Australia)','WA Consumer Protection','consumerprotection.wa.gov.au',('COTA WA','https://www.cotawa.org.au','COTA WA'),'the Department of Transport WA (for driver licences and vehicle registration)')}
CONS={k:'%s is the state or territory consumer agency, and the ACCC (accc.gov.au) covers national consumer law. Start at <a href="https://%s" rel="noopener">%s</a> if a business will not fix a problem.'%(v['cons'],v['cons_url'],v['cons_url']) for k,v in NATION.items()}
FRAUD={k:'Report scams at Scamwatch (scamwatch.gov.au), and report cybercrime such as identity theft or hacked accounts at ReportCyber (cyber.gov.au) or through the Australian Cyber Security Centre.' for k in NATION}
CITIES=['Sydney','Melbourne','Brisbane','Perth','Adelaide','Gold Coast','Newcastle','Sunshine Coast','Canberra','Central Coast','Geelong','Wollongong','Hobart','Townsville','Cairns','Toowoomba','Darwin','Ballarat','Bendigo','Launceston','Mackay','Rockhampton','Bundaberg','Mandurah','Bunbury','Hervey Bay','Port Macquarie','Coffs Harbour','Wodonga','Albury','Shepparton','Warrnambool','Mildura','Gladstone','Tamworth','Dubbo','Orange','Bathurst','Geraldton','Albany','Maitland','Logan City','Palmerston','Wagga Wagga','Lismore','Armidale','Alice Springs','Kalgoorlie','Devonport','Burnie','Caloundra','Mount Gambier','Wangaratta','Busselton','Traralgon','Maryborough','Caboolture','Mornington','Kwinana','Frankston','Werribee','Pakenham','Sunbury','Dandenong','Parramatta','Blacktown']
def slugify(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')
gc=geonamescache.GeonamesCache()
cities=[c for c in gc.get_cities().values() if c['countrycode']==CC and c['population']>=15000 and c['admin1code'] in cfg['regions'] and c['name'] in CITIES]
cities.sort(key=lambda c:-c['population'])
seen={}
for c in cities:
    rn,ra=cfg['regions'][c['admin1code']]
    c['region'],c['ra']=rn,ra
    c['slug']='%s-au'%slugify(c['name'])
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
    return {'Australia/Sydney':'Australian Eastern Daylight Time, AEDT','Australia/Melbourne':'Australian Eastern Daylight Time, AEDT','Australia/Brisbane':'Australian Eastern Standard Time, AEST','Australia/Lindeman':'Australian Eastern Standard Time, AEST','Australia/Perth':'Australian Western Standard Time, AWST','Australia/Adelaide':'Australian Central Daylight Time, ACDT','Australia/Broken_Hill':'Australian Central Daylight Time, ACDT','Australia/Darwin':'Australian Central Standard Time, ACST','Australia/Hobart':'Australian Eastern Daylight Time, AEDT'}.get(tz,'your local time')
LIB={'sydney-au':'City of Sydney Libraries','melbourne-au':'the Melbourne Library Service','brisbane-au':'Brisbane City Council Libraries','perth-au':'City of Perth Library','adelaide-au':'Adelaide City Libraries','gold-coast-au':'City of Gold Coast Libraries','newcastle-au':'Newcastle Libraries','sunshine-coast-au':'Sunshine Coast Libraries','canberra-au':'ACT Libraries','central-coast-au':'Central Coast Council Libraries','geelong-au':'Geelong Regional Libraries','wollongong-au':'Wollongong City Libraries','hobart-au':'Libraries Tasmania','launceston-au':'Libraries Tasmania','townsville-au':'Townsville City Libraries','cairns-au':'Cairns Regional Libraries','toowoomba-au':'Toowoomba Regional Libraries','ballarat-au':'Ballarat Libraries','mackay-au':'Mackay Regional Libraries','rockhampton-au':'Rockhampton Regional Libraries','bundaberg-au':'Bundaberg Regional Libraries','mandurah-au':'City of Mandurah Libraries','bunbury-au':'City of Bunbury Library'}
NOTES={'sydney-au':'Sydney is the largest city in Australia and the capital of New South Wales.','melbourne-au':'Melbourne is the capital of Victoria and the second largest city in Australia.','brisbane-au':'Brisbane is the capital of Queensland and sits on the Brisbane River.','perth-au':'Perth is the capital of Western Australia and the main city on the west coast.','adelaide-au':'Adelaide is the capital of South Australia.','gold-coast-au':'The Gold Coast is a Queensland coastal city south of Brisbane, known for its surf beaches.','newcastle-au':'Newcastle sits at the mouth of the Hunter River in New South Wales, north of Sydney.','sunshine-coast-au':'The Sunshine Coast is a stretch of Queensland coastline north of Brisbane.','canberra-au':'Canberra is the national capital of Australia.','central-coast-au':'The Central Coast is the New South Wales region between Sydney and Newcastle.','geelong-au':'Geelong is a Victorian port city on Corio Bay, southwest of Melbourne.','wollongong-au':'Wollongong is a New South Wales coastal city south of Sydney, in the Illawarra region.','hobart-au':'Hobart is the capital of Tasmania and sits on the Derwent River.','townsville-au':'Townsville is the largest city in North Queensland, on Cleveland Bay.','cairns-au':'Cairns is the main city of Far North Queensland and a gateway to the Great Barrier Reef.','toowoomba-au':'Toowoomba is a Queensland city on the Great Dividing Range, west of Brisbane.','darwin-au':'Darwin is the capital of the Northern Territory.','ballarat-au':'Ballarat is a Victorian city with a gold rush history, northwest of Melbourne.','bendigo-au':'Bendigo is a Victorian city with a gold rush history, north of Melbourne.','launceston-au':'Launceston is the main city of northern Tasmania, on the Tamar River.','mackay-au':'Mackay is a Queensland city in a major sugar cane region.','rockhampton-au':'Rockhampton is a Queensland city on the Fitzroy River, close to the Tropic of Capricorn.','bundaberg-au':'Bundaberg is a Queensland city known for sugar and rum.','mandurah-au':'Mandurah is a Western Australian coastal city south of Perth, around the Peel Inlet.','bunbury-au':'Bunbury is a Western Australian port city south of Perth.','albany-au':'Albany is a port city on the south coast of Western Australia, on King George Sound.','alice-springs-au':'Alice Springs is the main town of central Australia, in the Northern Territory, close to the middle of the continent.','armidale-au':'Armidale is a New South Wales city on the Northern Tablelands and home to the University of New England.','bathurst-au':'Bathurst is a New South Wales city west of Sydney, known for the Mount Panorama racing circuit and as one of the oldest inland settlements in Australia.','burnie-au':'Burnie is a port city on the north-west coast of Tasmania.','coffs-harbour-au':'Coffs Harbour is a New South Wales coastal city on the mid north coast, known for the Big Banana.','devonport-au':'Devonport is a port city on the north coast of Tasmania, where the Spirit of Tasmania ferry arrives from Melbourne.','dubbo-au':'Dubbo is a New South Wales city in the Central West, home to Taronga Western Plains Zoo.','geraldton-au':'Geraldton is a Western Australian port city on the Indian Ocean coast, north of Perth.','gladstone-au':'Gladstone is a Queensland port and industrial city on the central coast.','hervey-bay-au':"Hervey Bay is a Queensland coastal city known for whale watching and as the gateway to K'gari (Fraser Island).",'kalgoorlie-au':'Kalgoorlie is a Western Australian goldfields city, next to the Super Pit gold mine.','mildura-au':'Mildura is a Victorian city on the Murray River in the north-west of the state, known for irrigated fruit and wine.','orange-au':'Orange is a New South Wales city in the Central West, known for its cool-climate wine and apple country.','palmerston-au':'Palmerston is a Northern Territory city just south-east of Darwin.','port-macquarie-au':'Port Macquarie is a New South Wales coastal city at the mouth of the Hastings River.','shepparton-au':'Shepparton is a Victorian city in the Goulburn Valley, a major fruit-growing region.','tamworth-au':'Tamworth is a New South Wales city known as the country music capital of Australia.','warrnambool-au':'Warrnambool is a Victorian coastal city near the western end of the Great Ocean Road.','wodonga-au':'Wodonga sits on the Victorian side of the Murray River, directly across from Albury in New South Wales, and the two are often treated as a twin city.','logan-city-au':'Logan City is a Queensland city between Brisbane and the Gold Coast.','caloundra-au':'Caloundra is a coastal town at the southern end of the Sunshine Coast in Queensland, known for beaches such as Kings Beach and Moffat Beach.','mount-gambier-au':'Mount Gambier is the largest city of the Limestone Coast in South Australia, close to the Victorian border, and is built around the extinct volcano that holds the Blue Lake.','wangaratta-au':'Wangaratta sits where the Ovens and King rivers meet in north-east Victoria, and is a gateway to the High Country and the King Valley wine region.','busselton-au':'Busselton is a Western Australian town on Geographe Bay, home to the long timber Busselton Jetty and a gateway to the Margaret River region.','traralgon-au':'Traralgon is a Gippsland town in Victoria, in the Latrobe Valley about 150 km east of Melbourne.','maryborough-au':'This is Maryborough in Queensland, a heritage city on the Mary River in the Fraser Coast region and the birthplace of Mary Poppins author P. L. Travers.','caboolture-au':'Caboolture is a Queensland town in the Moreton Bay region, about 50 km north of Brisbane.','mornington-au':'Mornington is a bayside town on the Mornington Peninsula in Victoria, on the eastern shore of Port Phillip bay, south-east of Melbourne.','kwinana-au':'Kwinana is a Western Australian city on Cockburn Sound, south of Perth, with a large industrial area beside the coast.','frankston-au':'Frankston is a bayside city on the south-eastern edge of Melbourne, at the gateway to the Mornington Peninsula and at the end of the Frankston train line.','werribee-au':'Werribee is a suburb on the western edge of Melbourne, in the City of Wyndham, home to Werribee Park and the Werribee Open Range Zoo.','pakenham-au':'Pakenham is a fast-growing area on the south-eastern fringe of Melbourne in the Shire of Cardinia, at the end of the Pakenham train line.','sunbury-au':'Sunbury sits north-west of Melbourne in the City of Hume, and is home to Rupertswood mansion, where the story of the Ashes urn began.','dandenong-au':"Dandenong is a major centre in Melbourne's south-east, the heart of the City of Greater Dandenong, and is known for the Dandenong Market and its many cultures.",'parramatta-au':'Parramatta is a major centre in western Sydney on the Parramatta River, and is home to Old Government House and Parramatta Park.','blacktown-au':'Blacktown is a large suburb and local government area in western Sydney, one of the most populous in New South Wales.'}
POOL=['Explain in plain words how to book a GP appointment and use Medicare, and what I should have ready before I ring.','I am choosing between two NBN internet plans in {n}. Ask me about my usage, then compare them in a simple table.','Help me write a polite email to my landlord or real estate agent in {n} about a repair that has not been done.','I got a text that looks like it is from myGov, the ATO or Services Australia. I will paste it with my details removed. Is it likely a scam?','Plan a relaxed day trip from {n} for someone who does not like long drives. Ask me my interests first.','Help me make a monthly budget. I will describe my Age Pension or super income, bills and spending and you ask what is missing.','Explain the difference between the Age Pension and superannuation in simple terms, and tell me what to double-check with Services Australia.','Write a friendly note inviting my neighbours in {n} to a small get-together.','Help me prepare questions for my next GP or specialist appointment about a medication I take.','Teach me, one small step at a time, how to video call my family from my phone.']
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
    if os.path.exists('ai-classes/'+d) and not FORCE: continue
    n,r,pop,tz=c['name'],c['region'],c['population'],c['timezone']
    near=sorted((x for x in live if x is not c),key=lambda x:hav(c,x))[:6]
    ptxt='about {:,}'.format(round(pop,-3))
    rows=local_times(tz); tn=tzname(tz)
    trs=''.join('<tr><td>%s</td><td>%s%s</td></tr>'%(day+' (7 pm US Eastern)',t,(' (%s local time)'%nd if nd else '')) for day,t,nd in rows)
    title='Free AI Classes for Adults in %s, %s (Online)'%(n,r)
    desc="Free live AI class for adults in %s, %s. Online on Zoom, small groups, no experience needed. Class times shown in your local time."%(n,r)
    url='https://riside.com/ai-classes/%s/'%d
    faq=[('Are the classes in person in %s?'%n,'No. Classes are live on Zoom, so you join from home in %s on a phone, tablet or computer. Groups are small so you can ask questions out loud.'%n),
         ('What does it cost?','Your first class is free. After that, membership is %s, locked in for as long as you stay.'%cfg['price']),
         ('What time are classes in %s?'%n,'Our regular classes run Tuesday and Thursday at 7 pm US Eastern time. In %s that is %s on %s and %s on %s, so most people in %s join a morning class. Times shift by an hour when clocks change in the US or Australia, and the sign-up form converts them to your device.'%(n,rows[0][1],rows[0][2] or 'Tuesday',rows[1][1],rows[1][2] or 'Thursday',n)),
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
    pv=NATION[c['ra']]; rk,nreg=ranks(c,live)
    bigger=[x for x in live if x['population']>pop*1.5 and x['region']==c['region'] and x is not c]
    big=min(bigger,key=lambda x:hav(c,x)) if bigger else None
    gl=[]
    if d in NOTES: gl.append(NOTES[d])
    gl.append(('%s is the largest of the %d places in %s that we cover.'%(e(n),nreg,e(r)) if rk==1 else '%s is number %d of the %d places in %s that we cover, ranked by size.'%(e(n),rk,nreg,e(r))))
    if big and hav(c,big)<900: gl.append('The nearest larger place in %s is <a href="/ai-classes/%s/">%s</a>, about %d km away.'%(e(r),big['slug'],e(big['name']),round(hav(c,big))))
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
    hp2.insert(1,(pv['age'][2]+'.','%s is the state seniors body (<a href="%s" rel="noopener">website</a>) and can point you to seniors programs and IT help near {c}.'%(pv['age'][0],pv['age'][1])))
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
      +glance+'<h2>Class times in %s</h2><table><tr><th>Class</th><th>Your time (%s)</th></tr>%s</table><p class="fine">Shown in %s. Prices are in US dollars: %s. Groups hold 12 people, so every question gets answered.</p>'%(e(n),tn,trs,tn,e(cfg['price']))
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
