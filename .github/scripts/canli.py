"""Checks whether the YouTube channel is live and writes canli.json.
On any error the safe default is "not live", so a stale banner never stays up."""
import json, re, sys, urllib.request, html
from datetime import datetime, timezone

CHANNEL = "UCofX87-hxAuK94acYpXR6fA"  # @sibelsarac55
# The watch and /live pages ask datacenter IPs to sign in; the channel's Streams tab does not.
URL = f"https://www.youtube.com/channel/{CHANNEL}/streams"
OUT = "canli.json"
LIVE_MARKS = ("THUMBNAIL_OVERLAY_BADGE_STYLE_LIVE", '"style":"LIVE"', "BADGE_STYLE_TYPE_LIVE_NOW")

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def check():
    req = urllib.request.Request(URL, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36",
        "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
        "Cookie": "CONSENT=YES+1; SOCS=CAI",
    })
    page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    order = []
    for m in re.finditer(r'"videoId":"([\w-]{11})"', page):
        if not order or order[-1][0] != m.group(1):
            if m.group(1) not in [o[0] for o in order]:
                order.append((m.group(1), m.start()))
    order = order[:6]  # live streams are listed first
    for n, (vid, pos) in enumerate(order):
        stop = order[n + 1][1] if n + 1 < len(order) else pos + 15000
        seg = page[pos:stop]
        if any(k in seg for k in LIVE_MARKS):
            t = (re.search(r'"title":\{"content":"((?:[^"\\]|\\.)*)"', seg)
                 or re.search(r'"title":\{"runs":\[\{"text":"((?:[^"\\]|\\.)*)"', seg))
            title = json.loads('"' + t.group(1) + '"') if t else ""
            return {"live": True, "id": vid, "title": html.unescape(title)}
    return {"live": False}

try:
    new = check()
except Exception as e:
    print("check failed:", e)
    new = {"live": False}

try:
    old = json.load(open(OUT, encoding="utf-8"))
except Exception:
    old = {}

if new.get("live") == old.get("live") and new.get("id") == old.get("id"):
    print("no change:", new)
    sys.exit(0)

if new.get("live"):
    new["since"] = now()
json.dump(new, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("changed:", new)
