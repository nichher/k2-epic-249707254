"""feed code 2 the exact binned light curve of code 1"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,json,subprocess,numpy as np; sys.path.insert(0,ROOT+'/external/k2final_code')
R3=ROOT+'/r3/'; R4=ROOT+'/r4/'
src=open(ROOT+'/dr4/code/capture.py').read(); a=src.index("E2 = json.load"); b=src.index("print('fold'"); from ephem import load,prep; epic=249707254; exec(src[a:b])
np.savetxt(R4+'out/lc_code1.txt',np.column_stack([abs(bt),bf,np.full(len(bt),err)])); print(len(bt),depth,err,'code2 err',np.loadtxt(R3+'out/lc_K2SFF.txt')[0,2],len(np.loadtxt(R3+'out/lc_K2SFF.txt')))
g=open(R4+'code/gap.py').read(); exec(g[:g.index("for a in(.7")])
o={}
for st,M,R,c1 in(('adopt','.84','.76',.0918),('catalog','.90','.730158',.1529)):
    for k in('mamajek','triceratops'):
        f=R4+'out/seq_tmp.txt'; np.savetxt(f,mix[k],fmt='%.5f'); z=[json.loads(subprocess.run(['nice',R3+'code/ev',R4+'out/lc_code1.txt',f,str(sc),str(N),'1',M,R,'.55','.17',str(depth),'1'],capture_output=True,text=True).stdout) for sc,N in((0,1500000),(1,1500000),(2,3000000))]
        x=np.exp(z[2]['lnZ']-z[0]['lnZ']); o[st+' '+k]=x; print(st,k,'code-1 light curve: STP/TP %.4f PTP/TP %.3f'%(x,np.exp(z[1]['lnZ']-z[0]['lnZ'])),'ESS',z[2]['ESS'],'| code 1 %.4f'%c1,flush=True)
json.dump(o,open(R4+'out/gap2.json','w'))
