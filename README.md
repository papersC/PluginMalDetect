# PluginMalDetect

Code for the paper **"Obfuscated Malware Detection with Volatility Plugin-Specific Features"**
(V. Kumar, N. Ababneh, K. Almi'ani; submitted to the *Journal of Information Security and Applications*).

The 55 memory-forensic features of CIC-MalMem-2022 are grouped by the Volatility plugin that produces them
(psxview 14, handles 13, svcscan 7, ldrmodules 6, pslist 5, malfind 4, callbacks 3, dlllist 2, modules 1).
Random Forest and LightGBM are trained on the full set and on each plugin-specific set, and evaluated on
detection performance, p90 inference latency, pickle model size and tree structure.

## Setup

Python 3.13 is recommended (the paper used 3.13.2).

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
./scripts/download_data.sh         # or see data/README.md
```

## Run

```bash
./run_all.sh
```

This runs, in order:

| Script | What it produces |
|---|---|
| `scripts/run_experiments.py` | `results/main_results.csv`: all 20 models (2 algorithms x 10 feature sets), stratified 70:30 split, seed 42 |
| `scripts/run_variability.py` | `results/variability_*.csv`: accuracy mean/std over ten further splits (seeds 0-9) |
| `scripts/make_tables.py` | `results/tables/`: the four LaTeX tables (confusion matrices, tree structure) and `pgfplots_coordinates.txt`, the exact values plotted in the paper's inline pgfplots figures |
| `scripts/make_figures.py` | `results/figures/`: detection, latency, model-size and total-node bar charts for both algorithms, and the `dlllist` scatter plot |
| `scripts/compare_with_paper.py` | `results/comparison.{csv,md}`: reproduced numbers vs those in the earlier draft (`paper_reference/paper_numbers.json`) |

To verify that a manuscript contains exactly these tables and plotted values: `python scripts/check_paper.py path/to/main.tex`.
The scatter plot `dll_2d.pdf` shows raw dataset values and is unaffected by the experiments.

The full run takes about 2 minutes on a laptop CPU.

## Experimental settings (as in the paper)

* Stratified 70:30 train/test split, `random_state=42` (test set: 8,790 benign, 8,789 malware).
* `RandomForestClassifier(n_estimators=30, max_depth=8, random_state=42)`.
* `LGBMClassifier(n_estimators=30, max_depth=8, random_state=42)` (other parameters default).
* Metrics: accuracy, precision, recall, F1 (malware = positive class), confusion matrix.
* Latency (paper Eq. 3): each of 100 runs (after 5 warm-up runs) predicts the whole test set (17,579 rows) in one call;
  the reported value is the p90 over runs of the elapsed time in ms (`latency_p90_ms_batch`; divide by 17,579 for
  the per-sample value, also stored). RF prediction uses one thread, LightGBM its default thread count.
  Latency depends on hardware and load; absolute values and ratios vary between machines and runs.
* Model size: `len(pickle.dumps(model)) / 1e6` MB.
* Tree structure: total nodes, mean nodes per tree, mean tree depth.

## Layout

```
src/pluginmaldetect/   features.py (plugin -> feature mapping), data.py, models.py, metrics.py, experiment.py
scripts/               experiment, table, figure and comparison scripts; download_data.sh
paper_reference/       numbers in the earlier draft of the paper, used by compare_with_paper.py
data/                  place Obfuscated-MalMem2022.csv here (not committed)
results/               generated outputs
```

## License

MIT (see `LICENSE`). The dataset is distributed by the Canadian Institute for Cybersecurity under its own terms.
