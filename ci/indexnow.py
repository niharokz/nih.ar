"""Tell IndexNow (Bing, Yandex, Seznam…) which URLs exist after each deploy.

Reads the built sitemap and posts every URL in one request. Runs in CI only;
nothing here touches the website itself.
"""

import json
import re
import sys
import urllib.request
from pathlib import Path

HOST = "nih.ar"
KEY = "5e1e0794f9aec601f786cc76103adfd2"                                   # same as resource/<KEY>.txt
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"

# every <loc> from the sitemap rynz just built
urls = re.findall(r"<loc>([^<]+)</loc>", Path("public/sitemap.xml").read_text(encoding="utf-8"))
if not urls:
    sys.exit("indexnow: no URLs in public/sitemap.xml")

body = json.dumps({"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as res:
        print(f"indexnow: sent {len(urls)} URLs, HTTP {res.status}")
except Exception as exc:                        # never fail the pipeline over a ping
    print(f"indexnow: ping failed: {exc}")
