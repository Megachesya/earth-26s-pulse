"""From raw seismograms to hourly band powers.

    python raw_to_hourly.py G EDA 00 2023 7        # one station-month, compared with ../data/hourly
    python raw_to_hourly.py G TAM 00 2010 1 12     # a range of months

Raw data: vertical long-period channel LHZ, 1 sample/s, EarthScope (IRIS) fdsnws-dataselect. The full set used here is
about 1,700 station-months (6.5 GB); please keep a pause between requests. Location code "--" means an empty code.
"""
import io
import sys
import time
import urllib.request

import numpy as np
import obspy
import pandas as pd

BANDS = [("peak26", 37, 39), ("peak28", 35, 36.5), ("control", 41, 44), ("quake", 46, 56), ("low", 30, 33),
         ("side_lo", 33, 34.5), ("side_hi", 40.5, 43)]
WINDOW, NFFT = 7200, 14400  # 2 h Hann window, zero-padded to 4 h
FREQ = np.fft.rfftfreq(NFFT, 1) * 1e3
KEEP = (FREQ > 30) & (FREQ < 70)
F = FREQ[KEEP]
EDGES = np.arange(30, 60.01, 0.5)


def month_stream(net, sta, loc, y, m):
    y2, m2 = (y + 1, 1) if m == 12 else (y, m + 1)
    url = (f"https://service.iris.edu/fdsnws/dataselect/1/query?net={net}&sta={sta}&loc={loc}&cha=LHZ"
           f"&start={y}-{m:02d}-01&end={y2}-{m2:02d}-01")
    return obspy.read(io.BytesIO(urllib.request.urlopen(url, timeout=300).read()))


def hourly(st):
    st = [t for t in st if abs(t.stats.sampling_rate - 1) < 0.01 and t.stats.npts > 600]
    t0 = int(min(t.stats.starttime.timestamp for t in st) // 3600 * 3600)
    n = int(max(t.stats.endtime.timestamp for t in st) - t0) + 2
    x = np.full(n, np.nan)
    for t in st:
        i = int(round(t.stats.starttime.timestamp - t0))
        k = min(t.stats.npts, n - i)
        x[i:i + k] = t.data[:k].astype(float)
    x[np.abs(x) > 1e9] = np.nan
    ramp, hann, T, P = np.arange(WINDOW), np.hanning(WINDOW), [], []
    for i in range(0, n - WINDOW, 3600):
        w = x[i:i + WINDOW]
        bad = np.isnan(w)
        if bad.mean() > 0.02:
            continue
        w = np.where(bad, np.nanmean(w), w)
        w = (w - np.polyval(np.polyfit(ramp, w, 1), ramp)) * hann
        s = np.abs(np.fft.rfft(w, NFFT)[KEEP]) ** 2
        P.append([s[(F >= a) & (F < a + 0.5)].mean() for a in EDGES[:-1]])
        T.append(t0 + i + WINDOW // 2)  # centre of the window
    P, low = np.array(P), EDGES[:-1]
    d = pd.DataFrame({"time_utc": np.datetime_as_string(np.array(T, "datetime64[s]"), unit="h")})
    for name, a, b in BANDS:
        d["ln_" + name] = np.log(P[:, (low >= a - 0.01) & (low < b - 0.01)].mean(1) + 1e-12)
    return d


if __name__ == "__main__":
    net, sta, loc, y, m1 = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    m2 = int(sys.argv[6]) if len(sys.argv) > 6 else m1
    ref = pd.read_csv(f"../data/hourly/{net}.{sta}.csv.gz").set_index("time_utc")
    for m in range(m1, m2 + 1):
        d = hourly(month_stream(net, sta, loc, y, m)).set_index("time_utc")
        j = d.join(ref.add_suffix("_stored"), how="inner")
        worst = max((j["ln_" + b] - j["ln_" + b + "_stored"]).abs().max() for b, _, _ in BANDS)
        print(f"{net}.{sta} {y}-{m:02d}: {len(d)} hours computed, {len(j)} in the stored file, largest difference in ln power {worst:.4f}")
        time.sleep(3)
