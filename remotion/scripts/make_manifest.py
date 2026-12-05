#!/usr/bin/env python3
"""python3 scripts/make_manifest.py START_DATE id1 id2 ... -> copies out/<id>.mp4 to ../social/<date>/ (2 per day: am, pm) and writes manifest.json
in the format the daily posting script expects."""
import json, sys, os, shutil, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
start = datetime.date.fromisoformat(sys.argv[1]); ids = sys.argv[2:]
for n in range(0, len(ids), 2):
    day = start + datetime.timedelta(days=n // 2)
    d = f'{ROOT}/../social/{day.isoformat()}'; os.makedirs(d, exist_ok=True)
    mf = f'{d}/manifest.json'
    man = json.load(open(mf)) if os.path.exists(mf) else {'videos': []}
    for slot, vid in zip(['am', 'pm'], ids[n:n+2]):
        spec = json.load(open(f'{ROOT}/content/{vid}.json'))
        fid = 'rm_' + vid  # 'rm_' = remotion
        shutil.copy(f'{ROOT}/out/{vid}.mp4', f'{d}/{fid}.mp4')
        link = f'https://riside.com/?src=yt_{fid}'
        man['videos'] = [v for v in man['videos'] if v['id'] != fid] + [{
            'id': fid, 'file': f'{fid}.mp4', 'format': 'remotion ' + spec['format'], 'look': 'remotion-emoji', 'slot': slot,
            'platforms': ['yt', 'meta'], 'yt_title': spec['yt_title'],
            'caption_yt': spec['caption'] + ' #Shorts', 'caption_meta': spec['caption'],
            'pinned_comment': f'Free live AI class, first one free: {link}', 'link': link, 'board': 'Riside'}]
    json.dump(man, open(mf, 'w'), indent=1); print('wrote', mf)
