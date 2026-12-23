import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.argv=['x']; exec(open(ROOT+'/r3/code/path2.py').read().split("print('Lam2")[0])
Lz=np.load(R+'out/lam.npz'); L1=np.interp(qc,Lz['qg'],Lz['adopted']); L10=np.interp(qc,Lz['qg'],Lz['bw10']); d=np.load(R+'out/surv_main.npz'); s1=np.interp(qc,d['qs'],(~(d['keep'][:,:,0]|d['keep'][:,:,1]|d['keep'][:,:,2])).mean(1)*float(d['tot'])); s2=np.interp(qc,S.q,S.s_both*S.rate)
def q1(n):
    h=np.zeros(200)
    for f in glob.glob(R+'out/imp_adopt_*.npz'):
        c=np.load(f); w=np.nan_to_num(np.exp(c[n+'_lnL']+c[n+'_lw'])); h+=np.bincount(np.minimum((c[n+'_q']*199.999).astype(int),199),w,200)
    return h/h.sum()
h1=q1('STP'); h2=np.mean([f[2]['qhist'] for f in [json.load(open(x)) for x in glob.glob(R+'out/ev/K2SFF_0.84_0.76_*.json')]],0)
for a,b in((0,.5),(.5,.6),(.6,.7),(.7,.8),(.8,.9),(.9,.95),(.95,1.01)): k=(qc>=a)&(qc<b); print(a,b,'STP share TRI %.3f own %.3f'%(h1[k].sum(),h2[k].sum()))
z1,z2=np.exp(-26.45+24.06),o.get('x',.0832)
for l,h,z in(('TRI like',h1,.0925),('own like',h2,.0832)):
    for sl,s in(('S1',s1),('S2',s2)):
        for ll,L_ in(('Lam1',L1),('Lam1 bw.1',L10),('Lam2',L),('none',1)): print(l,sl,ll,'%.4f%%'%(100*z*np.sum(h*s*L_)))
