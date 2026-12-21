#!/usr/bin/env python3
"""Additive: link each newly built UK town page from up to 2 nearest older UK pages (within 30 miles). Appends one <li> to the Nearby cities list only."""
import re,math,subprocess,sys,html
import geonamescache
new=[l.split('/')[1] for l in subprocess.check_output(['git','status','--short','ai-classes'],text=True).split('\n') if l.startswith('?? ai-classes/') and l.endswith('-uk/')]
gc=geonamescache.GeonamesCache()
import unicodedata
def sl(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')+'-uk'
G={}
for c in gc.get_cities().values():
    if c['countrycode']=='GB': G.setdefault(sl(c['name']),c)
def hav(a,b):
    p=math.pi/180;la,lo,lb,lq=a['latitude']*p,a['longitude']*p,b['latitude']*p,b['longitude']*p
    return 6371*2*math.asin(math.sqrt(math.sin((lb-la)/2)**2+math.cos(la)*math.cos(lb)*math.sin((lq-lo)/2)**2))
import os
old=[s for s in G if os.path.exists('ai-classes/%s/index.html'%s) and s not in new]
n=0
for s in new:
    c=G.get(s)
    if not c: continue
    near=sorted((hav(c,G[o])*0.621,o) for o in old)[:2]
    for d,o in near:
        if d>30: continue
        f='ai-classes/%s/index.html'%o; t=open(f).read()
        if '/ai-classes/%s/"'%s in t: continue
        m=re.search(r'(<h2>Nearby cities</h2>.*?)(</ul>)',t,re.S)
        if not m: continue
        reg={'ENG':'England','SCT':'Scotland','WLS':'Wales','NIR':'Northern Ireland'}[c['admin1code']]
        li='<li><a href="/ai-classes/%s/">%s, %s</a> <small>(%d mile%s)</small></li>'%(s,html.escape(c['name']),reg,round(d),'' if round(d)==1 else 's')
        t=t[:m.end(1)]+li+t[m.end(1):]; open(f,'w').write(t); n+=1
print('links added',n)
