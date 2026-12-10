"""Main experiment (paper Section 4): RF and LightGBM on 'all' + nine plugin feature sets,
stratified 70:30 split with seed 42. Writes results/main_results.csv."""
import argparse
import platform
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pluginmaldetect import data, experiment  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--csv", default=data.DEFAULT_CSV)
ap.add_argument("--seed", type=int, default=42)
ap.add_argument("--latency-runs", type=int, default=100)
ap.add_argument("--out", default="results/main_results.csv")
a = ap.parse_args()

X, y = data.load(a.csv)
Xtr, Xte, ytr, yte = data.split(X, y, seed=a.seed)
print(f"train={len(Xtr)} test={len(Xte)} (malware in test: {int(yte.sum())})")
rows = experiment.run_all(Xtr, Xte, ytr, yte, seed=a.seed, latency_runs=a.latency_runs)
df = pd.DataFrame(rows)
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
df.to_csv(a.out, index=False)

import lightgbm, numpy, sklearn  # noqa: E402
Path(a.out).with_name("environment.txt").write_text(
    f"python {platform.python_version()}\nplatform {platform.platform()}\nprocessor {platform.processor()}\n"
    f"scikit-learn {sklearn.__version__}\nlightgbm {lightgbm.__version__}\n"
    f"numpy {numpy.__version__}\npandas {pd.__version__}\n")
with pd.option_context("display.width", 200):
    print(df[["algo", "feature_set", "accuracy", "precision", "recall", "f1", "FN",
              "latency_p90_ms_batch", "model_size_mb", "total_nodes"]].round(4).to_string(index=False))
print(f"wrote {a.out}")
