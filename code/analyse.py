"""Reproduces every number of the paper from the hourly band powers in ../data. Writes ../data/results_*.csv."""
import csv

import numpy as np
import pandas as pd
from scipy.signal import argrelextrema

from common import BANDS, LUNAR_MONTH, M2, NAMES, PERIOD, amplitude_lag, fit, load_station, load_tide

rng = np.random.default_rng(1)
tide, level, (n, share) = load_tide()
print(f"Port Sonara: {n} hourly values, tide explains {share:.3f} of the variance; amplitudes, m:",
      {k: round(float(abs(tide[i])), 3) for i, k in enumerate(NAMES)})


def write(name, head, rows):
    with open(f"../data/{name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)


def m2_row(label, station, band, relative=False, years=None):
    T, y = load_station(station, band, relative, years)
    a, e, lag, le = amplitude_lag(*fit(T, y, rng), tide)
    print(f"  {label:34s} {BANDS[band]:8s} hours {len(T):6d}  M2 {a:.4f} +/- {e:.4f} ({a / e:4.1f} sigma)  "
          f"lag {lag:4.0f} +/- {le:.0f} min")
    return [label, station, BANDS[band], int(relative), len(T), f"{a:.4f}", f"{e:.4f}", f"{lag:.0f}", f"{le:.0f}"]


HEAD = "label station band_mHz relative_to_sidebands hours_used m2_amplitude m2_se lag_min lag_se_min".split()
MAIN = [("G.EDA", "peak26"), ("G.TAM", "peak26"), ("G.MBO", "peak26"), ("II.SHEL", "peak26"), ("II.ASCN", "peak26"),
        ("IU.TSUM", "peak26"), ("GT.DBIC", "peak28"), ("GT.BGCA", "peak28")]

print("\n1. M2 variation of ln(band power), peak band and control band")
rows = []
for s, b in MAIN:
    rows.append(m2_row(s, s, b))
    rows.append(m2_row(s + " control", s, "control"))
write("results_m2", HEAD, rows)

print("\n2. Robustness: 30-33 mHz, decades, relative power, MSKU before and after the peak faded")
rows = [m2_row(s + " 30-33 mHz", s, "low") for s in ("G.TAM", "G.EDA")]
rows += [m2_row(f"G.TAM {a}-{b - 1}", "G.TAM", "peak26", years=(a, b))
         for a, b in ((1990, 2000), (2000, 2010), (2010, 2020), (2020, 2027))]
rows += [m2_row(s + " relative", s, "peak26", relative=True) for s in ("G.MBO", "II.SHEL", "II.ASCN", "IU.TSUM")]
rows += [m2_row(f"IU.MSKU {a}-{b - 1}", "IU.MSKU", "peak26", years=(a, b)) for a, b in ((1999, 2003), (2003, 2011))]
write("results_robustness", HEAD, rows)

print("\n3. 'Empty' periods near 12.42 h that carry no major constituent")
f0 = 1 / PERIOD["M2"]
near = (12.0, 12.65834751, 11.96723606, 12.19162, 12.87175, 12.62600)
off = [v for v in np.r_[np.arange(-4e-3, -3e-4, 2.5e-5), np.arange(3e-4, 4e-3, 2.5e-5)]
       if min(abs(f0 + v - 1 / x) for x in near) > 1.3e-4]
rows = []
for s in ("G.TAM", "G.EDA"):
    T, y = load_station(s, "peak26")
    amp = [abs(2 * np.mean(y * np.exp(-2j * np.pi * T / 3600 * (f0 + v)))) for v in off]
    rows += [[s, f"{1 / (f0 + v):.4f}", f"{a:.4f}"] for v, a in zip(off, amp)]
    print(f"  {s}: {len(off)} periods, mean {np.mean(amp):.4f}, largest {max(amp):.4f}")
write("results_empty_periods", ["station", "period_h", "amplitude"], rows)

print("\n4. Response per metre of tide")
rows = []
for s, b in (("G.TAM", "peak26"), ("G.EDA", "peak26"), ("GT.DBIC", "peak28")):
    z0, zb = fit(*load_station(s, b), rng)
    for k in ("M2", "S2", "N2", "K2"):
        i = NAMES.index(k)
        a, e, lag, le = amplitude_lag(z0, zb, tide, i)
        rows.append([s, k, f"{a / abs(tide[i]):.3f}", f"{e / abs(tide[i]):.3f}", f"{lag:.0f}", f"{le:.0f}"])
    print(" ", s, "; ".join(f"{r[1]} {r[2]} +/- {r[3]} per m, lag {r[4]} +/- {r[5]} min" for r in rows[-4:]))
write("results_per_metre", "station constituent ln_power_per_m se lag_min lag_se_min".split(), rows)

print("\n5. Power 95 min after every high water against 95 min after every low water")
rows = []
for s, b in MAIN + [("G.TAM", "control"), ("G.EDA", "control")]:
    T, y = load_station(s, b)
    tt = np.arange(T.min() - 86400, T.max() + 86400, 600.0)
    H = level(tt)
    high, low = (argrelextrema(H, f, order=18)[0] for f in (np.greater, np.less))

    def nearest(x):
        j = np.clip(np.searchsorted(T, x), 1, len(T) - 1)
        j = np.where(np.abs(T[j] - x) < np.abs(T[j - 1] - x), j, j - 1)
        return j, np.abs(T[j] - x) <= 1800

    ja, oka = nearest(tt[high] + 95 * 60)
    jb, okb = nearest(tt[low] + 95 * 60)
    ya, yb = y[ja[oka]], y[jb[okb]]
    ba, bb = ((T[j] // LUNAR_MONTH).astype(int) for j in (ja[oka], jb[okb]))
    u = np.unique(np.r_[ba, bb])
    sums = np.array([[ya[ba == k].sum(), (ba == k).sum(), yb[bb == k].sum(), (bb == k).sum()] for k in u])
    boot = []
    for _ in range(1000):
        q = sums[rng.integers(0, len(u), len(u))].sum(0)
        boot.append(q[0] / q[1] - q[2] / q[3])
    ratio, lo, hi = np.exp(ya.mean() - yb.mean()), *np.exp(np.quantile(boot, [0.025, 0.975]))
    # single tides: is power after a high water larger than after the next low water?
    after_high, after_low = np.where(oka, y[ja], np.nan), np.where(okb, y[jb], np.nan)
    nx = np.searchsorted(low, high)
    k = nx < len(low)
    diff = after_high[k] - after_low[nx[k]]
    diff = diff[np.isfinite(diff)]
    ma, mb = (pd.to_datetime(T[j], unit="s").month.values for j in (ja[oka], jb[okb]))
    seasons = [np.exp(ya[np.isin(ma, m)].mean() - yb[np.isin(mb, m)].mean())
               for m in ((12, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11))]
    rows.append([s, BANDS[b], len(ya), len(yb), f"{ratio:.3f}", f"{lo:.3f}", f"{hi:.3f}", f"{np.mean(diff > 0):.3f}",
                 *(f"{x:.2f}" for x in seasons)])
    print(f"  {s:8s} {BANDS[b]:8s} x{ratio:.3f} [{lo:.3f}; {hi:.3f}]  n={len(ya)}/{len(yb)}  "
          f"stronger after high water in {np.mean(diff > 0):.1%} of tides; DJF MAM JJA SON "
          + " ".join(f"{x:.2f}" for x in seasons))
write("results_high_low", "station band_mHz n_high n_low ratio ci95_low ci95_high share_of_tides_stronger_after_high "
      "DJF MAM JJA SON".split(), rows)

print("\n6. Folding on hours from M2 high water (figure 1)")
rows = []
edge = np.linspace(-6.21, 6.21, 13)
for s, b in (("G.EDA", "peak26"), ("G.TAM", "peak26"), ("GT.DBIC", "peak28"), ("G.MBO", "peak26"), ("G.TAM", "control")):
    T, y = load_station(s, b)
    phase = (T * 2 * np.pi / (PERIOD["M2"] * 3600) + np.angle(tide[M2]) + np.pi) % (2 * np.pi) - np.pi
    k = np.clip(np.digitize(phase / 2 / np.pi * 12.42, edge) - 1, 0, 11)
    u, ib = np.unique((T // LUNAR_MONTH).astype(int), return_inverse=True)
    S, N = np.zeros((len(u), 12)), np.zeros((len(u), 12))
    np.add.at(S, (ib, k), y)
    np.add.at(N, (ib, k), 1)
    m = S.sum(0) / N.sum(0)
    m -= m.mean()
    boot = []
    for _ in range(500):
        w = rng.integers(0, len(u), len(u))
        q = S[w].sum(0) / N[w].sum(0)
        boot.append(q - q.mean())
    lo, hi = np.quantile(boot, [0.025, 0.975], axis=0)
    rows += [[s, BANDS[b], f"{(edge[i] + edge[i + 1]) / 2:.4f}", f"{m[i]:.5f}", f"{lo[i]:.5f}", f"{hi[i]:.5f}"] for i in range(12)]
    print(f"  {s:8s} {BANDS[b]:8s} % of mean:", np.round((np.exp(m) - 1) * 100, 1))
write("results_fold", "station band_mHz hours_from_high_water ln_power ci95_low ci95_high".split(), rows)

print("\n7. Height of the 26 s peak over the neighbouring bands, yearly medians (is the peak present at all?)")
rows = []
for s in ("IU.MSKU", "G.EDA", "G.TAM"):
    d = pd.read_csv(f"../data/hourly/{s}.csv.gz")
    r = np.exp(d.ln_peak26) / (0.5 * np.exp(d.ln_side_lo) + 0.5 * np.exp(d.ln_side_hi))
    g = r.groupby(d.time_utc.str[:4]).median()
    rows += [[s, y, f"{v:.2f}"] for y, v in g.items()]
    print(f"  {s}:", " ".join(f"{y}:{v:.2f}" for y, v in g.items()))
write("results_peak_height", "station year median_ratio".split(), rows)
