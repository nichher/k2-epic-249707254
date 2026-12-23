#!/bin/bash
cd $EPIC_ROOT/r3
r(){ [ -f out/surv_$1.npz ] || nice python3 -I code/sim.py "$@" > out/sim_$1.log 2>&1; }
r main; r seed2 seed=2; r x2 scale=2; r lo2 lo=2.0; r circ ecc=circ; r thermal ecc=thermal; r tri phot=tri; r M078 M=0.78 Mtri=0.78; r M090 M=0.90 Mtri=0.90; r tic M=0.84 Mtri=0.90 plx=2.70718; echo SIMDONE >> out/sim.done
