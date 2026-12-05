#!/usr/bin/env bash
# Download Google Noto animated emoji (Lottie, CC BY 4.0) for every emoji code used in content/*.json
cd "$(dirname "$0")/.." || exit 1
mkdir -p public/lottie
for c in $(python3 -c "
import json,glob
s=set(['1f4bb'])
for f in glob.glob('content/*.json'):
    for b in json.load(open(f))['beats']:
        if b.get('emoji'): s.add(b['emoji'])
        for i in (b.get('ui') or {}).get('items',[]): s.add(i)
print(' '.join(sorted(s)))"); do
  [ -s public/lottie/$c.json ] || curl -sfL -m 60 -o public/lottie/$c.json https://fonts.gstatic.com/s/e/notoemoji/latest/$c/lottie.json || { echo "missing $c (falls back to unicode)"; rm -f public/lottie/$c.json; }
done
