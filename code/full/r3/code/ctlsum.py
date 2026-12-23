import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import pandas as pd,numpy as np,json
R=ROOT+'/r3/'; c=pd.read_csv(R+'out/ctlpix.csv',header=None,names='epic mag ch ph x y bad n'.split()); c=c[c.n>=5]; J=json.load(open(R+'out/cen.json')); o=np.array(J['obs'])
rs=lambda v:1.4826*np.median(abs(v-np.median(v))); T=c[c.ph==0]
for l,q in(('same times',T),('all phases',c),('all, |offset|<.5 only',c[np.hypot(c.x,c.y)<.5])):
    print(l,len(q),'stars',q.epic.nunique(),'mean',q[['x','y']].mean().round(3).tolist(),'sd',q[['x','y']].std().round(3).tolist(),'robust',round(rs(q.x),3),round(rs(q.y),3),'frac |x|>',round(np.mean(abs(q.x)>=o[0]),3),'|y|>=',round(np.mean(abs(q.y)>=o[1]),3),'radius>=',round(np.mean(np.hypot(q.x,q.y)>=np.hypot(*o)),3))
q=c[np.hypot(c.x,c.y)<.5]; C=np.cov(q[['x','y']].T); d=o-q[['x','y']].mean().values; m2=d@np.linalg.inv(C)@d; m=(q[['x','y']]-q[['x','y']].mean()).values; mm=np.einsum('ij,jk,ik->i',m,np.linalg.inv(C),m); print('Mahalanobis2',m2,'gauss p',np.exp(-m2/2),'empirical p',np.mean(mm>=m2),'n',len(q),'same-time stars p',np.mean(np.einsum('ij,jk,ik->i',(T[['x','y']]-q[['x','y']].mean()).values,np.linalg.inv(C),(T[['x','y']]-q[['x','y']].mean()).values)>=m2))
json.dump(dict(cov=C.tolist(),mean=q[['x','y']].mean().tolist(),p_emp=float(np.mean(mm>=m2)),m2=float(m2),p_g=float(np.exp(-m2/2)),nstar=int(q.epic.nunique()),n=len(q),frac_y=float(np.mean(abs(q.y)>=o[1])),frac_r=float(np.mean(np.hypot(q.x,q.y)>=np.hypot(*o)))),open(R+'out/ctlsum.json','w'))
