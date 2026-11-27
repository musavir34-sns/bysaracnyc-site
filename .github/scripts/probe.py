import re, urllib.request
H={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36","Accept-Language":"en-US,en;q=0.9","Cookie":"CONSENT=YES+1; SOCS=CAI"}
C="UCofX87-hxAuK94acYpXR6fA"
for u in [f"https://www.youtube.com/channel/{C}/streams", f"https://www.youtube.com/embed/live_stream?channel={C}", "https://www.youtube.com/watch?v=Fac94OHRV9w", f"https://www.youtube.com/@sibelsarac55/live"]:
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30); p=r.read().decode("utf-8","replace")
        print("URL",u,"->",r.geturl(),"len",len(p))
        print("  isLiveNow",re.findall(r'"isLiveNow":\w+',p)[:2],"LIVEstyle",len(re.findall(r'"style":"LIVE"',p)),"BADGE_LIVE",len(re.findall(r'LIVE_NOW',p)))
        print("  vids",re.findall(r'"videoId":"([\w-]{11})"',p)[:4],"title",re.findall(r'<title>[^<]{0,80}',p)[:1])
        print("  consent/bot",('consent.youtube' in p, 'Sign in to confirm' in p, 'unusual traffic' in p))
        i=p.find('"style":"LIVE"')
        if i>0: print("  near LIVE:", re.findall(r'"videoId":"([\w-]{11})"',p[max(0,i-3000):i])[-1:])
    except Exception as e: print("URL",u,"ERR",e)
