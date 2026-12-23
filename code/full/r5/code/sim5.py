"""r3/code/sim.py orbits again (same priors, seeds), storing dchi2, rv flag, separation, logP, parallax shift. usage sim5.py TAG [key=value]"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
s=open(ROOT+'/r3/code/sim.py').read()
def R(a,b):
    global s; assert s.count(a)==1,a[:50]; s=s.replace(a,b)
R("dc,s2=S.dchi2(pc*dx,pc*dy)","sig=pc*(dx*S.sn+dy*S.cs); dc,s2=S.dchi2(pc*dx,pc*dy); dplx=(sig/S.w)@PIN[4]*(1 if O['sgn']>0 else -1)")
R("qs=np.r_[","PIN=np.linalg.pinv(S.A/S.w[:,None]); qs=np.r_["); R("nsK=3.)","nsK=3.,sgn=1)"); R("info=np.zeros((len(qs),n,3),'f4')","info=np.zeros((len(qs),n,6),'f4')")
R("info[i]=np.column_stack([a,sep*1000,dc])","info[i]=np.column_stack([a,sep*1000,dc,np.log10(P*365.25),dplx,dv])"); R("/r3/out/surv_{tag}.npz","/r5/out/sim_{tag}.npz")
exec(compile(s,'sim5','exec'))
print('plx fit',S.x[4],'jit',S.j,'n',S.n,'c5',S.c5,'raw',S.chi2_raw)
