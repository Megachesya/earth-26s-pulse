# Data dictionary

All tables: CSV, UTF-8, comma-separated, one header row; `.gz` files are gzip-compressed CSV. Times are UTC.

## hourly/STATION.csv.gz (nine stations)
One row per hour. `time_utc`: centre of the 2 h window. The other columns are natural logarithms of the mean spectral power of the raw LHZ record (counts squared; instrument response not removed, so levels change with the instrument) in these bands:

| Column | Band, mHz | Use |
|---|---|---|
| `ln_peak26` | 37–39 | 26 s pulse |
| `ln_peak28` | 35–36.5 | 28 s pulse |
| `ln_control` | 41–44 | control |
| `ln_quake` | 46–56 | finding hours with earthquakes |
| `ln_low` | 30–33 | is all ocean noise tidal? |
| `ln_side_lo`, `ln_side_hi` | 33–34.5, 40.5–43 | side bands for relative power |

Window 7,200 samples, linear trend removed, Hann taper, zero-padded to 14,400; windows with more than 2% missing samples dropped.

## sea_level_port_sonara.csv
`time_utc`, `sea_level_mm`: hourly values of the tide gauge Port Sonara, Cameroon (UHSLC station 816).

## stations.csv
Name, place, coordinates, elevation, distance from the gauge, location code, first and last hour, band used, DOI of the network.

## coverage_by_month.csv
`station`, `month`, `hours`: number of hourly values.

## results_*.csv (made by `../code/analyse.py`)
- `results_m2.csv`, `results_robustness.csv`: `m2_amplitude`, `m2_se` in ln(power); `lag_min`, `lag_se_min` behind the tide; `hours_used` after cleaning; `relative_to_sidebands` 1 if divided by the side bands.
- `results_high_low.csv`: `ratio` of power 95 min after high water to that 95 min after low water with its 95% interval; numbers of tides; `share_of_tides_stronger_after_high`; ratio by season (DJF, MAM, JJA, SON).
- `results_empty_periods.csv`: amplitude at 237 periods (`period_h`) without a major constituent.
- `results_per_metre.csv`: response per metre of each constituent.
- `results_fold.csv`: figure 1, ln(power) minus its mean by hours from M2 high water, with 95% intervals.
- `results_profile.csv` (made by `../code/profile.py`): figure 2, amplitude in 0.5 mHz bins (`frequency_mHz` is the centre).
- `results_peak_height.csv`: yearly median ratio of the pulse band to the side bands.

## bins/STATION.npz
numpy files: `time_unix`; `ln_power_q` (hours × 52 bins, integer), multiply by `scale` to get ln(power); `bin_low_mHz`, `bin_width_mHz`.
