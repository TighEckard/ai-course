"""Ping IndexNow (Bing, Yandex, Seznam, Naver; feeds ChatGPT search) with every URL in sitemap.xml."""
import json, re, sys, urllib.request, glob, os
HOST = "riside.com"
key = [os.path.basename(p)[:-4] for p in glob.glob("[0-9a-f]"*1 + "*.txt") if re.fullmatch(r"[0-9a-f]{32}\.txt", os.path.basename(p))][0]
urls = re.findall(r"<loc>([^<]+)</loc>", open("sitemap.xml", encoding="utf8").read())
for i in range(0, len(urls), 9000):
    body = json.dumps({"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls[i:i+9000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
    try:
        print(len(urls[i:i+9000]), urllib.request.urlopen(req, timeout=60).status)
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read()[:200]); sys.exit(0 if e.code in (200, 202) else 1)
