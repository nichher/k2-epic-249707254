import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.argv=['x']; exec(open(ROOT+'/r3/code/trace.py').read().split("for a,b in((0,.5)")[0])
def LX(q,h,ps,pr): 
    k=np.interp(q,S.q,S.dK_excess); w=abs(U.q-max(q,.55))<.15; n=((abs(U.delta-(rh+k))<h)&w).sum(); return (n+ps)/(w.sum()+pr)/np.mean(abs(rs-rh)<h),n,w.sum()
for q in(.6,.7,.8,.9,.95,1.): print(q,[tuple(np.round(LX(q,.1,p,1),4)) for p in(1,.1333)],'KDE',round(float(np.interp(q,qc,L1)),4))
for p in(0,.1333,1): print('added count',p,'FPP own %.4f%%'%(100*.0832*np.sum(h2*s2*np.array([min(1.5,LX(q,.1,p,1)[0]) for q in qc]))))
