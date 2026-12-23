"""Anchor: UNMODIFIED TRICERATOPS 1.1.0 calc_probs, both speckle curves, adopted star, new seeds"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import json,os
src=open(ROOT+'/dr4/code/capture.py').read(); a,b=src.split("ST = {}; REC = []"); b=b[b.index("tpf = lk."):]; src=(a+b).replace('/dr4/out/cap.json','/r3/out/stock.json').split('for sd, c in todo:')[0].replace("T.calc_depths(","T.stars.loc[T.stars.index[0],['mass','rad','Teff','plx']]=[.84,.76,5210.,2.704]; T.calc_depths(",1).replace("if not todo:\n    print('all done'); sys.exit()","")
assert 'ml.sample_q' not in src; exec(compile(src,'s','exec'))
O=W+'/r3/out/stock.json'; r=json.load(open(O)) if os.path.exists(O) else {}
for sd in range(21,25):
    if str(sd) in r: continue
    np.random.seed(sd)
    with contextlib.redirect_stdout(io.StringIO()): T.calc_probs(time=bt,flux_0=bf,flux_err_0=err,P_orb=P,N=1000000,contrast_curve_file=CC,filt='Vis',verbose=0,exptime=29.4244/1440,dilution_corrected=False)
    r[str(sd)]=dict(FPP=float(T.FPP),NFPP=float(T.NFPP),lnZ=[float(x) if np.isfinite(x) else None for x in T.lnZ],scen=list(T.probs.scenario)); json.dump(r,open(O,'w')); print(sd,T.FPP,T.NFPP,flush=True)
