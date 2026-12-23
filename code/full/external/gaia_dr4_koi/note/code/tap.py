"""Usage: python3 -I tap.py OUT.csv 'ADQL' ['base']  - Gaia TAP sync with retries"""
import sys,urllib.request,urllib.parse,time
B={'esa':'https://gea.esac.esa.int/tap-server/tap/sync','aip':'https://gaia.aip.de/tap/sync','nea':'https://exoplanetarchive.ipac.caltech.edu/TAP/sync'}
o,q=sys.argv[1:3]; b=B[sys.argv[3] if len(sys.argv)>3 else 'esa']
for i in range(12):
    try:
        d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode()
        t=urllib.request.urlopen(b,d,timeout=100).read(); open(o,'wb').write(t); print(o,len(t),t.count(b'\n')); break
    except urllib.error.HTTPError as e:
        m=e.read()[:400].decode(errors='replace'); print(e.code,m.replace('\n',' ')[-300:],flush=True)
        if e.code==400: break
        time.sleep(8)
    except Exception as e: print(repr(e)[:150],flush=True); time.sleep(8)
