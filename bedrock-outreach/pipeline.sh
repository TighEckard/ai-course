#!/usr/bin/env bash
# Runs inside GitHub Actions (needs open internet). Output is encrypted to public.pem
# because this repo is public; only the project's private key can read it.
set -u
cd "$(dirname "$0")"
OUT=work; rm -rf prev; mkdir -p prev; if [ -d work ]; then mv work prev/work; fi; mkdir -p $OUT/img
python3 - <<'P' > $OUT/cities.txt
import json; c=json.load(open("run.json"))
for x in c["cities"]: print(x["city"]+"|"+x["state"]+"|"+str(x.get("n",20)))
P
i=0
while IFS='|' read -r city st n; do
  i=$((i+1)); python3 find_leads.py "$city" "$st" "$n" "$OUT/leads_$i.json" 2> >(tee -a $OUT/log.txt >&2) || echo "find failed $city" >>$OUT/log.txt
  sleep 5
done < $OUT/cities.txt
python3 - <<'P'
import json,glob; a=[]
import os,shutil
old=json.load(open("prev/work/leads.json")) if os.path.exists("prev/work/leads.json") else []
seen={x["email"].lower() for x in old}
for f in sorted(glob.glob("work/leads_*.json")):
    for x in json.load(open(f)):
        if x["email"].lower() not in seen: a.append(x); seen.add(x["email"].lower())
print(len(a),"new leads")
json.dump(a,open("work/leads.json","w"),indent=1); print(len(a),"leads total")
P
python3 render.py $OUT/leads.json $OUT/img 2> >(tee -a $OUT/log.txt >&2)
cp $OUT/leads.json $OUT/new_leads.json
python3 - <<'P'
import json,os,shutil,glob
new=json.load(open("work/leads.json"))
old=json.load(open("prev/work/leads.json")) if os.path.exists("prev/work/leads.json") else []
for f in glob.glob("prev/work/img/*.jpg"): shutil.copy(f,"work/img/")
json.dump(old+new,open("work/leads.json","w"),indent=1)
P
# footer address check (Nominatim)
curl -s -A "BedrockRoofOutreach/1.0" "https://nominatim.openstreetmap.org/search?q=$(python3 -c 'import urllib.parse,json;print(urllib.parse.quote(json.load(open("run.json")).get("check_address","")))')&format=json&addressdetails=1&limit=3" > $OUT/address_check.json
python3 - <<'P'
import json,os,sys
sys.path.insert(0,".")
os.environ.setdefault("FOOTER_ADDRESS", json.load(open("run.json")).get("footer_address","(address pending)"))
import compose
L=json.load(open("work/new_leads.json"))
with open("work/previews.txt","w") as f:
    for x in L[:5]:
        m=compose.build(x); f.write("SUBJECT: "+m["subject"]+"\nTO: "+x["email"]+"\n\n"+m["text"]+"\n"+"="*70+"\n")
    if L: open("work/sample.html","w").write(compose.build(L[0])["html"].replace("cid:roofimg","img/%s"%L[0].get("image")))
P
tar czf payload.tgz work
openssl rand -hex 32 > k.txt
openssl enc -aes-256-cbc -pbkdf2 -salt -in payload.tgz -out out/payload.enc -pass file:k.txt
openssl pkeyutl -encrypt -pubin -inkey public.pem -in k.txt -out out/key.enc
rm -f k.txt payload.tgz
