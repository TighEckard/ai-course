import json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P={'red':['#ff3b5c','#b0103a'],'dark':['#1a1a2e','#05050d'],'orange':['#ff8a00','#d94400'],'green':['#06d6a0','#047857'],
'blue':['#3a86ff','#1d4ed8'],'purple':['#8b5cf6','#4c1d95'],'pink':['#ff5da2','#be185d'],'teal':['#14b8a6','#0f766e'],'gold':['#fbbf24','#b45309'],'navy':['#1e3a8a','#0b1437']}
CTA={'say':'Live AI classes. First one free.','scene':'cta','bg':['#0f1b3d','#0f1b3d'],'emoji':'','sfx':['confirm',0.0],'v':'N'}
MAP={'1f3e6':'1f6a8','1f477':'1f4aa','1f4c4':'1f4da','1f4dd':'1f35e','1f4de':'1f6a8','1f4f1':'1f4ac','1f4fc':'1f442','1f50d':'1f50e','1f510':'1f512','1f9d1':'1f929','2328':'1f4bb','23f1':'23f0','1f4b3':'1f4b8','1f4b0':'1f4b8','1f4b5':'1f4b8','1f4f2':'1f4ac','260e':'1f6a8'}
def b(say,scene='emoji',emoji='',bg='blue',ui=None,slam=None,sfx=None,v='N',**k):
    d={'say':say,'emoji':MAP.get(emoji,emoji),'bg':P.get(bg,bg),'scene':scene,'v':v}
    if ui is not None:d['ui']=ui
    if slam:d['slam']=slam
    if sfx:d['sfx']=sfx if isinstance(sfx,list) else [sfx,0]
    d.update(k);return d
def vid(id,fmt,title,caption,beats,cta=None):
    c=dict(CTA)
    if cta:c['say']=cta
    json.dump({'id':id,'format':fmt,'yt_title':title+' #Shorts','caption':caption,'beats':beats+[c]},open(f'{ROOT}/content/{id}.json','w'),indent=1)
