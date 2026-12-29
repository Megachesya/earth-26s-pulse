# Tidal modulation of the 26 s microseism from the Gulf of Guinea

**Megachesya**, Independent researcher

Version of 29 December 2026 (first draft 24 December). Not peer-reviewed.

*This work was done by an AI system (Claude, Anthropic) under the author's direction. No specialist has checked it. Corrections are welcome through the issues of https://github.com/Megachesya/earth-26s-pulse*

## Abstract

A narrow seismic peak near 26 s, radiated from the Gulf of Guinea, has been observed worldwide for more than sixty years, and its mechanism is still debated. I test whether its strength follows the ocean tide. Hourly power of the 26 s peak at Tamanrasset, Algeria (1990–2026) and Edéa, Cameroon (2019–2026) varies at the lunar semidiurnal period of 12.42 h. The variation lags high water at Port Sonara, Cameroon, by 95–103 min. Mean band power 95 min after high water exceeds that 95 min after low water by a factor of 1.26 (95% interval 1.24–1.29) at Tamanrasset and 1.28 (1.22–1.33) at Edéa. In a neighbouring band the corresponding factor is 1.02 at both stations. Weaker variations with broadly similar lags appear at M’Bour, St Helena and Ascension. The 28 s peak at two further stations also varies with the tide. The data do not separate water level from tidal currents or from tidal changes in the incoming swell. I found no earlier published measurement for this peak (searched 24 December 2026), but two relevant works could not be read in full.

## 1. Introduction

Oliver (1962) described a worldwide storm of microseisms with periods of about 27 s on 6 June 1961 and favoured ocean waves striking the coast of the Gulf of Guinea as the cause. Holcomb (1998) showed that the peak is persistent, that it is stronger in the southern winter, and that its period is constant within the resolution of the analysis. Shapiro et al. (2006) located the source in the Gulf of Guinea from noise correlations. Bruland and Hadziioannou (2023) described gliding tremors that start at the same frequency and come from the same place. Poli et al. (2026) showed that bursts at 26 s and 16 s are enhanced by swell of matching period from Southern Ocean storms.

That the ocean tide modulates seismic noise is established: Beucler et al. (2015) used tide modulations to study microseisms in the North Atlantic, and Becker et al. (2020) described the temporal modulation of the local microseism in the North Sea (I rely on the abstracts of both). The technique is therefore not new.

If the ocean drives the source, the tide may matter too. Sepehri (2026) listed lunar modulation of the amplitude among untested predictions. In the published reply to a reviewer, Poli et al. (2026, Peer Review File) discussed coastal trapped waves, compared their possible effect on the surf zone with that of the tide, and expected such effects to be a small correction. I found no published measurement for the 26 s peak (searched 24 December 2026). This note supplies one.

## 2. Data

I used vertical long-period records (LHZ, 1 sample per second) from nine stations of the networks G, GT, II and IU (Table 1; the ninth, MSKU, is used in Section 5). Sea level comes from the Port Sonara gauge, Cameroon (4.007°N, 9.127°E; station 816 of the University of Hawaii Sea Level Center): 21,836 hourly values from 23 June 2008 to 25 June 2011. For other years the tide is predicted from these three years, not observed.

## 3. Method

**Band power.** Each hour I took a 2 h window, removed a linear trend, applied a Hann taper and computed the power spectrum. Windows with more than 2% missing samples were dropped. The 26 s peak is represented by mean power at 37–39 mHz, the 28 s peak by 35–36.5 mHz, and the control band by 41–44 mHz. Instrument response was not removed: I use the natural logarithm of power after subtracting a 49 h running median, which cancels constant gains.

**Cleaning.** To reduce the influence of earthquakes, hours with anomalous power at 46–56 mHz were excluded. The threshold was four times the median absolute residual. The lowest and highest 0.3% of values were clipped.

**Tidal fit.** I fitted nine constituents (M2, S2, N2, K2, O1, K1, P1, Q1, S1) by least squares, both to log power and to sea level. The lag is the M2 phase difference between the two. Nodal corrections were not applied. Standard errors come from 300 bootstrap resamples of whole 29.53-day blocks.

**Direct comparison.** For every predicted high water and low water I took the hour closest to 95 min later and compared mean log power. The 95 min delay was chosen from the Tamanrasset and Edéa data, so it is not independent for these two stations. Intervals are 95%, from 1,000 block resamples.

**Empty periods.** I computed the amplitude at 237 neighbouring periods that carry no major tidal constituent.

## 4. Results

