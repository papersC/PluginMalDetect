"""Compare reproduced numbers with those reported in the paper (paper_reference/paper_numbers.json).
Writes results/comparison.csv and results/comparison.md."""
import json

import pandas as pd

P = json.load(open("paper_reference/paper_numbers.json"))
df = pd.read_csv("results/main_results.csv").set_index(["algo", "feature_set"])
rows = []
for algo in ("rf", "lgbm"):
    for fs in df.loc[algo].index:
        r = df.loc[(algo, fs)]
        p = P[algo]
        def add(metric, paper, ours, tol):
            rows.append({"algo": algo, "feature_set": fs, "metric": metric, "paper": paper,
                         "reproduced": round(float(ours), 4), "diff": round(float(ours) - paper, 4),
                         "material": abs(float(ours) - paper) > tol})
        for m in ("accuracy", "precision", "recall", "f1"):
            add(m, p[m][fs], r[m], 0.005)
        for k in ("TN", "FP", "FN", "TP"):
            add(k, p["confusion"][fs][k], r[k], 50)
        add("model_size_mb", p["model_size_mb"][fs], r["model_size_mb"], 0.25 * p["model_size_mb"][fs])
        add("latency_p90_ms", p["latency_p90_ms"][fs], r["latency_p90_ms_batch"], 1e9)  # hardware-dependent
        for k in ("total_nodes", "nodes_per_tree", "tree_depth"):
            pv = p["structure"][fs][k]
            add(k, pv, r[k], 0.15 * pv)
out = pd.DataFrame(rows)
out.to_csv("results/comparison.csv", index=False)
with open("results/comparison.md", "w") as f:
    f.write("| algo | feature set | metric | paper | reproduced | diff | material |\n|---|---|---|---|---|---|---|\n")
    for _, r in out.iterrows():
        f.write(f"| {r.algo} | {r.feature_set} | {r.metric} | {r.paper} | {r.reproduced} | {r['diff']} | {'**yes**' if r.material else ''} |\n")
print(out[out.material].to_string(index=False))
print(f"{int(out.material.sum())} material differences of {len(out)} compared values "
      "(latency is never flagged: it is hardware-dependent).")
