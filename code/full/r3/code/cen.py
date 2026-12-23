"""Empirical centroid error: add the measured signal, placed exactly on the target, to 44 signal-free phases and re-measure its position."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.argv=['x']
src=open(ROOT+'/r3/code/pix.py').read().split('# neighbours')[0]; exec(src)
def pos(Av,K=Cid):
    f=lambda x,y:(lambda m:(lambda a:float((Av-a*m)@K@(Av-a*m)))(max(0,(m@K@Av)/(m@K@m))))(img(v[4:],v[1]+x,v[2]+y).ravel()[use])
    from scipy.optimize import minimize
    r=minimize(lambda q:f(*q),[0,0],method='Nelder-Mead',options=dict(xatol=.003,fatol=.01,initial_simplex=[[-.1,-.1],[.15,0],[0,.15]])); return r.x
T=img(v[4:],v[1],v[2]).ravel()[use]*tot*1.2e-3
pp=np.array([pos(T+a) for a in null]); obs=pos(A[use]); per_=np.array([pos(np.nan_to_num(q)[use]) for q in per])
print('injected offsets px mean',pp.mean(0),'sd',pp.std(0)); print('observed',obs,'arcsec',obs*3.98); print('per transit',per_.round(2).tolist(),'sd/sqrt6',per_.std(0,ddof=1)/6**.5)
C2=np.cov(pp.T); d=obs-pp.mean(0); m2=d@np.linalg.inv(C2)@d; print('Mahalanobis^2 of target position',m2,'p',np.exp(-m2/2),'rank',np.mean([ (q-pp.mean(0))@np.linalg.inv(C2)@(q-pp.mean(0))>=m2 for q in pp]))
json.dump(dict(inj_sd=pp.std(0).tolist(),inj_mean=pp.mean(0).tolist(),obs=obs.tolist(),m2=float(m2),per=per_.tolist(),cov=C2.tolist()),open(R+'out/cen.json','w'))
