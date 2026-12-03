"""Teacher-forced next-token log-probabilities for one GGUF file.

Usage: dump_probs.py MODEL.gguf WIKITEXT.parquet OUT.npy [N_CHUNKS] [CHUNK_LEN]

Every model sees the same token ids (tokenised once with the model's own
vocabulary, which is identical across one publisher's quantisation ladder).
Output: float32 array [n_chunks * (chunk_len - 1), n_vocab] of log-probs.
"""
import os, sys, numpy as np, pyarrow.parquet as pq
from llama_cpp import Llama

GPU = int(os.environ.get("GPU_LAYERS", "0"))  # -1 puts every layer on the GPU

model, parquet, out = sys.argv[1:4]
n_chunks = int(sys.argv[4]) if len(sys.argv) > 4 else 16
chunk_len = int(sys.argv[5]) if len(sys.argv) > 5 else 129

text = "\n".join(t for t in pq.read_table(parquet)["text"].to_pylist() if t.strip())
llm = Llama(model_path=model, n_ctx=chunk_len + 8, logits_all=True, verbose=False, n_threads=os.cpu_count() if GPU == 0 else 4, n_gpu_layers=GPU, seed=0)
toks = llm.tokenize(text.encode("utf-8"), add_bos=False)
# chunks spread evenly over the test set
stride = (len(toks) - chunk_len) // n_chunks
nv = llm.n_vocab()
res = np.lib.format.open_memmap(out, mode="w+", dtype=np.float32, shape=(n_chunks * (chunk_len - 1), nv))
ids = []
for c in range(n_chunks):
    chunk = toks[c * stride : c * stride + chunk_len]
    ids.append(chunk)
    llm.reset()
    llm.eval(chunk)
    logits = np.array(llm.scores[: chunk_len - 1], dtype=np.float64)  # position i predicts token i+1
    logits -= logits.max(axis=1, keepdims=True)
    logp = logits - np.log(np.exp(logits).sum(axis=1, keepdims=True))
    res[c * (chunk_len - 1) : (c + 1) * (chunk_len - 1)] = logp.astype(np.float32)
res.flush()
np.save(out.replace(".npy", ".ids.npy"), np.array(ids, dtype=np.int32))
tgt = np.array(ids)[:, 1:].reshape(-1)
print(model.split("/")[-1], "positions", res.shape[0], "ppl", float(np.exp(-res[np.arange(len(tgt)), tgt].mean())))
