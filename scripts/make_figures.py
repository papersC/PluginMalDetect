"""Regenerate the paper's figures as PDFs from results/main_results.csv and the dataset.
Output: results/figures/*.pdf"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pluginmaldetect import data  # noqa: E402
from pluginmaldetect.features import PLUGIN_FEATURES  # noqa: E402

ORDER = ["all"] + list(PLUGIN_FEATURES)
LABELS = [f"{fs} ({55 if fs == 'all' else len(PLUGIN_FEATURES[fs])})" for fs in ORDER]
C = {"acc": "#0072B2", "prec": "#E69F00", "rec": "#009E73", "f1": "#CC79A7",
     "base": "#969696", "hl": "#D55E00"}
plt.rcParams.update({"font.family": "serif", "font.size": 8, "pdf.fonttype": 42})
df = pd.read_csv("results/main_results.csv").set_index(["algo", "feature_set"])
out = Path("results/figures"); out.mkdir(parents=True, exist_ok=True)


def colors():
    return [C["base"] if f == "all" else C["hl"] if f == "svcscan" else C["acc"] for f in ORDER]


def detection_fig(algo, name):
    fig, ax = plt.subplots(figsize=(3.5, 2.0))
    x = np.arange(len(ORDER)); w = 0.2
    for i, (m, c, lab) in enumerate([("accuracy", "acc", "Accuracy"), ("precision", "prec", "Precision"),
                                     ("recall", "rec", "Recall"), ("f1", "f1", "F1-score")]):
        ax.bar(x + (i - 1.5) * w, [df.loc[(algo, f)][m] for f in ORDER], w, color=C[c], label=lab)
    ax.set_xticks(x, LABELS, rotation=40, ha="right", fontsize=6, family="monospace")
    ax.set_ylim(0, 1.05); ax.set_ylabel("Score"); ax.grid(axis="y", alpha=0.3)
    ax.legend(ncol=4, fontsize=6, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(); fig.savefig(out / name); plt.close(fig)


def single_fig(algo, col, ylabel, name, h=1.6):
    fig, ax = plt.subplots(figsize=(3.5, h))
    x = np.arange(len(ORDER))
    ax.bar(x, [df.loc[(algo, f)][col] for f in ORDER], 0.6, color=colors())
    ax.set_xticks(x, LABELS, rotation=40, ha="right", fontsize=6, family="monospace")
    ax.set_ylabel(ylabel); ax.grid(axis="y", alpha=0.3)
    fig.tight_layout(); fig.savefig(out / name); plt.close(fig)


for algo, tag in (("rf", "RF"), ("lgbm", "lgbm")):
    detection_fig(algo, f"plugin_comparison_detacc-{tag}.pdf")
    single_fig(algo, "latency_p90_ms_batch", "$p_{90}$ latency (ms)", f"plugin_comparison_latency-{tag}.pdf")
    single_fig(algo, "model_size_mb", "Model size (MB)", f"plugin_comparison_size-{tag}.pdf")
    single_fig(algo, "total_nodes", "Total nodes", f"{algo}_total_nodes.pdf")

# Fig.: scatter plot of the two dlllist features
X, y = data.load()
fig, ax = plt.subplots(figsize=(3.8, 2.8))
ax.scatter(X.loc[y == 0, "dlllist.ndlls"], X.loc[y == 0, "dlllist.avg_dlls_per_proc"], s=8, alpha=0.8,
           marker="o", color="#1f77b4", label="Benign")
ax.scatter(X.loc[y == 1, "dlllist.ndlls"], X.loc[y == 1, "dlllist.avg_dlls_per_proc"], s=8, alpha=0.8,
           marker="^", color="#ff7f0e", label="Malware")
ax.set_xlabel("dlllist.ndlls"); ax.set_ylabel("dlllist.avg_dlls_per_proc"); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(out / "dll_2d.pdf"); plt.close(fig)
print("wrote", sorted(p.name for p in out.iterdir()))
