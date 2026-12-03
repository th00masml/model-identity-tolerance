"""Per-item answers of one GGUF file on a multiple-choice benchmark (ARC-Challenge).

Usage: mc_labels.py MODEL.gguf ARC.parquet OUT.npy [N_ITEMS]
Zero-shot; the answer is the letter with the highest next-token logit after "Answer:".
Output: int8 array of chosen option indices; prints accuracy.
"""
import os, sys, numpy as np, pyarrow.parquet as pq
from llama_cpp import Llama

GPU = int(os.environ.get("GPU_LAYERS", "0"))  # -1 puts every layer on the GPU

model, parquet, out = sys.argv[1:4]
n_items = int(sys.argv[4]) if len(sys.argv) > 4 else 500
rows = [r for r in pq.read_table(parquet).to_pylist() if list(r["choices"]["label"]) == ["A", "B", "C", "D"]][:n_items]
llm = Llama(model_path=model, n_ctx=512, logits_all=True, verbose=False, n_threads=os.cpu_count() if GPU == 0 else 4, n_gpu_layers=GPU, seed=0)
letters = [llm.tokenize(f" {c}".encode(), add_bos=False) for c in "ABCD"]
assert all(len(t) == 1 for t in letters), letters
letters = [t[0] for t in letters]
lab, gold = [], []
for r in rows:
    p = "Question: " + r["question"] + "\n" + "\n".join(f"{l}. {t}" for l, t in zip("ABCD", r["choices"]["text"])) + "\nAnswer:"
    toks = llm.tokenize(p.encode("utf-8"), add_bos=False)[:500]
    llm.reset(); llm.eval(toks)
    logits = np.array(llm.scores[llm.n_tokens - 1])
    lab.append(int(np.argmax(logits[letters]))); gold.append("ABCD".index(r["answerKey"]))
lab = np.array(lab, dtype=np.int8); np.save(out, lab)
np.save(out.replace(".npy", ".gold.npy"), np.array(gold, dtype=np.int8))
print(model.split("/")[-1], "items", len(lab), "acc", float((lab == np.array(gold)).mean()))
