import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import subprocess,sys,os,pandas as pd,io,urllib.request,urllib.parse,time
from concurrent.futures import ThreadPoolExecutor as X
R=ROOT+'/r2/dl/'; ids=pd.read_csv(R+'galah.csv').gaiadr3_source_id.values; os.makedirs(R+'c',exist_ok=True)
Q={'src':"SELECT source_id,phot_g_mean_mag,parallax,parallax_error,tentative_parallax_bias,ruwe,pmra,pmdec,ipd_frac_multi_peak,rv_assumed_sb2,fraction_double_lined FROM gaiadr4.gaia_source",
 'tbo':"SELECT source_id,solution_type,significance,period,eccentricity,semi_amplitude_primary,semi_amplitude_primary_error,semi_amplitude_secondary,semi_amplitude_secondary_error,mass_ratio,flags FROM gaiadr4.nss_two_body_orbit",
 'mas':"SELECT * FROM gaiadr4.nss_masses"}
def go(a):
    k,i=a; f=R+f'c/{k}_{i}.csv'
    if os.path.exists(f): return
    n=1500; q=Q[k]+' WHERE source_id IN ('+','.join(map(str,ids[i:i+n]))+')'
    for z in range(8):
        try: t=urllib.request.urlopen('https://gea.esac.esa.int/tap-server/tap/sync',urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(),timeout=100).read(); assert t.startswith(b's'); open(f,'wb').write(t); return
        except Exception as e: m=repr(e)[:80]; time.sleep(6+3*z)
    print('FAIL',k,i,m,flush=True)
J=[(k,i) for k in('src','tbo','mas') for i in range(0,len(ids),1500)]
with X(4) as p: list(p.map(go,J))
print('done',len(os.listdir(R+'c')),'of',len(J))
