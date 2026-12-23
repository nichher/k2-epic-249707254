import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,io,contextlib,importlib.util; import numpy as np,pandas as pd
sys.dont_write_bytecode=True; _t=pd.DataFrame.to_csv; pd.DataFrame.to_csv=lambda self,p=None,*a,**k:(_t(self,p,*a,**k) if p is None or '/r5/' in str(p) else None)
def modload(n,p):
    m=importlib.util.module_from_spec(s:=importlib.util.spec_from_file_location(n,p)); sys.modules[n]=m; s.loader.exec_module(m); return m
sys.path.append(ROOT+'/r2/code')
with contextlib.redirect_stdout(io.StringIO()): L3=modload('lum3',ROOT+'/r3/code/lum3.py')
