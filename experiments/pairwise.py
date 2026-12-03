"""Per-unit pairwise distances between quantisation levels.

Usage: pairwise.py probs PROBS_DIR OUT.npz LEVEL1,LEVEL2,... N_CHUNKS
       pairwise.py labels LABELS_DIR OUT.npz LEVEL1,LEVEL2,...
"probs": per chunk of text, mean total variation, mean Jensen-Shannon (bits) and
top-1 disagreement of next-token distributions. "labels": per benchmark item,
1 if the two files give different answers (d_err), plus |acc difference| inputs.
Output arrays have shape [n_levels, n_levels, n_units]; analysis is in kappa.py.
"""
import sys, numpy as np

mode, d, out, levels = sys.argv[1:5]
L = levels.split(","); k = len(L)

if mode == "labels":
    lab = np.array([np.load(f"{d}/{q}.npy") for q in L])
    gold = np.load(f"{d}/{L[0]}.gold.npy")
    err = (lab[:, None, :] != lab[None, :, :]).astype(np.float32)
    np.savez(out, levels=L, err=err, correct=(lab == gold[None]).astype(np.float32))
    sys.exit()

n_chunks = int(sys.argv[5])
def load(q):
    lp = np.load(f"{d}/{q}.npy"); p = np.exp(lp)
    return p, -np.einsum("ij,ij->i", p, lp, dtype=np.float64), p.argmax(1)

n = np.load(f"{d}/{L[0]}.npy", mmap_mode="r").shape[0]; per = n // n_chunks; B = 512
res = {m: np.zeros((k, k, n_chunks), dtype=np.float32) for m in ["tv", "js", "top1"]}
for i, a in enumerate(L[:-1]):
    pa, Ha, ta = load(a)
    for j in range(i + 1, k):
        pb, Hb, tb = load(L[j])
        tv = np.empty(n); Hm = np.empty(n)
        for s in range(0, n, B):
            x, y = pa[s:s+B], pb[s:s+B]
            tv[s:s+B] = 0.5 * np.abs(x - y).sum(1, dtype=np.float64)
            m = 0.5 * (x + y)
            Hm[s:s+B] = -(m * np.log(m + 1e-45)).sum(1, dtype=np.float64)
        js = np.clip((Hm - 0.5 * (Ha + Hb)) / np.log(2), 0, None)  # JS = H(m) - (H(a)+H(b))/2
        for name, v in [("tv", tv), ("js", js), ("top1", (ta != tb).astype(float))]:
            c = v.reshape(n_chunks, per).mean(1)
            res[name][i, j] = res[name][j, i] = c
        print(a, L[j], round(float(tv.mean()), 4), round(float(js.mean()), 5), round(float((ta != tb).mean()), 4), flush=True)
        del pb
np.savez(out, levels=L, **res)
