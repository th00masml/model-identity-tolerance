"""Pairwise distances between quantisation levels and transitivity of the threshold relation.

Usage: pairwise.py PROBS_DIR OUT_JSON
Distances per position, then averaged: total variation, Jensen-Shannon (bits),
top-1 disagreement. Bootstrap over text chunks gives 95% intervals.
"""
import sys, json, itertools, numpy as np

d, out = sys.argv[1:3]
L = ["fp16", "q8_0", "q6_k", "q5_k_m", "q5_0", "q4_k_m", "q4_0", "q3_k_m", "q2_k"]
P = {q: np.load(f"{d}/{q}.npy", mmap_mode="r") for q in L}
n = P["fp16"].shape[0]; n_chunks = 32; per = n // n_chunks
B = 256
pos = {}  # (a,b) -> dict of per-position arrays
for a, b in itertools.combinations(L, 2):
    tv = np.empty(n); js = np.empty(n); t1 = np.empty(n)
    for s in range(0, n, B):
        la = np.asarray(P[a][s:s+B], dtype=np.float64); lb = np.asarray(P[b][s:s+B], dtype=np.float64)
        pa, pb = np.exp(la), np.exp(lb); m = 0.5 * (pa + pb); lm = np.log(m + 1e-300)
        tv[s:s+B] = 0.5 * np.abs(pa - pb).sum(1)
        js[s:s+B] = (0.5 * (pa * (la - lm)).sum(1) + 0.5 * (pb * (lb - lm)).sum(1)) / np.log(2)
        t1[s:s+B] = (la.argmax(1) != lb.argmax(1))
    pos[(a, b)] = {"tv": tv, "js": np.clip(js, 0, None), "top1": t1}
    print(a, b, round(tv.mean(), 4), round(js.mean(), 5), round(t1.mean(), 4), flush=True)

def matrix(metric, f=np.mean, idx=None):
    M = np.zeros((len(L), len(L)))
    for (a, b), v in pos.items():
        x = v[metric] if idx is None else v[metric][idx]
        M[L.index(a), L.index(b)] = M[L.index(b), L.index(a)] = f(x)
    return M

def transitive(M, eps):
    R = M <= eps
    return bool(((R.astype(int) @ R.astype(int) > 0) <= R).all())

def intransitive_ranges(M):
    """Union of half-open intervals [lo, hi) of eps where some triple a~b, b~c, not a~c exists."""
    iv = []
    for a, b, c in itertools.permutations(range(len(L)), 3):
        lo, hi = max(M[a, b], M[b, c]), M[a, c]
        if lo < hi: iv.append((lo, hi))
    iv.sort(); merged = []
    for lo, hi in iv:
        if merged and lo <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], hi)
        else: merged.append([lo, hi])
    return merged

res = {"levels": L, "positions": n, "metrics": {}}
rng = np.random.default_rng(0)
for metric in ["tv", "js", "top1"]:
    M = matrix(metric)
    boots = []
    for _ in range(1000):
        ch = rng.integers(0, n_chunks, n_chunks)
        idx = (ch[:, None] * per + np.arange(per)[None]).reshape(-1)
        boots.append(matrix(metric, idx=idx))
    boots = np.array(boots)
    off = M[np.triu_indices(len(L), 1)]
    rngs = intransitive_ranges(M)
    covered = sum(hi - lo for lo, hi in rngs)
    # share of bootstrap resamples in which a given eps is intransitive, on a grid
    grid = np.linspace(0, off.max(), 201)
    share = [float(np.mean([not transitive(Bm, e) for Bm in boots[:200]])) for e in grid]
    res["metrics"][metric] = {
        "matrix": M.round(6).tolist(),
        "ci_lo": np.percentile(boots, 2.5, 0).round(6).tolist(),
        "ci_hi": np.percentile(boots, 97.5, 0).round(6).tolist(),
        "min_dist": float(off.min()), "max_dist": float(off.max()),
        "intransitive_eps_ranges": [[float(lo), float(hi)] for lo, hi in rngs],
        "share_of_[min,max)_intransitive": float(covered / (off.max() - 0)),
        "grid": grid.tolist(), "bootstrap_share_intransitive": share,
    }
    # worst case over positions (sup distance) for tv
res["metrics"]["tv_p99"] = {"matrix": matrix("tv", lambda x: np.percentile(x, 99)).round(6).tolist()}
json.dump(res, open(out, "w"), indent=1)
