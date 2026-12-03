# Experiments

`run_ladder.py` runs everything for one quantisation ladder: downloads each GGUF, dumps next-token distributions on three text sets (WikiText-2 test, PolEmo2 Polish reviews, HumanEval Python code), records per-item answers on ARC-Challenge, then computes pairwise distances and the κ statistics. It is resumable: outputs that exist are skipped.

## Setup on a CUDA machine (tested design target: RTX 4090, 24 GB)

Python 3.10 to 3.12 is required for the prebuilt CUDA wheels of llama-cpp-python. Pick the index that matches the installed CUDA runtime (`cu124`, `cu125`, `cu130`, ...; `nvidia-smi` shows the version).

```
python -m venv .venv
.venv\Scripts\activate            # Linux/macOS: source .venv/bin/activate
pip install llama-cpp-python --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu124
pip install numpy pyarrow huggingface_hub
```

## Run

One line; `--gpu-layers -1` puts every layer on the GPU. A 7B f16 file is 15 GB and fits in 24 GB of VRAM.

```
python experiments/run_ladder.py --name qwen2.5-7b --repo bartowski/Qwen2.5-7B-Instruct-GGUF --pattern "Qwen2.5-7B-Instruct-{q}.gguf" --levels f16,Q8_0,Q6_K,Q5_K_M,Q4_K_M,Q4_0,IQ4_XS,Q3_K_M,IQ3_M,Q3_K_S,IQ3_XS,Q2_K,IQ2_M --base f16 --work D:/ladder --gpu-layers -1 --arc-items 1000
```

`--work` is scratch space outside the repository. It needs about 65 GB for 13 levels with a 152k vocabulary (full distributions are kept until the pairwise step), plus the largest model file. Results land in `results/<name>_<set>.json`. At least 32 GB of system RAM is advisable for the pairwise step.

To check that the GPU is used, the first model should process 4096 positions in seconds, not minutes. If it is slow, the installed wheel is the CPU build: reinstall with `--force-reinstall --no-cache-dir` and the CUDA index.

## Files

- `dump_probs.py`: teacher-forced next-token log-probabilities for one file on one text set.
- `mc_labels.py`: per-item answers on ARC-Challenge (zero-shot, letter with the highest logit).
- `pairwise.py`: per-chunk TV, Jensen-Shannon and top-1 disagreement for every pair; per-item answer disagreement (`d_err`) for labels.
- `kappa.py`: κ_b(ε) = diam(A_b(ε))/ε for the accepted set around the base, global κ(ε) over connected components of the threshold graph, and a bootstrap over chunks or items that recomputes the distance matrix, the accepted set and both statistics in every replicate. Reports P(κ_b > 1), P(κ > 1) and |A_b|.

TV, top-1 disagreement and `d_err` are pseudometrics, so κ_b ≤ 2. Jensen-Shannon divergence is not (its square root is), so that bound does not apply to the `js` rows.
