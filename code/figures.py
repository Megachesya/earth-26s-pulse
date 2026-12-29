"""Draws figures 1 and 2 from ../data/results_fold.csv and ../data/results_profile.csv."""
import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SEC, GRID = "#1b1b1b", "#5f5f5f", "#e4e4e4"
COL = {"G.EDA": "#257de0", "G.TAM": "#f47230", "GT.DBIC": "#00b894", "G.MBO": "#6a4ce2", "ctl": "#8a8a8a"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": "#b5b5b5", "axes.linewidth": .7,
                     "xtick.color": SEC, "ytick.color": SEC, "axes.labelcolor": SEC, "text.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False})
pct = lambda v: (np.exp(np.asarray(v)) - 1) * 100

fold = pd.read_csv("../data/results_fold.csv")
panels = [("G.EDA", "37-39", "G.EDA", "a  EDA, Cameroon, 26 s peak"), ("G.TAM", "37-39", "G.TAM", "b  TAM, Algeria (Sahara), 26 s peak"),
          ("GT.DBIC", "35-36.5", "GT.DBIC", "c  DBIC, Côte d’Ivoire, 28 s peak"), ("G.MBO", "37-39", "G.MBO", "d  MBO, Senegal, 26 s peak"),
          ("G.TAM", "41-44", "ctl", "e  TAM, control band 41–44 mHz")]
fig, ax = plt.subplots(2, 3, figsize=(7.4, 4.5), sharex=True)
ax = ax.ravel()
for a, (s, b, c, t) in zip(ax, panels):
    d = fold[(fold.station == s) & (fold.band_mHz == b)]
    x = d.hours_from_high_water
    a.axhline(0, color="#b5b5b5", lw=.7)
    a.axvline(0, color=SEC, lw=.7, ls=(0, (2, 2)))
    a.fill_between(x, pct(d.ci95_low), pct(d.ci95_high), color=COL[c], alpha=.22, lw=0)
    a.plot(x, pct(d.ln_power), color=COL[c], lw=2, marker="o", ms=4)
    a.set_ylim(-19, 21)
    a.set_title(t, loc="left", fontsize=8.2, color=INK)
x = np.linspace(-6.21, 6.21, 200)
ax[5].axvline(0, color=SEC, lw=.7, ls=(0, (2, 2)))
ax[5].plot(x, .585 * np.cos(2 * np.pi * x / 12.42), color=INK, lw=2)
ax[5].set_title("f  M2 tide at Port Sonara, m", loc="left", fontsize=8.2, color=INK)
ax[5].set_ylim(-.8, .8)
for a in ax:
    a.grid(axis="y", color=GRID, lw=.6)
    a.set_axisbelow(True)
    a.set_xlim(-6.3, 6.3)
    a.set_xticks([-6, -3, 0, 3, 6])
    a.tick_params(length=2.5, width=.6)
for i in (3, 4, 5):
    ax[i].set_xlabel("hours from M2 high water")
for i in (0, 3):
    ax[i].set_ylabel("band power, % of mean")
ax[2].tick_params(labelbottom=True)
plt.tight_layout(w_pad=1.2, h_pad=1.2)
for e in ("png", "pdf"):
    fig.savefig(f"../figures/fig1_high_water.{e}", dpi=300)

prof = pd.read_csv("../data/results_profile.csv")
fig, a = plt.subplots(figsize=(7.4, 3.3))
for f, t in ((38.0, "26 s"), (35.8, "28 s")):
    a.axvline(f, color="#b5b5b5", lw=.9, ls=(0, (2, 2)))
    a.text(f + .12, .163, t, color=SEC, fontsize=8.5)
for s, n in (("G.EDA", "EDA, Cameroon"), ("G.TAM", "TAM, Algeria"), ("GT.DBIC", "DBIC, Côte d’Ivoire")):
    d = prof[prof.station == s]
    a.fill_between(d.frequency_mHz, d.m2_amplitude - d.m2_se, d.m2_amplitude + d.m2_se, color=COL[s], alpha=.18, lw=0)
    a.plot(d.frequency_mHz, d.m2_amplitude, color=COL[s], lw=2, label=n)
a.set_xlim(30, 51.8)
a.set_ylim(0, .172)
a.set_xlabel("frequency, mHz (0.5 mHz bins)")
a.set_ylabel("amplitude of the 12.42 h variation\n(ln power)")
a.grid(axis="y", color=GRID, lw=.6)
a.set_axisbelow(True)
a.legend(frameon=False, loc="upper right", fontsize=8.5)
a.tick_params(length=2.5, width=.6)
plt.tight_layout()
for e in ("png", "pdf"):
    fig.savefig(f"../figures/fig2_frequency.{e}", dpi=300)
print("figures written")
