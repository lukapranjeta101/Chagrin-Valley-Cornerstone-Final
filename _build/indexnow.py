"""Notify Bing (and other IndexNow engines) that pages changed.

Usage:
  python3 _build/indexnow.py            # submit every URL in sitemap.xml
  python3 _build/indexnow.py /solon/    # submit specific paths
Run it after pushing changes to main and the site is live.
"""
import glob, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "chagrinvalleycornerstone.com"
SITE = f"https://{HOST}"

keys = [os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, "*.txt"))
        if re.fullmatch(r"[0-9a-f]{32}\.txt", os.path.basename(p))]
if len(keys) != 1:
    sys.exit(f"expected one IndexNow key file in site root, found {keys}")
KEY = keys[0]

if len(sys.argv) > 1:
    urls = [SITE + (p if p.startswith("/") else "/" + p) for p in sys.argv[1:]]
else:
    with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as f:
        urls = re.findall(r"<loc>(.*?)</loc>", f.read())

body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow: HTTP {r.status} for {len(urls)} URLs")
except urllib.error.HTTPError as e:
    print(f"IndexNow: HTTP {e.code} {e.read().decode()[:300]}")
    sys.exit(1)
