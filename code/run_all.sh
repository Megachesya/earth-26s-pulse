#!/usr/bin/env bash
# Everything from the stored hourly band powers; the last step fetches two station-months of raw data as a check.
# Python 3.12+; about 5 minutes. Figure 2 uses ../data/bins (see profile.py).
set -euo pipefail
cd "$(dirname "$0")"
python3 -m venv .venv && . .venv/bin/activate && pip -q install -r requirements.txt
python analyse.py
if [ -d ../data/bins ]; then python profile.py; else echo "../data/bins not found: using the stored results_profile.csv"; fi
python figures.py
python raw_to_hourly.py G EDA 00 2023 7
python raw_to_hourly.py G TAM 00 2010 1
echo "DONE: compare with expected_output.txt"
