"""own fold (not ephem.prep): local quadratic per transit with the transit masked; red-noise factor from 3.5 h bins; also mass table"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,pandas as pd
R=ROOT+'/r3/'; P,T0,T14=15.50222,3192.4771,3.54/24
def fold(a,hw=.55):
    if a=='own': z=np.load(ROOT+'/review/data/own_lc.npy'); t,f=z[:,0],z[:,1]; k=(z[:,3]>0)&np.isfinite(t+f); t,f=t[k],f[k]
    else: z=np.load(f'{ROOT}/external/k2w/lc/249707254_{a}.npz'); t,f=z['t'],z['f']; k=np.isfinite(t+f); t,f=t[k],f[k]
    D=[];
    for n in range(-2,4):
        x=t-T0-n*P; w=abs(x)<hw; x,y=x[w],f[w]/np.median(f[w]); o=abs(x)>.6*T14; g=o.copy()
        for _ in range(5):
            p=np.polyfit(x[g],y[g],2); r=y/np.polyval(p,x)-1; s=1.4826*np.median(abs(r[g])); g=o&(abs(r)<4*s)
        k=~o|g; D.append(np.column_stack([x[k],(r+1)[k],np.full(k.sum(),n)]))
    D=np.concatenate(D); o=abs(D[:,0])>.6*T14; s=D[o,1].std(); b=[]
    for n in range(-2,4):
        q=D[o&(D[:,2]==n)]; i=np.floor(q[:,0]/T14); b+=[(q[i==j,1].mean()-1)*np.sqrt((i==j).sum()) for j in np.unique(i) if (i==j).sum()>=4]
    beta=max(1,np.std(b)/s); return D,s,beta
if __name__=='__main__':
    for a in('K2SFF','EVEREST','own'):
        D,s,b=fold(a); i=abs(D[:,0])<.3*T14; dep=1-D[i,1].mean(); print(a,len(D),'sigma ppm %.0f beta %.2f depth %.0f'%(s*1e6,b,dep*1e6)); k=abs(D[:,0])<.4
        np.savetxt(R+f'out/lc_{a}.txt',np.column_stack([abs(D[k,0]),D[k,1],np.full(k.sum(),s*b)])); open(R+f'out/dep_{a}.txt','w').write(str(dep))
    m=pd.read_csv(__import__('os').path.dirname(__import__('triceratops').__file__)+'/data/mamajek_dwarf_sequence.csv',comment='#'); 
    for c in('Msun','R_Rsun','M_G','Teff'): m[c]=pd.to_numeric(m[c],errors='coerce')
    m=m.dropna(subset=['Msun','R_Rsun','M_G','Teff']); m=m[(m.Msun<1.5)&(m.Msun>.078)].groupby('Msun')[['R_Rsun','M_G','Teff']].mean().reset_index(); m.to_csv(R+'out/seq.txt',sep=' ',header=False,index=False); print(m.iloc[::5].to_string())
