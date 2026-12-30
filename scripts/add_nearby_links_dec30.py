"""Additive: link each new city page (AU, IE, CA, built Dec 30) from its 2 nearest older pages' Nearby cities list (same country only)."""
import re,os,math,html,subprocess,unicodedata,geonamescache
new=subprocess.check_output(['git','ls-files','--others','--exclude-standard','ai-classes'],text=True).split('\n')
newdirs={p.split('/')[1] for p in new if p.endswith('index.html')}
def hav(a,b):
    p=math.pi/180;x=math.sin((b['latitude']-a['latitude'])*p/2)**2+math.cos(a['latitude']*p)*math.cos(b['latitude']*p)*math.sin((b['longitude']-a['longitude'])*p/2)**2
    return 12742*math.asin(math.sqrt(x))
def sl(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower();return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')
def cc(d): return 'AU' if d.endswith('-au') else 'IE' if d.endswith('-ie') else 'CA'
G=geonamescache.GeonamesCache().get_cities().values()
byc={}
for c in G:
    if c['countrycode'] in('AU','IE','CA'): byc.setdefault(c['countrycode'],{}).setdefault(sl(c['name']),[]).append(c)
def find(d):
    base=d.rsplit('-',1)[0]
    if d.endswith('-au') or d.endswith('-ie'): base=d[:-3]
    cands=byc[cc(d)].get(base) or byc[cc(d)].get(d.rsplit('-',1)[0],[])
    return max(cands,key=lambda c:c['population'])
added=0
for d in sorted(newdirs):
    c=find(d); t0=open('ai-classes/%s/index.html'%d).read()
    label=re.search(r'<h1>AI Classes Near Me in (.*?):',t0).group(1); label=html.unescape(label)
    olds=[]
    for s in os.listdir('ai-classes'):
        if s in newdirs or not os.path.exists('ai-classes/%s/index.html'%s): continue
        if cc(s)!=cc(d) or (cc(d)=='CA' and s[-3:-2]!='-' ): continue
        try: x=find(s)
        except Exception: continue
        olds.append((hav(c,x),s))
    for km,s in sorted(olds)[:2]:
        if km>250: continue
        f='ai-classes/%s/index.html'%s; t=open(f).read()
        if '/ai-classes/%s/"'%d in t: continue
        i=t.find('</ul>',t.find('<h2>Nearby cities</h2>'))
        if i<0 or t.find('<h2>Nearby cities</h2>')<0: continue
        link='<li><a href="/ai-classes/%s/">%s</a> <small>(%d km)</small></li>'%(d,html.escape(label),round(km))
        open(f,'w').write(t[:i]+link+t[i:]); added+=1
print('links added',added)
