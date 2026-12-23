import urllib.request,urllib.parse,sys
u=sys.argv[1]; q=sys.argv[2]; o=sys.argv[3]
d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode()
try: t=urllib.request.urlopen(u,d,timeout=110).read(); open(o,'wb').write(t); print(len(t)); print(t[:1500].decode())
except urllib.error.HTTPError as e: print(e.code,e.read()[:600])
except Exception as e: print(repr(e)[:300])
