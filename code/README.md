# Code

| File | Use |
|---|---|
| `../reproduce.py` | Main numbers from the small tables: `python3 reproduce.py [DATA_DIR]` |
| `get_lightcurves.py` | Download the K2SFF and EVEREST light curves: `python3 get_lightcurves.py OUT_DIR` |
| `next_transits.py` | Predict transits: `python3 next_transits.py [START END]` |
| `full/` | The original scripts of the analysis |

## The original scripts

They are published as a record of what was done, so that others can check it. They are dense, were written for one machine, and are **not a ready-made pipeline**. We have not run them from start to finish outside that machine. Only folder names were changed. Scripts that only drew figures or built the text are left out.

Set `EPIC_ROOT` to a folder laid out like `full/`. Folders `dl/`, `out/` and `data/` are filled by the scripts or by downloads. `EPIC_TMP` is an optional scratch folder.

| Folder | Content |
|---|---|
| `code` | transit fit, position in the pixels, first runs of `TRICERATOPS` |
| `dr4/code` | Gaia DR4 epoch astrometry, simulated companions, control stars |
| `r2/code` | catalog downloads, luminosity test, search of 28 papers, other stars on the detector |
| `r3/code` | second calculation (`ev.c`, `path2.py`, `surv2.py`), nearby stars, control injections |
| `r4/code` | tracing differences between the two calculations, second transit fit, TESS |
| `r5/code` | matched control sample (`match.py`, `final.py`), uncertainty (`boot.py`), companion population (`cutpop.py`), false-alarm search (`k2fa.py`, `result.py`) |
| `r6/code` | checks after the third report |
| `review/code` | separate reduction from the raw pixels |
| `external` | a few helper functions |

The false-alarm search needs only the network and no other file; the three campaigns took about 8 hours in total on machines with 4 cores: `python3 k2fa.py CAMPAIGN SHARD NSHARDS OUT_DIR`. It downloads from the MAST archive at no more than 4 requests per second.

Files to obtain yourself for the rest: the K2 target pixel file and TESS data (MAST), Gaia DR4 tables and epoch data (ESA archive), GALAH DR4 (Data Central), and the speckle contrast curves (ExoFOP page of the star). They are not copied here.

Versions used: Python 3.13, numpy 2.4.6, scipy 1.18.1, astropy 8.0.3, matplotlib 3.11.2, pandas 2.3.3, TRICERATOPS 1.1.0, batman 2.5.3, emcee 3.1.6, wotan 2.1.2.
