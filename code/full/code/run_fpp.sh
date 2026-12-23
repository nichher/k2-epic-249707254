#!/bin/bash
# resume: bash $EPIC_ROOT/code/run_fpp.sh
pgrep -f "python3 -I code/fpp_ms.py" >/dev/null && { echo running; exit; }
cd $EPIC_ROOT
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 setsid nohup nice -n 10 python3 -I code/fpp_ms.py >> fpp/fpp_ms.log 2>&1 &
echo launched
