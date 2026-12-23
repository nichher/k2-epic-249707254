"""Cross-check of ev.c: TRICERATOPS' own neighbour scenario for the G=19.94 star with its light forced to be fully in the aperture"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
s=open(ROOT+'/r3/code/imp3.py').read().split("s=s.replace(\"for sd in range(1")[0].replace("cfg,SEED0,NSEED=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])","cfg='adopt'")
import sys,re
s=s.replace("s=open(ROOT+'/r2/code/imp.py').read()","s=open(ROOT+'/r2/code/imp.py').read().split('import inspect')[0]")
exec(compile(s,'a','exec'),globals()); exec(compile(globals()['s'],'b','exec'),globals())
import importlib
for X in(.0038,.0105,.02):
    T.stars.loc[T.stars.index[1],['fluxratio','tdepth']]=[X,depth/X]; T.stars.loc[T.stars.index[2:],'tdepth']=0.
    np.random.seed(4)
    with contextlib.redirect_stdout(io.StringIO()): T.calc_probs(time=bt,flux_0=bf,flux_err_0=err,P_orb=P,N=300000,contrast_curve_file=CC,filt='Vis',verbose=0,exptime=29.4244/1440,dilution_corrected=False)
    print('X',X,'NFPP',T.NFPP,list(zip(T.probs.scenario[15:],np.round(np.array(T.lnZ[15:],float),2))),'TP',T.lnZ[0],flush=True)
