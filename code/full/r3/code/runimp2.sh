#!/bin/bash
cd $EPIC_ROOT/r3; export NIMP=300000 NSEED=4
for c in Mhi Rlo Rhi err15; do nice python3 -I code/imp3.py $c 1 4 >> out/imp3.log 2>&1; done; echo ALLDONE >> out/imp3.log
