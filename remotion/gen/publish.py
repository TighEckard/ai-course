#!/usr/bin/env python3
"""python3 gen/publish.py START_DATE id... : copies out/<id>.mp4 into ../social/<date>/ 2/day. am = YouTube + Meta, pm = Meta only (YouTube max 1/day)."""
import json,sys,os,shutil,datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
start=datetime.date.fromisoformat(sys.argv[1]);ids=sys.argv[2:]
for n in range(0,len(ids),2):
    day=start+datetime.timedelta(days=n//2);d=f'{ROOT}/../social/{day.isoformat()}';os.makedirs(d,exist_ok=True)
    mf=f'{d}/manifest.json';man=json.load(open(mf)) if os.path.exists(mf) else {'videos':[]}
    for slot,vid in zip(['am','pm'],ids[n:n+2]):
        spec=json.load(open(f'{ROOT}/content/{vid}.json'));fid='rm_'+vid
        shutil.copy(f'{ROOT}/small/{vid}.mp4',f'{d}/{fid}.mp4')
        link=f'https://riside.com/?src=yt_{fid}'
        man['videos']=[v for v in man['videos'] if v['id']!=fid]+[{'id':fid,'file':f'{fid}.mp4','format':'remotion '+spec['format'],'look':'remotion-emoji','slot':slot,
         'platforms':['yt','meta'] if slot=='am' else ['meta'],'yt_title':spec['yt_title'],'caption_yt':spec['caption']+' #Shorts','caption_meta':spec['caption'],
         'pinned_comment':f'Free live AI class, first one free: {link}','link':link,'board':'Riside'}]
    json.dump(man,open(mf,'w'),indent=1)
