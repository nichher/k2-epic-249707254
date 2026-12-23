"""Control: same astrometric test on independently known tight pairs, imaged singles, field stars."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/dr4/code')
from common import *
R=[r for r in csv.DictReader(l for l in open(__import__('os').path.dirname(__import__('triceratops').__file__)+'/data/mamajek_dwarf_sequence.csv') if l[0]!='#')]
def seq(a,b):
    x=np.array([(float(r[a]),float(r[b])) for r in R if r[a] and r[b] and r['Msun'] and float(r['Msun'])<1.5]); x=x[np.argsort(x[:,0])]; return lambda m: np.interp(m,x[:,0],x[:,1])
MGs,MKs,MofK=seq('Msun','M_G'),seq('Msun','M_Ks'),seq('M_Ks','Msun')
H={r['source_id']:r for r in csv.DictReader(open(ROOT+'/external/gaia_dr4_koi/data/hosts_dr4.csv'))}; Fd={r['source_id']:r for r in csv.DictReader(open(D+'/dl/field.csv'))}
csv.field_size_limit(10**8); L=[l for l in csv.reader(open(D+'/out/ctl_kraus.csv'))]; L+=[[*l.split()[:1],'field'+l.split()[0][-5:],l.split()[1],'','',''] for l in open(D+'/dl/ctl/ids_field.txt')]; L=[[SID,'TARGET','target','','','']]+L
out=[]
for sid,nm,typ,dk,sep,pa in L:
    p=f'{D}/dl/ctl/EPOCH_ASTROMETRY_{sid}.csv' if typ!='target' else f'{D}/dl/EPOCH_ASTROMETRY_{sid}.csv'
    if not os.path.exists(p): continue
    raw=list(csv.DictReader(open(p))); mp=np.mean([('true' in r['multipeak']) or r['blended']=='true' for r in raw])
    try: s=Star(p,jit=0.02)
    except Exception as x: print(nm,typ,'load failed',repr(x)[:60],'multipeak frac',round(mp,2)); continue
    h=H.get(sid); f=Fd.get(sid); G=float(h['G'] if h else f['phot_g_mean_mag'] if f else 13.888); ru=(h['ruwe'] if h else f['ruwe'] if f else '0.926')
    ac=s.accel(); fl=ac>25 or s.c5>2*(s.n-5); pd=np.nan
    if typ=='NRMbin' and s.n>10:
        dk=float(dk); sep=float(sep); plx=s.x[4] if s.x[4]>.3 else 1.; K0=0; MK=MKs(.95 if h['teff'] in('','nan') or float(h['teff'])>5600 else .85); m1=float(MofK(MK)); m2=float(MofK(MK+dk)); q=min(1,m2/m1); fr=10**(-.4*(MGs(m2)-MGs(m1))); pc=q/(1+q)-fr/(1+fr)
        rng=np.random.default_rng(2); n=6000; e=rng.random(n)**(1/1.4)*.95; ci=rng.uniform(-1,1,n); w,Om,ph=rng.uniform(0,2*np.pi,(3,n))
        la=rng.uniform(np.log(.4),np.log(4),n); a=sep/plx*np.exp(la); P=np.sqrt(a**3/(m1+m2))
        A=np.cos(w)*np.cos(Om)-np.sin(w)*np.sin(Om)*ci; B=np.cos(w)*np.sin(Om)+np.sin(w)*np.cos(Om)*ci; F=-np.sin(w)*np.cos(Om)-np.cos(w)*np.sin(Om)*ci; g=-np.sin(w)*np.sin(Om)+np.cos(w)*np.cos(Om)*ci
        def xy(t):
            E=kepler(2*np.pi*t[None]/P[:,None]-ph[:,None],e[:,None]); X=np.cos(E)-e[:,None]; Y=np.sqrt(1-e*e)[:,None]*np.sin(E); return (a*plx)[:,None]*(B[:,None]*X+g[:,None]*Y),(a*plx)[:,None]*(A[:,None]*X+F[:,None]*Y)
        x,y=xy(np.array([2013.5-2017.5])); r=np.hypot(x,y)[:,0]; ok=abs(r/sep-1)<.12
        _,s2=s.dchi2(pc*xy(s.t)[0],pc*xy(s.t)[1]); pd=float(np.mean(s2[ok]>25)); extra=f'q={q:.2f} pc={pc:.3f} a~{sep/plx:.0f}AU'
    else: extra=''
    out.append(dict(name=nm,type=typ,G=round(G,2),ruwe=ru[:5],n=s.n,chi2=round(s.c5,1),accel=round(ac,1),mpfrac=round(mp,2),dK=dk,sep=sep,flag=int(fl),pred=round(pd,2),extra=extra)); print(*out[-1].values(),flush=True)
w=csv.DictWriter(open(D+'/out/control.csv','w'),fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for t in('NRMbin','NRMsingle','field','highruwe'):
    o=[x for x in out if x['type']==t]; print(t,'flagged',sum(x['flag'] for x in o),'of',len(o), 'predicted %.1f'%sum(x['pred'] for x in o) if t=='NRMbin' else '')
