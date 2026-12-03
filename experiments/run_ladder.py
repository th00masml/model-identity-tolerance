"""Run the whole experiment for one quantisation ladder, on CPU or GPU. Resumable.

Example (RTX 4090, every layer on the GPU):
  python experiments/run_ladder.py --name qwen2.5-7b \
      --repo bartowski/Qwen2.5-7B-Instruct-GGUF --pattern "Qwen2.5-7B-Instruct-{q}.gguf" \
      --levels f16,Q8_0,Q6_K,Q5_K_M,Q4_K_M,Q4_0,IQ4_XS,Q3_K_M,IQ3_M,Q3_K_S,IQ3_XS,Q2_K,IQ2_M \
      --base f16 --work D:/ladder --gpu-layers -1

Per level: download the GGUF, dump next-token log-probs on three text sets
(English Wikipedia, Polish reviews, Python code), record per-item answers on
ARC-Challenge, delete the GGUF unless --keep-models. Then pairwise distances
and the kappa statistics. Outputs that already exist are skipped.
Disk: about 2.4 GB per level per 4096 positions for a 152k vocabulary
(13 levels x 8192 positions = 63 GB) under --work; results/*.json are small.
"""
import argparse, os, subprocess, sys
from pathlib import Path
from huggingface_hub import hf_hub_download

ap = argparse.ArgumentParser()
ap.add_argument("--name", required=True); ap.add_argument("--repo", required=True)
ap.add_argument("--pattern", required=True, help="file name with {q} for the level")
ap.add_argument("--levels", required=True); ap.add_argument("--base", required=True)
ap.add_argument("--work", required=True, help="scratch directory for models and distributions")
ap.add_argument("--gpu-layers", type=int, default=0)
ap.add_argument("--chunk-len", type=int, default=129)
ap.add_argument("--arc-items", type=int, default=500)
ap.add_argument("--n-boot", type=int, default=1000)
ap.add_argument("--keep-models", action="store_true")
a = ap.parse_args()

here = Path(__file__).resolve().parent; repo_root = here.parent
work = Path(a.work) / a.name; L = a.levels.split(",")
for d in ["models", "data", "labels"]: (work / d).mkdir(parents=True, exist_ok=True)
(repo_root / "results").mkdir(exist_ok=True)
env = dict(os.environ, GPU_LAYERS=str(a.gpu_layers))
def run(*args): subprocess.run([sys.executable, *map(str, args)], check=True, env=env)

# text sets: name -> (dataset repo, file, revision, number of chunks)
TEXTS = {
    "wikitext2": ("Salesforce/wikitext", "wikitext-2-raw-v1/test-00000-of-00001.parquet", None, 32),
    "polemo2_pl": ("clarin-pl/polemo2-official", "all_text/test/0000.parquet", "refs/convert/parquet", 16),
    "humaneval_code": ("openai/openai_humaneval", "openai_humaneval/test-00000-of-00001.parquet", None, 16),
}
data = {}
for t, (rid, fn, rev, _) in TEXTS.items():
    data[t] = hf_hub_download(rid, fn, repo_type="dataset", revision=rev, local_dir=work / "data" / t)
arc = hf_hub_download("allenai/ai2_arc", "ARC-Challenge/test-00000-of-00001.parquet", repo_type="dataset", local_dir=work / "data" / "arc")
if not (work / "data" / "humaneval_text.parquet").exists():  # prompt + solution as one text column
    import pyarrow as pa, pyarrow.parquet as pq
    h = pq.read_table(data["humaneval_code"])
    pq.write_table(pa.table({"text": [p + c for p, c in zip(h["prompt"].to_pylist(), h["canonical_solution"].to_pylist())]}), work / "data" / "humaneval_text.parquet")
data["humaneval_code"] = work / "data" / "humaneval_text.parquet"

for q in L:
    todo = [t for t in TEXTS if not (work / t / f"{q}.ids.npy").exists()]
    need_arc = not (work / "labels" / f"{q}.npy").exists()
    if not todo and not need_arc: continue
    model = hf_hub_download(a.repo, a.pattern.format(q=q), local_dir=work / "models")
    for t in todo:
        (work / t).mkdir(exist_ok=True)
        run(here / "dump_probs.py", model, data[t], work / t / f"{q}.npy", TEXTS[t][3], a.chunk_len)
    if need_arc: run(here / "mc_labels.py", model, arc, work / "labels" / f"{q}.npy", a.arc_items)
    if not a.keep_models: os.remove(model)

for t in TEXTS:
    npz = work / f"{t}.npz"
    if not npz.exists(): run(here / "pairwise.py", "probs", work / t, npz, a.levels, TEXTS[t][3])
    run(here / "kappa.py", npz, repo_root / "results" / f"{a.name}_{t}.json", a.base, a.n_boot)
npz = work / "arc.npz"
run(here / "pairwise.py", "labels", work / "labels", npz, a.levels)
run(here / "kappa.py", npz, repo_root / "results" / f"{a.name}_arc.json", a.base, a.n_boot)
print("done:", sorted(p.name for p in (repo_root / "results").glob(f"{a.name}_*.json")))
