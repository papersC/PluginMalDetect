"""One experiment = one algorithm x one feature set x one split seed."""
from .features import FEATURE_SET_ORDER, feature_set
from .metrics import detection, latency, model_size_mb, single_row_latency
from .models import make_model, tree_structure


def run(X_train, X_test, y_train, y_test, algo, fset, seed=42, measure_cost=True,
        latency_runs=100):
    cols = feature_set(fset)
    model = make_model(algo, seed=seed)
    model.fit(X_train[cols], y_train)
    res = {"algo": algo, "feature_set": fset, "n_features": len(cols), "seed": seed}
    res.update(detection(y_test, model.predict(X_test[cols])))
    if measure_cost:
        res.update(latency(model, X_test[cols], runs=latency_runs))
        res["latency_p90_ms_single_row"] = single_row_latency(model, X_test[cols])
        res["model_size_mb"] = model_size_mb(model)
        res.update(tree_structure(model, algo))
    return res


def run_all(X_train, X_test, y_train, y_test, seed=42, **kw):
    return [run(X_train, X_test, y_train, y_test, algo, fs, seed=seed, **kw)
            for algo in ("rf", "lgbm") for fs in FEATURE_SET_ORDER]
