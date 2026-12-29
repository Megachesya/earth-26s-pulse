"""Shared pieces: data loading, tidal regression, block bootstrap over lunar months."""
import numpy as np
import pandas as pd

# Periods in hours of the nine constituents fitted together
PERIOD = dict(M2=12.4206012, S2=12.0, N2=12.65834751, K2=11.96723606, O1=25.81933871, K1=23.93447213,
              P1=24.06588766, Q1=26.868350, S1=24.0)
NAMES = list(PERIOD)
M2 = NAMES.index("M2")
LUNAR_MONTH = 29.53 * 86400
BANDS = {"peak26": "37-39", "peak28": "35-36.5", "control": "41-44", "low": "30-33"}


def design(t):
    """cos/sin columns of all constituents; t in Unix seconds."""
    return np.concatenate([[np.cos(2 * np.pi * t / (PERIOD[k] * 3600)), np.sin(2 * np.pi * t / (PERIOD[k] * 3600))]
                           for k in NAMES]).T


def phasors(c):
    return np.array([c[2 * i] - 1j * c[2 * i + 1] for i in range(len(NAMES))])


def load_tide(path="../data/sea_level_port_sonara.csv"):
    """Least-squares tide at Port Sonara. Returns the constituents and a predictor of water level (m)."""
    d = pd.read_csv(path)
    t = pd.to_datetime(d.time_utc).values.astype("datetime64[s]").astype(float)
    h = d.sea_level_mm.values / 1000.0
    ok = np.abs(h - np.median(h)) < 5
    t, h = t[ok], h[ok]
    A = np.c_[design(t), np.ones(len(t))]
    c = np.linalg.lstsq(A, h, rcond=None)[0]
    info = (len(t), 1 - np.var(h - A @ c) / np.var(h))
    level = lambda x: np.concatenate([design(q) @ c[:-1] for q in np.array_split(x, max(1, len(x) // 200000))])
    return phasors(c), level, info


def highpass(T, x):
    """Subtract the 49 h centred running median (at least 16 values)."""
    s = pd.Series(x, index=pd.to_datetime(T, unit="s"))
    return (s - s.rolling("49h", center=True, min_periods=16).median()).values


def load_station(station, band, relative=False, years=None):
    """Clean hourly series of ln(band power): earthquake hours removed, 0.3 % tails clipped."""
    d = pd.read_csv(f"../data/hourly/{station}.csv.gz")
    T = pd.to_datetime(d.time_utc).values.astype("datetime64[s]").astype(float)
    p, q = d["ln_" + band].values, d.ln_quake.values
    if relative:  # power relative to the two neighbouring bands, 33-34.5 and 40.5-43 mHz
        p = p - np.log(0.5 * np.exp(d.ln_side_lo.values) + 0.5 * np.exp(d.ln_side_hi.values) + 1e-12)
    if years:
        a, b = (np.datetime64(f"{y}-01-01", "s").astype(float) for y in years)
        k = (T >= a) & (T < b)
        T, p, q = T[k], p[k], q[k]
    return clean(T, p, q)


def clean(T, p, q):
    y, r = highpass(T, p), highpass(T, q)
    ok = np.isfinite(y) & np.isfinite(r)
    ok &= np.abs(r) < 4 * np.nanmedian(np.abs(r))
    y = y[ok]
    return T[ok], np.clip(y, *np.quantile(y, [0.003, 0.997]))


def fit(T, y, rng, n_boot=300):
    """All constituents at once; the bootstrap resamples whole 29.53-day blocks."""
    A = np.c_[design(T), np.ones(len(T))]
    block = (T // LUNAR_MONTH).astype(int)
    u = np.unique(block)
    G = np.array([A[block == b].T @ A[block == b] for b in u])
    R = np.array([A[block == b].T @ y[block == b] for b in u])
    solve = lambda w: phasors(np.linalg.solve(np.tensordot(w, G, 1) + 1e-6 * np.eye(A.shape[1]), w @ R))
    z0 = solve(np.ones(len(u)))
    zb = np.array([solve(np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)).astype(float))
                   for _ in range(n_boot)])
    return z0, zb


def amplitude_lag(z0, zb, tide, i=M2):
    """Amplitude, its standard error, lag behind the tide and its standard error (minutes)."""
    minutes = PERIOD[NAMES[i]] * 60 / 360
    err = np.sqrt(np.mean(np.abs(zb[:, i] - z0[i]) ** 2) / 2)
    lag = -np.degrees(np.angle(z0[i] / tide[i])) * minutes
    lag_err = np.degrees(np.std(np.angle(zb[:, i] / z0[i]))) * minutes
    return abs(z0[i]), err, lag, lag_err
