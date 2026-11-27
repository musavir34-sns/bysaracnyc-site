import re, urllib.request
H={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36","Accept-Language":"en-US,en;q=0.9","Cookie":"CONSENT=YES+1; SOCS=CAI"}
u="https://www.youtube.com/channel/UCofX87-hxAuK94acYpXR6fA/streams"
p=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read().decode("utf-8","replace")
print("PROBE live tokens:",sorted(set(re.findall(r'[A-Z_]*LIVE[A-Z_]*',p)))[:30])
print("PROBE watching:",re.findall(r'[\d,.]+ (?:watching|izliyor)[^"]{0,20}',p)[:3])
i=p.find('Fac94OHRV9w'); seg=p[i:i+6000]
print("PROBE seg tokens:",sorted(set(re.findall(r'"(?:style|badgeStyle|text|simpleText|content)":"([^"]{1,40})"',seg)))[:40])
ids=[]; [ids.append(x) for x in re.findall(r'"videoId":"([\w-]{11})"',p) if x not in ids]
print("PROBE first ids:",ids[:4])
