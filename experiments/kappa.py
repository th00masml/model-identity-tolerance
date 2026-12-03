"""Interchangeability statistics from per-unit pairwise distances.

Usage: kappa.py IN.npz OUT.json BASE_LEVEL [N_BOOT]

For each metric and each eps on a grid:
  kappa_b(eps) = diam(A_b(eps)) / eps,  A_b(eps) = {x : d(x, b) <= eps}   (local, anchored at base b)
  kappa(eps)   = max over connected components C of the threshold graph of diam(C) / eps   (global)
kappa(eps) <= 1 iff the threshold relation is transitive on the measured set.
Bootstrap over units (text chunks or benchmark items) recomputes the whole
distance matrix, the accepted set, both statistics and the verdicts in every replicate.
"""
import sys, json, numpy as np

inp, out, base = sys.argv[1:4]
n_boot = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
z = np.load(inp); L = [str(x) for x in z["levels"]]; b = L.index(base); k = len(L)

def stats(M, eps):
    R = M <= eps
    acc = R[b]
    kb = M[np.ix_(acc, acc)].max() / eps
    C = R.copy()
    for _ in range(4):  # transitive closure, enough for k <= 16
        C = (C.astype(np.int32) @ C.astype(np.int32)) > 0
    return kb, (M * C).max() / eps, int(acc.sum())

rng = np.random.default_rng(0)
res = {"levels": L, "base": base, "n_boot": n_boot, "metrics": {}}
for metric in [m for m in z.files if m not in ("levels", "correct")]:
    U = z[metric].astype(np.float64); n = U.shape[2]
    M = U.mean(2); off = M[np.triu_indices(k, 1)]
    grid = np.linspace(max(off.min() * 0.9, 1e-6), max(off.max() * 1.05, 2e-6), 120)
    point = np.array([stats(M, e) for e in grid])
    B = np.empty((n_boot, len(grid), 3))
    for r in range(n_boot):
        Mr = U[:, :, rng.integers(0, n, n)].mean(2)
        B[r] = [stats(Mr, e) for e in grid]
    sib = {}  # worst sibling pair relative to the base
    for i in range(k):
        for j in range(i + 1, k):
            if b not in (i, j): sib[f"{L[i]}|{L[j]}"] = M[i, j] / max(M[i, b], M[j, b], 1e-12)
    res["metrics"][metric] = {
        "units": int(n), "matrix": M.round(6).tolist(),
        "dist_to_base": dict(zip(L, M[b].round(6).tolist())),
        "max_sibling_ratio": max(sib.items(), key=lambda t: t[1]),
        "grid": grid.tolist(),
        "kappa_b": point[:, 0].tolist(), "kappa": point[:, 1].tolist(), "accepted": point[:, 2].tolist(),
        "kappa_b_ci": np.percentile(B[:, :, 0], [2.5, 97.5], 0).tolist(),
        "kappa_ci": np.percentile(B[:, :, 1], [2.5, 97.5], 0).tolist(),
        "P_kappa_b_gt_1": (B[:, :, 0] > 1).mean(0).tolist(),
        "P_kappa_gt_1": (B[:, :, 1] > 1).mean(0).tolist(),
    }
if "correct" in z.files:
    res["accuracy"] = dict(zip(L, z["correct"].mean(1).round(4).tolist()))
json.dump(res, open(out, "w"), indent=1)
