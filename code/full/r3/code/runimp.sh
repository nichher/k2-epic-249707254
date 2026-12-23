#!/bin/bash
cd $EPIC_ROOT/r3; export NIMP=300000
for c in "adopt 1 5" "ever 1 6" "adopt 6 5" "tic 1 3" "Mlo 1 3" "Mhi 1 3" "Rlo 1 3" "Rhi 1 3" "err15 1 3"; do nice python3 -I code/imp3.py $c >> out/imp3.log 2>&1; done; echo ALLDONE >> out/imp3.log
