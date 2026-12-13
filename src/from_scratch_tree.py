"""Decision Tree biner sederhana dari nol untuk fitur numerik (nilai tambah T-18)."""
import numpy as np

def gini(y):
    p = np.mean(y)
    return 2 * p * (1 - p)

def best_split(X, y):
    best = (None, None, np.inf)
    for j in range(X.shape[1]):
        # Kuantil sebagai kandidat ambang agar pencarian cepat dan stabil.
        for t in np.unique(np.quantile(X[:, j], np.linspace(0.05, 0.95, 19))):
            left, right = y[X[:, j] <= t], y[X[:, j] > t]
            if len(left) == 0 or len(right) == 0:
                continue
            score = (len(left) * gini(left) + len(right) * gini(right)) / len(y)
            if score < best[2]:
                best = (j, float(t), float(score))
    return best

def build(X, y, depth=0, max_depth=3, min_leaf=10):
    if depth == max_depth or len(y) < 2 * min_leaf or gini(y) == 0:
        return {"leaf": True, "p": float(np.mean(y)), "n": int(len(y))}
    j, t, _ = best_split(X, y)
    if j is None:
        return {"leaf": True, "p": float(np.mean(y)), "n": int(len(y))}
    mask = X[:, j] <= t
    if mask.sum() < min_leaf or (~mask).sum() < min_leaf:
        return {"leaf": True, "p": float(np.mean(y)), "n": int(len(y))}
    return {"leaf": False, "j": int(j), "t": t, "n": int(len(y)),
            "left": build(X[mask], y[mask], depth + 1, max_depth, min_leaf),
            "right": build(X[~mask], y[~mask], depth + 1, max_depth, min_leaf)}

def predict_one(node, x):
    while not node["leaf"]:
        node = node["left"] if x[node["j"]] <= node["t"] else node["right"]
    return node["p"]

def predict_proba(node, X):
    return np.array([predict_one(node, x) for x in X])
