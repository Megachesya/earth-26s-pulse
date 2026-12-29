"""Amplitude of the 12.42 h variation in 0.5 mHz bins (figure 2). Needs the optional archive with all bins:
unpack 14-earth-26s-pulse-data.zip so that ../data/bins/G.TAM.npz etc. exist. Writes ../data/results_profile.csv."""
import csv

import numpy as np

from common import M2, clean, fit

rng = np.random.default_rng(1)
with open("../data/results_profile.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow("station frequency_mHz m2_amplitude m2_se".split())
    for s in ("G.TAM", "G.EDA", "GT.DBIC"):
        z = np.load(f"../data/bins/{s}.npz")
        T, low = z["time_unix"].astype(float), z["bin_low_mHz"]
        lnp = z["ln_power_q"].astype(float) * float(z["scale"])
        quake = np.log(np.exp(lnp[:, (low > 45.9) & (low < 55.9)]).mean(1))
        best = (0, 0)
        for k in np.flatnonzero(low < 51.9):
            z0, zb = fit(*clean(T, lnp[:, k], quake), rng, 60)
            a, e = abs(z0[M2]), np.sqrt(np.mean(np.abs(zb[:, M2] - z0[M2]) ** 2) / 2)
            w.writerow([s, f"{low[k] + 0.25:.2f}", f"{a:.4f}", f"{e:.4f}"])
            best = max(best, (a, low[k] + 0.25))
        print(f"{s}: largest amplitude {best[0]:.3f} at {best[1]:.2f} mHz", flush=True)
