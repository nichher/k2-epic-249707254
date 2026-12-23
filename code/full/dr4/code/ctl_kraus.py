import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import re,csv,numpy as np
K=ROOT+'/dr4/dl_kraus/'
f=lambda s:float(re.sub(r'[\s$].*','',s.strip().replace('$',' ')))
nrm={}
for l in open(K+'nrmtable.tex'):
    m=re.match(r'\s*KOI-(\d+)\s*&([^&]*)&([^&]*)&([^&]*)&([^\\]*)',l)
    if m: nrm[int(m[1])]=(f(m[3]),f(m[4]),f(m[5]))
det=set(int(x) for t in('dettable3b.tex','nrmtable.tex','bintable3b.tex','detFPtable3b.tex','binFPtable3b.tex','tritable3b.tex') for x in re.findall(r'KOI-(\d+)',open(K+t).read()))
lim={}
for l in open(K+'nrmlimtable.tex'):
    p=l.split('&'); m=re.match(r'\s*KOI-(\d+)',l)
    if m: 
        try: lim[int(m[1])]=[float(re.sub(r'\\.*','',x)) for x in p[4:8]]
        except Exception: pass
hk={r['kepid']:r for r in csv.DictReader(open(ROOT+'/external/gaia_dr4_koi/data/hosts_dr4.csv'))}
k2={}
for kid,r in hk.items():
    for x in re.findall(r'K(\d{5})\.',r['kois']): k2[int(x)]=kid
out=[]
for k,v in sorted(nrm.items()):
    r=hk.get(k2.get(k)); print(k,v, r and (r['source_id'],r['G'][:6],r['plx'][:6],r['ruwe'][:5]))
    if r: out.append((r['source_id'],f'KOI{k}','NRMbin',v[0],v[1],v[2]))
S=[(k,hk[k2[k]]) for k in sorted(lim) if k not in det and k2.get(k) in hk and 13.0<float(hk[k2[k]]['G'] or 0)<14.9 and lim[k][2]>1.5]
print('singles',len(S)); S=S[::max(1,len(S)//16)][:16]
for k,r in S: print(k,r['source_id'],r['G'][:6],r['plx'][:6],r['ruwe'][:5],lim[k]); out.append((r['source_id'],f'KOI{k}','NRMsingle','','',''))
csv.writer(open(ROOT+'/dr4/out/ctl_kraus.csv','w')).writerows(out)
