# The 26-second pulse of the Gulf of Guinea varies with the tide

> **Read this first.** This work was done by an AI system (Claude, Anthropic) under the direction of the owner of this repository (Megachesya, independent researcher). No specialist has checked it. Corrections and pointers to earlier work are welcome: please open an [issue](https://github.com/Megachesya/earth-26s-pulse/issues).

**Claim.** A seismic hum with a period of 26 s comes from the Gulf of Guinea and is recorded worldwide. In open records its power varies with the lunar tide (12.42 h): about 95 minutes after high water on the coast of Cameroon it is on average a quarter stronger than 95 minutes after low water, by a factor of 1.28 (1.22–1.33) at Edéa, Cameroon, and 1.26 (1.24–1.29) at Tamanrasset in the Sahara, 2,100 km away. In a neighbouring frequency band the factor is 1.02.

**What was known before.** Tidal modulation of ordinary microseism energy is established ([Beucler et al. 2015](https://doi.org/10.1002/2014GL062347); [Becker et al. 2020](https://doi.org/10.1029/2020JB019770); we know both from their abstracts only), and a partial lunar modulation of the 26 s signal was listed as an untested prediction (Sepehri, Zenodo, 2026). Neither the technique nor the idea is new. What is offered here is a measurement for this particular pulse. We found no earlier published measurement of it (searched 24 December 2026; two relevant works not read in full, see below).

**Others have the same result.** After this repository was published we learned, on 29 December 2026, that at least three other people had recently reached the same result, also working with AI systems: Claude and, in at least one case, Grok. We have not seen their work and do not know who was first. They probably used the same open data, so this agreement is not a fully independent confirmation. We make no claim of priority.

Status on 29 December 2026: released here; not checked by a seismologist. It is a correlation at a known period, not a mechanism.

## Check it in five minutes

Look at `figures/fig1_high_water.png`, then run `bash code/run_all.sh`. Section 5 of the output gives the two factors.

## Folders

| Folder | Content |
|---|---|
| `article/` | note in English (.docx, .pdf), Russian translation |
| `data/` | hourly strength of the pulse at nine stations, records between 1990 and 2026 with gaps; sea level; stations; coverage; all result tables; see `data/README.md` |
| `code/` | programs, from raw seismograms to figures, and the expected output |
| `figures/` | two figures (.png, .pdf), `CREDITS.csv` |
| `documents/` | `sources.csv` |
| `verification/` | report of independent checks |

`data/bins/` holds hourly power in all 0.5 mHz bins for three stations; it is used only to recompute figure 2 (`code/profile.py`).

## Repeat it

Python 3.12 or later, about five minutes. `run_all.sh` recomputes every number of the article from the hourly data and then downloads two station-months of raw seismograms from EarthScope and shows that they give the stored values. All raw data (about 1,400 station-months, 6 GB) can be downloaded with `raw_to_hourly.py`.

## How sure are we?

- *The strength of the pulse varies in time with the lunar tide at Edéa and Tamanrasset*: very sure; 16 and 32 standard errors, in every decade and season.
- *Also at other stations*: sure for M'Bour, St Helena and, for the related 28 s pulse, Dimbokro and Bogoin; weak at Tsumeb and Ascension.
- *Why*: unknown. Water level, tidal currents and changes in the arriving swell cannot be told apart.
- *That nobody has measured it before*: no such claim. At least three other people reached the same result with AI systems at about the same time (see above), and two relevant works could not be read in full.

## Against it, and not checked

At 30–33 mHz there is a weaker variation too, so part of the effect is not specific to the pulse. The control band at Tamanrasset, 1.02 (1.00–1.05), is at the edge of significance. The effect is an average: after a given high water the pulse is stronger than after the next low water in about 60% of cases. One tide gauge with three years of data stands for the whole coast. Bands and thresholds were not varied systematically. Not read in full: N. Padovani's thesis (Padova, 2024/25); Chen, Xie and Ni (EPSL 2022).

## Citation and licence

See `CITATION.cff` and `LICENSE.md`; please also cite the seismic networks. Text, programs and analysis were made by Claude (Anthropic); Megachesya set the task and is responsible for publication. Questions and corrections: issues of this repository.
