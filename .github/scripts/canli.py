"""Checks whether the YouTube channel is live and writes canli.json.
On any error the safe default is "not live", so a stale banner never stays up."""
import json, re, sys, urllib.request, html
from datetime import datetime, timezone

CHANNEL = "UCofX87-hxAuK94acYpXR6fA"  # @sibelsarac55
URL = f"https://www.youtube.com/channel/{CHANNEL}/live"
OUT = "canli.json"

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def check():
    req = urllib.request.Request(URL, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36",
        "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
        "Cookie": "CONSENT=YES+1; SOCS=CAI",
    })
    resp = urllib.request.urlopen(req, timeout=30)
    page = resp.read().decode("utf-8", "replace")
    print("debug url:", resp.geturl(), "len:", len(page),
          "isLiveNow:", re.findall(r'"isLiveNow":\w+', page)[:2],
          "canon:", re.findall(r'<link rel="canonical" href="[^"]+"', page)[:1],
          "title:", re.findall(r"<title>[^<]*", page)[:1],
          "videoIds:", re.findall(r'"videoId":"([\w-]{11})"', page)[:3])
    canon = re.search(r'<link rel="canonical" href="https://www\.youtube\.com/watch\?v=([\w-]{11})"', page)
    live = re.search(r'"isLiveNow":true', page)
    if not (canon and live):
        return {"live": False}
    t = re.search(r'<meta name="title" content="([^"]*)"', page)
    return {"live": True, "id": canon.group(1), "title": html.unescape(t.group(1)) if t else ""}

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
