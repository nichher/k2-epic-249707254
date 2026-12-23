import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r2/code')
import io,contextlib
from lum2 import *
r,good,loc=resid(d,'p4'); r3,_,_=resid(d,'plx3'); d['r']=r.reindex(d.index); good=good.reindex(d.index,fill_value=False); loc=loc.reindex(d.index,fill_value=False); d['r3']=r3.reindex(d.index)
# pairs: the primary's DR4 parallax is often missing/bad -> use DR3 r3 if p4 missing
d['rb']=d.r.where(np.isfinite(d.r),d.r3); rh=float(d.r[d.source_id==HID].iloc[0]); cut=rh-.10; print('host',round(rh,3),'PASS if r >=',round(cut,3))
Rm=[z for z in __import__('csv').DictReader(l for l in open(__import__('os').path.dirname(__import__('triceratops').__file__)+'/data/mamajek_dwarf_sequence.csv') if l[0]!='#')]
x=np.array([(float(z['Msun']),float(z['M_G']),float(z['M_Ks'])) for z in Rm if z['M_G'] and z['M_Ks'] and z['Msun'] and float(z['Msun'])<1.3]); x=x[np.argsort(x[:,0])]
MG1=np.interp(.85,x[:,0],x[:,1]); q_of=lambda dG:np.interp(MG1+dG,x[::-1,1],x[::-1,0])/.85
def rep(l,b,show=False):
    b=b[np.isfinite(b.rb)]; n=len(b); 
    if n==0: print(l,'n=0'); return
    o=[]
    for nm,c in(('lenient r>=rh-.1',cut),('r>=rh',rh)):
        k=int((b.rb>=c).sum()); u=1. if k==n else beta.ppf(.95,k+1,n-k); o.append(f'{nm}: {k}/{n}={k/n:.3f} UL95 {u:.3f}')
    print('%-46s'%l,' | '.join(o),'| med r %.2f'%b.rb.median()); 
    if show:
        s=b[b.rb>=cut]; print(s[[c for c in('source_id','teff','fe_h','logg','plx3','p4','ruwe3','ruwe4','sep','dG','q','fr','m2','rb','solution_type','rv_comp_2','flag_sp') if c in s]].round(3).to_string(index=False))
    return b
base=d.ks_msigcom<.04
print('single-star pass P(r>=cut), P(r>=rh) over all good',np.mean(d.r[good]>=cut).round(3),np.mean(d.r[good]>=rh).round(3))
P=pd.read_csv(R+'dl/pairs.csv'); P['sep']=np.hypot((P.nra-P.ra0)*np.cos(np.radians(P.dec0)),P.ndec-P.dec0)*3600; P=P.merge(d,left_on='sid',right_on='source_id'); P['dG']=P.ng-P.phot_g_mean_mag; P['q']=q_of(P.dG.clip(lower=0))
P=P[P.dG>-.05].sort_values('dG').drop_duplicates('sid'); ok=P.nplx.isna()|(abs(P.nplx-P.plx3)<5*np.hypot(P.nplxe,.05)+.3); print('pairs total',len(P),'plx-inconsistent',(~ok).sum(),'annulus 2-2.5" with dG<3.2 & no plx match:',((P.sep>2)&(P.dG<3.2)&~ok).sum())
A=P[ok&(P.dG<3.2)]
B1=rep('(c) pairs <2.0", q>0.6',A[A.sep<2.0]); rep('    0.8<q<=1',A[(A.sep<2)&(A.q>.8)]); rep('    0.6<q<=0.8',A[(A.sep<2)&(A.q<=.8)]); rep('    sep<1.5',A[A.sep<1.5]); rep('    logg>4.0 only',A[(A.sep<2)&(A.logg>4)]); rep('    Teff within 200 K, FeH within .25',A[(A.sep<2)&(abs(A.teff-5223)<200)&(abs(A.fe_h+.23)<.25)]); rep('    flag_sp=0',A[(A.sep<2)&(A.flag_sp==0)])
rep('    q 0.4-0.6 (sep<2)',P[ok&(P.sep<2)&(P.dG>=3.2)&(P.q>.4)])
M['fr']=M.fluxratio; Mb=M.merge(d,on='source_id').merge(T[['source_id','solution_type','significance','period']].drop_duplicates('source_id'),on='source_id',how='left'); Mb['q']=Mb.m2/Mb.m1; Mb=Mb[Mb.q>.6].drop_duplicates('source_id')
S_=Mb[(Mb.fluxratio_lower>.1)]; rep('(b) DR4 orbits q>.6, fluxratio_lower>.1',S_); rep('    same, significant>10',S_[S_.significance>10]); rep('(b2) DR4 orbits q>.6, dark or unknown light',Mb[~(Mb.fluxratio_lower>.1)])
s2=T[T.solution_type.str.contains('SB2|VIMO|Eclips')].merge(d,on='source_id'); s2['q']=s2.semi_amplitude_primary/s2.semi_amplitude_secondary; s2.loc[s2.q>1,'q']=1/s2.q; rep('(a) DR4 SB2/EB orbits',s2.drop_duplicates('source_id'))
g2=d[np.isfinite(d.rv_comp_2)&(abs(d.rv_comp_2-d.rv_comp_1)<200)&(abs(d.rv_comp_2-d.rv_comp_1)>15)]; rep('(a2) GALAH two-component spectra, cleaned',g2)
rep('(a3) DR4 double-lined flag (fraction>0.5)',d[d.fraction_double_lined>.5]); rep('(d) DR4 RVS SB2 assumed',d[d.rv_assumed_sb2.astype(str)=='true'])
U=pd.concat([A[A.sep<2],S_[S_.significance>10],s2,g2[g2.fraction_double_lined>.5]]).drop_duplicates('source_id'); rep('ALL strict, unique stars',U,True)
U.to_csv(R+'out/binctl.csv',index=False); d[['source_id','teff','fe_h','rb','r','ruwe4','logg']].assign(good=good,loc=loc).to_csv(R+'out/lum_all.csv',index=False)
print('---- extra (descriptive, after the headline)')
for lab,s in (('pairs with RUWE(DR3)<1.4',A[(A.sep<2)&(A.ruwe3<1.4)]),('pairs with RUWE>5',A[(A.sep<2)&(A.ruwe3>5)])): rep(lab,s)
w=lambda s:((s.rb>=cut)&(s.rb<=rh+.10)); n=len(U[np.isfinite(U.rb)]); k=int(w(U).sum()); ps=float(np.mean((d.r[loc]>=cut)&(d.r[loc]<=rh+.1))); print('window rh+-.1: binaries',k,n,'singles share',round(ps,3),'LR',round(k/n/ps,4),'UL',round(beta.ppf(.95,k+1,n-k)/ps,4))
ps1=float(np.mean(d.r[loc]>=cut)); print('single pass local',round(ps1,3)); 
b2=Mb[~(Mb.fluxratio_lower>.1)]; print(b2.solution_type.value_counts().to_dict()); 
for st in b2.solution_type.dropna().unique(): rep('  b2 '+st,b2[b2.solution_type==st])
