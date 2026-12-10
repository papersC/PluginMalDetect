"""Random Forest and LightGBM with the paper's settings: 30 trees, max depth 8."""
from lightgbm import LGBMClassifier
from sklearn.ensemble import RandomForestClassifier

N_TREES = 30
MAX_DEPTH = 8


def make_model(algo, seed=42):
    if algo == "rf":
        return RandomForestClassifier(n_estimators=N_TREES, max_depth=MAX_DEPTH, random_state=seed)
    if algo == "lgbm":
        return LGBMClassifier(n_estimators=N_TREES, max_depth=MAX_DEPTH, random_state=seed, verbose=-1)
    raise ValueError(algo)


def tree_structure(model, algo):
    """Total nodes, mean nodes per tree, mean tree depth (paper Tables 5 and 7)."""
    if algo == "rf":
        nodes = [e.tree_.node_count for e in model.estimators_]
        depths = [e.tree_.max_depth for e in model.estimators_]
    else:
        info = model.booster_.dump_model()["tree_info"]
        nodes, depths = [], []
        for t in info:
            leaves = t["num_leaves"]
            nodes.append(2 * leaves - 1)
            depths.append(_lgb_depth(t["tree_structure"]))
    n = len(nodes)
    return {"total_nodes": int(sum(nodes)), "nodes_per_tree": sum(nodes) / n,
            "tree_depth": sum(depths) / n}


def _lgb_depth(node):
    if "leaf_index" in node or "left_child" not in node:
        return 0
    return 1 + max(_lgb_depth(node["left_child"]), _lgb_depth(node["right_child"]))
