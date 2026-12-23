# Analysis plans

These notes were written before the calculations they describe. Each says what was already known at that time. They are working notes, so they are terse, and some conclusions in them were changed later. "PRIVATE" in a title is a leftover from the working phase.

| File | About | Hash recorded before the calculation |
|---|---|---|
| `plan_gaia_dr4_v1.md` | First companion test with Gaia DR4 | no |
| `plan_luminosity_v2.md` | Luminosity test with real binaries | no |
| `plan_fpp_v3.md` | Weighting, nearby stars, decision rule | yes |
| `plan_fpp_v4.md` | Follow-up of the second report | yes |
| `plan_review_v4.md` | Matched control sample | yes, with one dated amendment |
| `plan_instrumental.md` | Search for instrumental false alarms | yes, with two dated amendments |

Check the files with `sha256sum -c SHA256SUMS` in this folder. The hashes of the first, unamended texts were 813eb0e09204cb5d05a4e3b7fc17d4cbef400e3b93afd567425a0f36c479bd70 (`plan_review_v4.md`) and 7d94d108d1a53aa5fd1da85b64ea82bdd3d3a75c26453c8b63a1dec3c58adce3, then 36d131ebc733c3b4a3ef92b0b7b903c5184eda2efdbe7b69db44910515e039a8 (`plan_instrumental.md`).

**What the hashes show, and what they do not.** They were kept on the author's side and never lodged with a third party. They show that these files match our own records. They do not prove when the files were written.

The script `result.py` had the hash e0081910d292390d813efc051a396f76930ce2a4df9778d3be520199e4eb70c4. The copy in `code/full` differs only in its folder names. It uses a numerical grid that cuts off very small rates, which made one range too narrow (80% instead of 85%). `reproduce.py` uses the exact formula.
