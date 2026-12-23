"""Importance-sampled TP/PTP/STP evidence from unmodified TRICERATOPS likelihoods; companion weight removed (stored: q, limiting separation, lnL).
usage imp3.py CONFIG seed0 nseed ; CONFIG keys below."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,os
CF=dict(adopt={},ever=dict(lc='EVEREST'),tic=dict(M=.90,R=.730158,Te=5262.,plx=2.70718),Mlo=dict(M=.78),Mhi=dict(M=.90),Rlo=dict(R=.73),Rhi=dict(R=.79),err15=dict(ef=1.5))
cfg,SEED0,NSEED=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); c_=dict(lc='K2SFF',M=.84,R=.76,Te=5210.,plx=2.704,ef=1.); c_.update(CF[cfg]); CFG=c_
s=open(ROOT+'/r2/code/imp.py').read()
s=s.replace("exec(compile(s,'cap','exec'))","s=s.replace(\"load(str(epic), 'K2SFF')\",\"load(str(epic), CFG['lc'])\").replace(\"T.calc_depths(\",\"T.stars.loc[T.stars.index[0],['mass','rad','Teff','plx']]=[CFG['M'],CFG['R'],CFG['Te'],CFG['plx']]; T.calc_depths(\",1).replace('/r2/out/imp.json','/r3/out/imp3.json')\nassert \"CFG['M']\" in s and \"CFG['lc']\" in s\nexec(compile(s,'cap','exec')); err=err*CFG['ef']; print(cfg,CFG,'depth',depth*1e6,'err',err*1e6,T.stars.iloc[0].to_dict(),flush=True)")
s=s.replace("for sd in range(1,int(os.environ.get('NSI','24'))+1):","for sd in range(SEED0,SEED0+NSEED):").replace("/r2/out/imp_{sd}.npz","/r3/out/imp_{cfg}_{sd}.npz")
exec(compile(s,'imp','exec'))