**Table 1.** M2 variation of log band power. Distance is measured from the Port Sonara gauge, not from the seismic source.

| Station | Distance, km | Record | Hours used | M2 amplitude, peak band | Lag, min | High/low water power ratio | M2 amplitude, 41–44 mHz |
|---|---|---|---|---|---|---|---|
| EDA, Cameroon | 117 | 2019–2026 | 45,966 | 0.126 ± 0.008 | 95 ± 7 | 1.28 (1.22–1.33) | 0.015 ± 0.009 |
| TAM, Algeria | 2,124 | 1990–2026 | 244,227 | 0.116 ± 0.004 | 103 ± 4 | 1.26 (1.24–1.29) | 0.008 ± 0.004 |
| MBO, Senegal | 3,082 | 2004–2014 | 35,913 | 0.072 ± 0.010 | 128 ± 15 | 1.09 (1.03–1.15) | 0.003 ± 0.011 |
| SHEL, St Helena | 2,758 | 1995–2022 | 168,033 | 0.046 ± 0.004 | 85 ± 11 | 1.10 (1.07–1.13) | 0.008 ± 0.005 |
| ASCN, Ascension | 2,924 | 1994–1996 | 10,604 | 0.052 ± 0.015 | 29 ± 39 | 1.13 (1.04–1.25) | 0.024 ± 0.016 |
| TSUM, Namibia | 2,742 | 1994–2022 | 183,557 | 0.016 ± 0.006 | 4 ± 46 | 1.04 (1.01–1.08) | 0.011 ± 0.005 |
| DBIC, Côte d’Ivoire (28 s) | 1,576 | 1994–2002 | 29,780 | 0.097 ± 0.009 | 98 ± 11 | 1.28 (1.21–1.35) | 0.034 ± 0.012 |
| BGCA, Central African Republic (28 s) | 1,039 | 1994–2002 | 42,252 | 0.052 ± 0.010 | 97 ± 24 | 1.15 (1.09–1.21) | 0.011 ± 0.010 |

At TAM the M2 amplitude is 0.116, while the largest value at the 237 empty periods is 0.011. At EDA the values are 0.126 and 0.027. The response follows water height: 0.20 ± 0.01 in log power per metre of M2 at TAM and 0.22 ± 0.01 at EDA. Power is highest one to two hours after high water (Figure 1).

The effect is concentrated in frequency. It peaks at 37.5–38.5 mHz at EDA and TAM, and near 35.8 mHz at DBIC (Figure 2).

![**Figure 1.** Band power against time from M2 high water at Port Sonara. Shading: 95% bootstrap intervals. (a, b, d) 26 s peak at EDA, TAM and MBO; (c) 28 s peak at DBIC; (e) control band at TAM; (f) M2 tide at the gauge.](../../figures/fig1_high_water.png 16cm)

![**Figure 2.** Amplitude of the 12.42 h variation in 0.5 mHz bins. Shading: one standard error. Dashed lines mark 28 s and 26 s.](../../figures/fig2_frequency.png 15cm)

## 5. Robustness

- **Instrument.** A sensor or gain effect should appear in all bands. At TAM and EDA the 41–44 mHz amplitude is within about two standard errors of zero, and the high/low water ratio is 1.02 (1.00–1.05) and 1.02 (0.97–1.09). DBIC is less clean: 0.034 ± 0.012.
- **Decades.** At TAM the amplitude is 0.134, 0.100, 0.131 and 0.100 (each ± 0.006–0.008) in the 1990s, 2000s, 2010s and 2020s, with lags of 97–109 min. The lag is steady. The amplitude is not constant, and I have no explanation for that.
- **Seasons.** The high/low ratio is above 1 in all four seasons: 1.19–1.32 at TAM and 1.20–1.37 at EDA.
- **Other constituents.** At EDA and DBIC the responses to S2 and N2 per metre agree with M2 within the errors. At TAM the S2 response is lower (0.12 ± 0.02 per metre, against 0.20 ± 0.01 for M2).
- **Power relative to neighbouring bands.** Dividing by mean power at 33–34.5 and 40.5–43 mHz leaves clear modulation at MBO (0.068 ± 0.005, lag 109 ± 8 min), SHEL (0.040 ± 0.002, 109 ± 6 min) and ASCN (0.034 ± 0.007, 72 ± 19 min). At TSUM it is weak (0.007 ± 0.002, 111 ± 34 min).
- **A station that lost the peak.** At MSKU, Gabon (IU), which is not in Table 1, the 26 s peak stands out in the spectra of 1999–2000 but not after 2002. The M2 amplitude is 0.100 ± 0.015 before 2003 (lag 82 ± 18 min) and 0.013 ± 0.005 afterwards. This station was examined last, as a check.

