"""Detection metrics, inference latency (p90) and pickle model size."""
import pickle
import time

import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score


def detection(y_true, y_pred):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
        "TN": int(tn), "FP": int(fp), "FN": int(fn), "TP": int(tp),
    }


def latency(model, X, runs=100, warmup=5):
    """Paper Eq. (3): t_i = (T_end - T_start) / N * 1000 for run i, reported as the 90th percentile.

    Each run predicts the whole test set (N rows) in one call. Returns the p90 over runs of the
    whole-batch time in ms (the value plotted in the paper) and the p90 per sample (that time / N).
    """
    for _ in range(warmup):
        model.predict(X)
    batch_ms = []
    for _ in range(runs):
        t0 = time.perf_counter()
        model.predict(X)
        batch_ms.append((time.perf_counter() - t0) * 1000.0)
    batch_ms = np.asarray(batch_ms)
    per_sample = batch_ms / len(X)
    return {"latency_p90_ms_per_sample": float(np.percentile(per_sample, 90)),
            "latency_p90_ms_batch": float(np.percentile(batch_ms, 90))}


def single_row_latency(model, X, n=500, seed=0):
    """p90 latency (ms) of predicting one row at a time, for comparison only."""
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(X), size=min(n, len(X)), replace=False)
    ts = []
    for i in idx:
        row = X.iloc[[i]]
        t0 = time.perf_counter()
        model.predict(row)
        ts.append((time.perf_counter() - t0) * 1000.0)
    return float(np.percentile(ts, 90))


def model_size_mb(model):
    """In-memory serialization size via pickle.dumps (paper Section 3.4), in MB (1e6 bytes)."""
    return len(pickle.dumps(model)) / 1e6
