"""Split variability (paper Section 3.3): ten further stratified 70:30 splits, seeds 0-9.
Writes results/variability_runs.csv and results/variability_summary.csv."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pluginmaldetect import data, experiment  # noqa: E402

X, y = data.load()
rows = []
for seed in range(10):
    Xtr, Xte, ytr, yte = data.split(X, y, seed=seed)
    rows += experiment.run_all(Xtr, Xte, ytr, yte, seed=seed, measure_cost=False)
    print(f"seed {seed} done")
df = pd.DataFrame(rows)
Path("results").mkdir(exist_ok=True)
df.to_csv("results/variability_runs.csv", index=False)
summ = df.groupby(["algo", "feature_set"], sort=False)["accuracy"].agg(["mean", "std"]).reset_index()
summ.to_csv("results/variability_summary.csv", index=False)
print(summ.round(4).to_string(index=False))
print("max std:", round(summ["std"].max(), 4))