## 6. Limitations

The result is a correlation at a known period, not a mechanism. A lag of about 95 min lies between high water and the following mid-tide, so water level and tidal currents cannot be told apart. The tide may also change the swell near the coast rather than the source.

Part of the modulation is not specific to the peak: at 30–33 mHz the amplitude is 0.043 ± 0.005 at TAM and 0.052 ± 0.010 at EDA. In the control band at TAM the high/low water ratio, 1.02 (1.00–1.05), is at the edge of significance.

The effect is an average. Power after a high water exceeds that after the following low water in 60% of tides at TAM and 62% at EDA.

One gauge with a three-year record represents the whole coast. The threshold values and bands were not varied systematically. The records have gaps: 1990–2026 at TAM amounts to about 28 years of usable hours.

I could not read two relevant works in full: the thesis by N. Padovani (University of Padova, 2024/25) and Chen, Xie and Ni (2022, *Earth and Planetary Science Letters*). An earlier tidal result there cannot be excluded, and I make no claim of priority.

## 7. Conclusions

The 26 s peak of the Gulf of Guinea is stronger after high water than after low water, by about a quarter in power on average, both near the coast and 2,100 km inland. Models of the source should account for a response of this size and for the lag of about an hour and a half.

## Data and code availability

Seismic data are open through FDSN web services (EarthScope): networks G (https://doi.org/10.18715/GEOSCOPE.G), GT (https://doi.org/10.7914/SN/GT), II (https://doi.org/10.7914/SN/II) and IU (https://doi.org/10.7914/SN/IU). Sea level data: University of Hawaii Sea Level Center, station 816. Code, hourly band powers and figure data: accompanying package, https://github.com/Megachesya/earth-26s-pulse.

## Use of AI tools

The literature search, the download and analysis of the data, the programs, the figures and the draft of this text were made by Claude (Anthropic). Megachesya set the task and is responsible for publication. No separate check of the results by the author or by a specialist is claimed.

## References

Becker, D., Cristiano, L., Peikert, J., Kruse, T., Dethof, F., Hadziioannou, C., & Meier, T. (2020). Temporal modulation of the local microseism in the North Sea. *Journal of Geophysical Research: Solid Earth, 125*(10), e2020JB019770. https://doi.org/10.1029/2020JB019770 (abstract only)

Beucler, É., Mocquet, A., Schimmel, M., Chevrot, S., Quillard, O., Vergne, J., & Sylvander, M. (2015). Observation of deep water microseisms in the North Atlantic Ocean using tide modulations. *Geophysical Research Letters, 42*(2), 316–322. https://doi.org/10.1002/2014GL062347 (abstract only)

Bruland, C., & Hadziioannou, C. (2023). Gliding tremors associated with the 26 second microseism in the Gulf of Guinea. *Communications Earth & Environment, 4*, 176. https://doi.org/10.1038/s43247-023-00837-y

Chen, Y., Xie, J., & Ni, S. (2022). Generation mechanism of the 26 s and 28 s tremors in the Gulf of Guinea from statistical analysis of magnitudes and event intervals. *Earth and Planetary Science Letters*, 578, 117334. https://doi.org/10.1016/j.epsl.2021.117334 (full text not accessible)

Holcomb, L. G. (1998). Spectral structure in the Earth’s microseismic background between 20 and 40 seconds. *Bulletin of the Seismological Society of America, 88*(3), 744–757.

Oliver, J. (1962). A worldwide storm of microseisms with periods of about 27 seconds. *Bulletin of the Seismological Society of America, 52*(3), 507–517.

Poli, P., Ardhuin, F., Takano, T., & Tarantino, S. (2026). Swell-driven bursts of 26 s and 16 s seismic spectral peaks in the Gulf of Guinea. *Nature Communications, 17*, 4234. https://doi.org/10.1038/s41467-026-71541-6 (with Peer Review File)

Sepehri, S. (2026). USP Field Theory: A structure-selected interpretation of the ~26-second Earth microseism. Zenodo. https://doi.org/10.5281/zenodo.19542082

Shapiro, N. M., Ritzwoller, M. H., & Bensen, G. D. (2006). Source location of the 26 sec microseism from cross-correlations of ambient seismic noise. *Geophysical Research Letters, 33*, L18310. https://doi.org/10.1029/2006GL027010
