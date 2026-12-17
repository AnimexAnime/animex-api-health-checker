"""ANiMExANiME Universe TECH - API Health Checker.
Check sites/APIs YOU own or are allowed to monitor. Stdlib only, no secrets.
Usage: python3 health_check.py https://example.com https://github.com/AnimexAnime
       python3 health_check.py --file urls.txt
"""
import sys, time, urllib.request, urllib.error
def check(url):
    start=time.time()
    req=urllib.request.Request(url,headers={'User-Agent':'ANiMExANiME-HealthChecker/1.0'})
    try:
        with urllib.request.urlopen(req,timeout=10) as r: code=r.status
    except urllib.error.HTTPError as e: code=e.code
    except Exception as e: return url,'DOWN',round((time.time()-start)*1000),str(e)
    ms=round((time.time()-start)*1000)
    return url,('UP' if code<400 else 'ERROR'),ms,f'HTTP {code}'
def main():
    args=sys.argv[1:]
    if not args: print(__doc__); args=['https://github.com/AnimexAnime']
    if args[0]=='--file': args=[l.strip() for l in open(args[1]) if l.strip() and not l.startswith('#')]
    up=0
    for u in args:
        url,status,ms,detail=check(u); up+=status=='UP'
        print(f'{status:5} {ms:5} ms  {url}  ({detail})')
    print(f'Summary: {up}/{len(args)} up')
    sys.exit(0 if up==len(args) else 1)
if __name__=='__main__': main()
