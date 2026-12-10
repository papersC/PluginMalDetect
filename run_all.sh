#!/usr/bin/env bash
# Regenerate every result, table and figure. Requires data/Obfuscated-MalMem2022.csv.
set -euo pipefail
cd "$(dirname "$0")"
python scripts/run_experiments.py
python scripts/run_variability.py
python scripts/make_tables.py
python scripts/make_figures.py
python scripts/compare_with_paper.py
