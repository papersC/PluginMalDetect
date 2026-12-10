"""Regenerate the paper's tables and the pgfplots coordinates of its inline figures
from results/main_results.csv. Output: results/tables/*.tex"""
from pathlib import Path

import pandas as pd

ORDER = ["all", "psxview", "handles", "svcscan", "ldrmodules", "pslist", "malfind",
         "callbacks", "dlllist", "modules"]
df = pd.read_csv("results/main_results.csv").set_index(["algo", "feature_set"])
out = Path("results/tables"); out.mkdir(parents=True, exist_ok=True)


def cm_table(algo, caption, label):
    lines = [r"\begin{table}", r"\centering", rf"\caption{{{caption}}}", rf"\label{{{label}}}",
             r"\renewcommand{\arraystretch}{1.2}", r"\begin{tabular}{lrrrr}", r"\hline",
             r"\textbf{Plugin} & \textbf{TN} & \textbf{FP} & \textbf{FN} & \textbf{TP} \\", r"\hline"]
    for fs in ORDER:
        r = df.loc[(algo, fs)]
        lines.append(f"{fs:<10} & {r.TN} & {r.FP} & {r.FN} & {r.TP} \\\\")
    lines += [r"\hline", r"\end{tabular}", r"\end{table}"]
    return "\n".join(lines) + "\n"


def struct_table(algo, caption, label):
    lines = [r"\begin{table}", r"\centering", rf"\caption{{{caption}}}", rf"\label{{{label}}}",
             r"\footnotesize", r"\setlength{\tabcolsep}{3pt}", r"\renewcommand{\arraystretch}{1.15}",
             r"\begin{tabular}{lccc}", r"\hline",
             r"\textbf{Plugin} & \textbf{Total Nodes} & \textbf{Nodes / Tree} & \textbf{Tree Depth} \\", r"\hline"]
    for fs in ORDER:
        r = df.loc[(algo, fs)]
        name = "All" if fs == "all" else fs
        lines.append(f"{name:<10} & {int(r.total_nodes)} & {r.nodes_per_tree:.2f} & {r.tree_depth:.2f} \\\\")
    lines += [r"\hline", r"\end{tabular}", r"\end{table}"]
    return "\n".join(lines) + "\n"


def coords(algo, col, fmt, keys=ORDER):
    return " ".join(f"({fs},{fmt.format(df.loc[(algo, fs)][col])})" for fs in keys)


(out / "rf_confusion.tex").write_text(cm_table("rf", "Random Forest confusion matrix components", "tab:cm_components_updated"))
(out / "lgbm_confusion.tex").write_text(cm_table("lgbm", "LightGBM confusion matrix components", "tab:cm_components"))
(out / "rf_structure.tex").write_text(struct_table("rf", "Random Forest tree structure", "tab:rf_structure_plugins"))
(out / "lgbm_structure.tex").write_text(struct_table("lgbm", "LightGBM tree structure", "tab:lgbm_structure_plugins"))

others = [f for f in ORDER if f not in ("all", "svcscan")]
with open(out / "pgfplots_coordinates.tex", "w") as f:
    for algo in ("rf", "lgbm"):
        f.write(f"% ===== {algo}: detection performance figure =====\n")
        for m in ("accuracy", "precision", "recall", "f1"):
            f.write(f"% {m}\n\\addplot coordinates {{{coords(algo, m, '{:.4f}')}}};\n")
        for col, fmt, title in (("latency_p90_ms_batch", "{:.2f}", "p90 latency (ms, whole test set per run)"),
                                ("model_size_mb", "{:.4f}", "model size (MB)"),
                                ("total_nodes", "{:.0f}", "total nodes")):
            f.write(f"% ===== {algo}: {title} =====\n")
            f.write(f"% baseline: {coords(algo, col, fmt, ['all'])}\n")
            f.write(f"% others:   {coords(algo, col, fmt, others)}\n")
            f.write(f"% svcscan:  {coords(algo, col, fmt, ['svcscan'])}\n")
print("wrote", sorted(p.name for p in out.iterdir()))
