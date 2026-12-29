# Hourly power in all 0.5 mHz bins, three stations

Part of this repository (tidal modulation of the 26 s microseism of the Gulf of Guinea), needed only to recompute figure 2 with `code/profile.py`. 

`STATION.npz` (numpy): `time_unix`; `ln_power_q` (hours x 52 bins, integer), multiply by `scale` to get ln(power); `bin_low_mHz`, `bin_width_mHz`. Stations: EDA (Cameroon) and TAM (Algeria), network G; DBIC (Cote d'Ivoire), network GT.

Check the files with `sha256sum -c SHA256SUMS` in this folder. Licences: `LICENSE.md`.
