import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.argv=['x']
R3=ROOT+'/r3/'
import json,glob,numpy as np,pandas as pd
qc=(np.arange(200)+.5)/200
def s1(tag):
    d=np.load(R3+f'out/surv_{tag}.npz'); k=d['keep']; return np.interp(qc,d['qs'],(~k[:,:,2]).mean(1)*float(d['tot'])),np.interp(qc,d['qs'],(~(k[:,:,0]|k[:,:,1]|k[:,:,2])).mean(1)*float(d['tot'])),float(d['tot'])
S=pd.read_csv(R3+'out/surv2_main.csv'); i2,b2=np.interp(qc,S.q,S.s_dssi*S.rate),np.interp(qc,S.q,S.s_both*S.rate)
def e1(c):
    T=[];P=np.zeros(200);Q=np.zeros(200);Ss=[]
    F=glob.glob(R3+f'out/imp_{c}_*.npz')
    for f in F:
        x=np.load(f); N=int(x['STP_N']); w=lambda n:np.nan_to_num(np.exp(x[n+'_lnL']+x[n+'_lw']))/N
        T.append(w('TTP').sum()); b=lambda n:np.bincount(np.minimum((x[n+'_q']*199.999).astype(int),199),w(n),200); P+=b('PTP');h=b('STP');Q+=h;Ss.append(h.sum()/T[-1])
    n=sum(T); return P/n,Q/n,np.std(Ss)/len(Ss)**.5
def e2(tag):
    v=[]
    for f in glob.glob(R3+f'out/ev/K2SFF_{tag}_*.json'):
        f=json.load(open(f)); v.append([np.exp(f[i]['lnZ']-f[0]['lnZ'])*np.array(f[i]['qhist']) for i in(1,2)]); print(tag,'code2 ESS',[round(z['ESS']) for z in f])
    return np.mean(v,0)
fp=lambda P,Q,W:100*(Q*W).sum()/(1.00093+(P*W).sum()+(Q*W).sum())
for c,t2,sv in(('adopt','0.84_0.76','main'),('tic','0.9_0.730158','tic')):
    P1,Q1,er=e1(c); P2,Q2=e2(t2); a1,c1,tot=s1(sv); am,cm,tm=s1('main')
    print(c,'STP/TP code1 %.4f+-%.4f code2 %.4f'%(Q1.sum(),er,Q2.sum()),'PTP/TP %.3f %.3f'%(P1.sum(),P2.sum()),'rate code1 %.3f (main %.3f) code2 %.3f'%(tot,tm,S.rate[0]))
    for l,W1,W2 in(('imaging',a1,i2),('both',c1,b2)):
        print('  ',l,'E1S1 %.3f E1S2 %.3f E2S1 %.3f E2S2 %.3f'%(fp(P1,Q1,W1),fp(P1,Q1,W2),fp(P2,Q2,W1),fp(P2,Q2,W2)))
    for a in np.arange(.5,1,.1): k=(qc>=a)&(qc<a+.1); print('   q %.1f STP/TP c1 %.5f c2 %.5f | S img c1 %.3f c2 %.3f'%(a,Q1[k].sum(),Q2[k].sum(),a1[k].mean(),i2[k].mean()))
