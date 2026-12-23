import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,subprocess,json,warnings; warnings.filterwarnings('ignore')
from triceratops.funcs import stellar_relations,flux_relation
R3=ROOT+'/r3/'; R4=ROOT+'/r4/'
m=np.r_[np.arange(.1,1.2,.01)]; r,t=stellar_relations(m,np.full(len(m),9.),np.full(len(m),9e4)); g=-2.5*np.log10(flux_relation(m)); s=np.loadtxt(R3+'out/seq.txt')
mix={'mamajek':s,'triceratops':np.column_stack([m,r,g,t]),'tri radius only':np.column_stack([m,r,np.interp(m,s[:,0],s[:,2]),t]),'tri flux only':np.column_stack([m,np.interp(m,s[:,0],s[:,1]),g,np.interp(m,s[:,0],s[:,3])])}
for a in(.7,.76,.8,.84,.88,.9): print('M',a,{k:np.round([np.interp(a,v[:,0],v[:,1]),np.interp(a,v[:,0],v[:,2])-np.interp(.9,v[:,0],v[:,2])],3).tolist() for k,v in list(mix.items())[:2]})
dep=open(R3+'out/dep_K2SFF.txt').read(); o={}
for st,M,R,c1 in(('adopt','.84','.76',.0918),('catalog','.90','.730158',.1529)):
    for k,v in mix.items():
        f=R4+'out/seq_tmp.txt'; np.savetxt(f,v,fmt='%.5f'); z=[]
        for sc,N in((0,1500000),(2,3000000)):
            z.append(json.loads(subprocess.run(['nice',R3+'code/ev',R3+'out/lc_K2SFF.txt',f,str(sc),str(N),'1',M,R,'.55','.17',dep,'1'],capture_output=True,text=True).stdout))
        x=np.exp(z[1]['lnZ']-z[0]['lnZ']); o[st+' '+k]=x; print(st,k,'STP/TP %.4f'%x,'ESS',z[1]['ESS'],'| code 1 %.4f'%c1,flush=True)
json.dump(o,open(R4+'out/gap.json','w'),indent=1)
