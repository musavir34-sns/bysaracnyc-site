"""Reads Sibel Saraç's YouTube channel statistics via the YouTube Data API v3
and writes istatistik.json for the website. On any error the old file is kept."""
import json, os, sys, urllib.request, urllib.parse
from datetime import datetime, timezone

CHANNEL = "UCofX87-hxAuK94acYpXR6fA"  # @sibelsarac55
OUT = "istatistik.json"
KEY = os.environ.get("YT_API_KEY", "").strip()
if not KEY:
    print("YT_API_KEY missing; nothing changed")
    sys.exit(0)

url = "https://www.googleapis.com/youtube/v3/channels?" + urllib.parse.urlencode(
    {"part": "statistics", "id": CHANNEL, "key": KEY})
try:
    data = json.load(urllib.request.urlopen(url, timeout=30))
    st = data["items"][0]["statistics"]
    new = {
        "subscribers": int(st["subscriberCount"]),
        "videos": int(st["videoCount"]),
        "views": int(st["viewCount"]),
    }
except Exception as e:
    print("fetch failed:", type(e).__name__)  # the message could contain the URL with the key
    sys.exit(0)

try:
    old = json.load(open(OUT, encoding="utf-8"))
except Exception:
    old = {}
if all(old.get(k) == v for k, v in new.items()):
    print("no change:", new)
    sys.exit(0)
new["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(new, open(OUT, "w", encoding="utf-8"), indent=1)
print("changed:", new)
