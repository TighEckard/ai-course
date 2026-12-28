"""Additive: link each new Canadian town page (from build_ca_towns.py) from its 2 nearest older city pages' Nearby cities list."""
import re,sys,os,math,html,subprocess
sys.path.insert(0,'scripts')
import geonamescache
exec(open('scripts/ca_town_notes.py').read())
new=subprocess.check_output(['git','ls-files','--others','--exclude-standard','ai-classes'],text=True).split('\n')
newdirs={p.split('/')[1] for p in new if p.endswith('index.html')}
def hav(a,b):
    p=math.pi/180;x=math.sin((b['latitude']-a['latitude'])*p/2)**2+math.cos(a['latitude']*p)*math.cos(b['latitude']*p)*math.sin((b['longitude']-a['longitude'])*p/2)**2
    return 12742*math.asin(math.sqrt(x))
import unicodedata
def sl(n):
    n=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower();return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n)).strip('-')
R={'01':'ab','02':'bc','03':'mb','04':'nb','05':'nl','07':'ns','08':'on','09':'pe','10':'qc','11':'sk','12':'yt'}
RN={'ab':'Alberta','bc':'British Columbia','mb':'Manitoba','nb':'New Brunswick','nl':'Newfoundland and Labrador','ns':'Nova Scotia','on':'Ontario','pe':'Prince Edward Island','qc':'Quebec','sk':'Saskatchewan','yt':'Yukon'}
cs={}
for c in geonamescache.GeonamesCache().get_cities().values():
    if c['countrycode']=='CA' and c['admin1code'] in R: cs.setdefault(sl(c['name'])+'-'+R[c['admin1code']],c)
added=0
for d in sorted(newdirs):
    c=cs[d]; old=[(hav(c,x),s) for s,x in cs.items() if s not in newdirs and os.path.exists('ai-classes/%s/index.html'%s) and s!=d]
    for km,s in sorted(old)[:2]:
        if km>250: continue
        f='ai-classes/%s/index.html'%s; t=open(f).read()
        link='<li><a href="/ai-classes/%s/">%s, %s</a> <small>(%d km)</small></li>'%(d,html.escape(c['name']),RN[d[-2:]],round(km))
        if '/ai-classes/%s/"'%d in t: continue
        i=t.find('</ul>',t.find('<h2>Nearby cities</h2>'))
        if i<0: continue
        open(f,'w').write(t[:i]+link+t[i:]); added+=1
print('links added',added)
