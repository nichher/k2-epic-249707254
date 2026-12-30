# EPIC 249707254: a planet candidate, not a confirmed planet

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25771084-blue)](https://doi.org/10.5281/zenodo.25771084)

**Open report, not peer reviewed.** The calculations and text were made with AI (Claude, Anthropic) at the direction of the author; no independent person has checked them. Corrections welcome.

In 2017 the *Kepler* space telescope (K2 mission, Campaign 15) watched a star about 1,200 light-years away. The star dimmed slightly six times, once every 15.5 days. A planet passing in front of it would do that. So would some other things. This report asks how likely the other things are.

**Read the paper:** [paper/EPIC249707254_open_report.pdf](paper/EPIC249707254_open_report.pdf)

## Result

It is a planet *candidate*, not a confirmed planet.

| Question | Answer |
|---|---|
| What was seen? | Six dips of about 0.11%, every 15.502 days |
| If it is a planet, how big is it? | 2.66 ± 0.14 times the radius of Earth |
| Could another star cause the dips? | Unlikely, if the assumptions hold: about 0.02%. The small number of comparison stars alone allows up to 0.06% (adopted sample) or 0.24% (smallest sample). Some joint changes of the assumptions give more than that. One test matters most: without it the value is 0.57%, and above 1% for less favorable populations of stars |
| Could the telescope or the data processing cause them? | Not settled. About 3% if all 22 other surviving signals are a fair comparison, 17% if only the three shallow ones are. If the test that the signal fails is counted too, 13 to 24% and 50 to 67%. The ranges around these values are very wide (0.11 to 85%) |
| Is the signal new? | No. It was listed as a planet candidate in 2019 |

## Why it is only a candidate

- **The dips were seen in one 80-day campaign only.** Nobody has seen them again yet.
- **The signal fails one of ten tests.** A smooth dip fits better than the usual shape of a transit (Δχ² = 8.9). About 5% of simulated planets of similar strength (8 of 156) fail this test too.
- **There are few similar signals to compare with.** Among 23,266 stars, only three other surviving signals were as shallow. With so few, the method could not have shown a chance of a false alarm below 1%. It is also blind to some kinds of fault.
- **The comparison stars are not a perfect match.** The value of 0.02% rests on 283 known double stars. They are wider than the hidden companions in question, and only 78 of the 222 checked pass the same *Gaia* test as this star.
- **The position is slightly off.** The dips seem to come from a point about 2σ from the star. In a test, 7% of artificial signals were as far off.
- **The mass is unknown.**

## How you can help: observe a transit

One clear new transit would settle the main doubt. The star is at RA 15h 34m 56.5s, Dec −19° 08′ 06″ (J2000), G = 13.9.

| Middle of the transit (UT) | Uncertainty (1 sigma) | Dark sites with the star above 30° |
|---|---|---|
| 2027 Mar 17, 23:14 | ± 4.5 h | South Africa |
| 2027 Apr 02, 11:15 | ± 4.6 h | Hawaii |
| 2027 Apr 17, 23:17 | ± 4.6 h | South Africa |
| 2027 May 03, 11:20 | ± 4.6 h | Hawaii, Australia |
| 2027 May 18, 23:23 | ± 4.6 h | South Africa, Canaries |
| 2027 Jun 03, 11:26 | ± 4.7 h | Hawaii, Australia |
| 2027 Jun 18, 23:30 | ± 4.7 h | Chile, South Africa, Canaries |

The dip lasts 3.5 hours and is only 0.11% deep, so it needs a precise instrument. The time is uncertain, so the full search window is about 9 hours on each side, and several sites are needed. **Seeing nothing over the full window is useful too.** `python3 code/next_transits.py` gives later dates.

## Check the numbers yourself

You need Python 3 with numpy and scipy. This takes a few seconds:

```
pip install -r requirements.txt
python3 reproduce.py
```

It recomputes the main numbers from the tables in `data/` and compares each with the paper.

| Folder | What is in it |
|---|---|
| `paper/` | The report (PDF), its LaTeX source and figures |
| `data/` | Small tables behind the main numbers, with a description of every column |
| `code/` | A script to download the light curves, one to predict transits, and the full original code (`code/full/`) |
| `plans/` | Notes written before the calculations, with their hashes |
| `review/` | Critical reports written by a second AI assistant, and our replies |

`reproduce.py` starts from those tables. Repeating everything from the raw data takes much longer and needs further downloads; see [code/README.md](code/README.md).

## Report an error

Please [open an issue](https://github.com/nichher/k2-epic-249707254/issues), or write to nicholascraighernandez@gmail.com. Say which number or sentence is wrong and why. Corrections will be listed here with credit.

## Credit

- The ExoFOP user **damboiu** posted the first public note of a candidate on this star that I found (3 March 2019). That the note means this signal is my inference.
- **Dattilo et al. (2019)** labeled the signal a planet candidate in their training set.
- **M. Everett** posted the sharp (speckle) images on ExoFOP.
- The data come from K2 (NASA), *Gaia* (ESA/DPAC), GALAH, 2MASS and Pan-STARRS. The light curves are K2SFF and EVEREST.

None of these people was contacted, and none of them has seen or endorsed this report.

## Changes

- **1.0.1** (22 December 2026): clearer limits in the abstract, conclusion and this page. No result changed.
- **1.0.0** (22 December 2026): first version.

## License and citation

Code: MIT (`LICENSE`). Text and figures: CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`). The tables contain values from public catalogs; please credit those catalogs too. To cite this report, use `CITATION.cff`.

Nicholas Hernandez, ORCID [0009-0006-0642-0016](https://orcid.org/0009-0006-0642-0016)
