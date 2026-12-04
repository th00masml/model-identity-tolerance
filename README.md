# Geometry of quantization error around a base model

Measurements of how far the quantized files of one language model are from the base weights and from each other, on three sizes of Qwen2.5-Instruct. The project started as a philosophical thesis about model identity (see "Where this came from"); the thesis was refuted by the data, and the measurements are what remains.

## Result

Quantized files behave like nearly independent perturbations of the base model. For two quantizations x and y of a base b, the distance between them is bounded by the Pythagorean combination of their distances to the base:

d(x, y) ≤ sqrt(d(x, b)² + d(y, b)²)

![d(x,y) against the Pythagorean sum, three model sizes](figures/pythagoras_wikitext2.png)

The ratio of the left side to the right side, over all non-base pairs:

| model | test set | measure | median | min | max |
|---|---|---|---|---|---|
| 0.5B | WikiText-2 | TV | 0.95 | 0.60 | 0.99 |
| 3B | WikiText-2 | TV | 0.93 | 0.56 | 1.00 |
| 3B | Polish reviews | TV | 0.93 | 0.46 | 1.00 |
| 3B | Python code | TV | 0.93 | 0.62 | 0.99 |
| 7B | WikiText-2 | TV | 0.95 | 0.70 | 1.00 |
| 7B | Polish reviews | TV | 0.96 | 0.59 | 1.00 |
| 7B | Python code | TV | 0.95 | 0.67 | 1.00 |
| 7B | ARC-Challenge, 1000 items | answer disagreement | 0.97 | 0.74 | 1.12 |
| 3B | ARC-Challenge, 200 items | answer disagreement | 0.96 | 0.63 | 1.41 |

![Distance to base by level and Pythagorean ratio for 0.5B, 3B and 7B](figures/sizes_wikitext2.png)

Three consequences follow.

1. A test that accepts quantized files within ε of the base bounds their mutual distance by about √2·ε, against 2ε from the triangle inequality. The observed worst case is 1.2 to 1.3 times ε, in every model, test set and measure. Read the other way: to guarantee that any two accepted files are within δ of each other, the triangle inequality requires testing each against the base at δ/2, and here about δ/√2 (0.71·δ) was enough. The gain is a constant factor, 29% on the bound, and it is measured only for quantizations of one set of weights.
2. The median below 1 means the errors are positively correlated. The correlation is strongest inside one quantization scheme: the minima (0.46 to 0.74) are pairs such as Q3_K_M and Q3_K_S, which are closer to each other than either is to the base.
3. The distance matrix looks almost ultrametric, d(x, y) ≈ max(d(x, b), d(y, b)), because the Pythagorean sum is dominated by the larger term whenever the two distances differ.

The full distance matrix for 7B on WikiText-2 (consequence 3):

![Pairwise total variation between all 13 files of Qwen2.5-7B](figures/heatmap_7b_wikitext2.png)

The acceptance test as a function of ε (consequence 1), with bootstrap intervals:

![kappa_b against epsilon for 3B and 7B on four test sets](figures/kappa_b_curves.png)

Smaller findings from the same data:

- Equal accuracy hides disagreement. At 3B, f16 and Q4_0 both score 0.855 on ARC and answer differently on 8.5% of items (200 items, so 17 answers). At 7B on 1000 items the effect is smaller: Q4_K_M scores 0.888 against 0.887 and differs on 3.0%.
- The quality cliff depends on the scheme, not the bit count. At 3B, IQ3_M at 3.86 bits per weight is closer to the base (TV 0.178) than Q3_K_M at 4.12 bits (0.244).
- A collapse of 3-bit K-quants on Polish text appeared at 3B (TV 0.56 for Q3_K_M) and did not replicate at 7B.

Full numbers: `notes/pairwise_distances_qwen7b_and_synthesis.md`, `notes/pairwise_distances_qwen3b.md`, `notes/pairwise_distances_qwen05b.md`. Raw results: `results/`.

## Method

For each model, every file of one quantization ladder (9 files for 0.5B, 13 for 3B and 7B, down to 2.96 bits per weight) reads the same token ids. Distances are computed for every pair of files, not only against the base.

- Text sets: WikiText-2 test (4096 positions), PolEmo2 Polish reviews (2048), HumanEval prompts with solutions (2048). Measures: mean total variation and Jensen-Shannon divergence between next-token distributions over the full vocabulary, and the share of positions with a different top token.
- Task set: ARC-Challenge test, zero-shot, answer taken as the letter with the highest logit. Measure: share of items where two files give different answers.
- Uncertainty: bootstrap over text chunks or items, recomputing the whole distance matrix in each replicate.

Code and instructions: `experiments/README.md`. One command runs a full ladder on CPU or a CUDA GPU.

The figures are drawn from `results/` by `python experiments/figures.py` (needs matplotlib).

## Limits

- One model family (Qwen2.5-Instruct), files from two publishers (Qwen for 0.5B, bartowski for 3B and 7B).
- Only quantizations of one base. Fine-tunes and merges are not independent perturbations, and nothing here says the bound holds for them. Same-level files from different publishers were not compared either.
- The result is about quantization schemes, not about implementations in general. The same file run on a different backend, hardware or runtime version is a different kind of perturbation, and its errors need not be independent of the quantization error or of each other. No pair in the data differs by runtime, so the √2 bound should not be carried over to "test every implementation against one reference" without measuring it. The check is cheap: run a few files under two runtimes and treat each file and runtime combination as its own vertex in the distance matrix.
- 0.5B and 3B were run on CPU with llama-cpp-python 0.3.38, 7B on an RTX 4090 with 0.3.4. Comparisons are always within one runtime version.
- The Pythagorean bound is an empirical regularity. No derivation is given, and total variation is not a Euclidean distance, so the bound is not a theorem.
- Whether this regularity is already reported in the quantization literature was not checked.

## Where this came from

The project began as "model identity as a tolerance relation": the claim that "behaviourally indistinguishable within ε" is not transitive, that a quantization ladder is a sorites, and that claims of "the same model" are therefore often ill-defined. Measurement refuted the sorites picture (the ladder is a star around the base, not a chain of small steps) and showed that the failure of interchangeability among files accepted relative to the base is real but small, 20 to 30% above ε, and not established at bootstrap probability 0.95 on 1000 ARC items. The philosophical project was closed on 3 December 2026.

Two statistics from that work are implemented in `experiments/kappa.py` and reported in `results/`: κ_b(ε), the diameter of the set accepted relative to the base divided by ε, and κ(ε), the same for connected components of the threshold graph. The original project description, the literature checked and the reasoning are in `notes/project_history.md` and the other files in `notes/`.

## Use of AI

I use an AI assistant (Claude, Anthropic) in this project. It was used to search and summarise the literature, to write and fix code, to run experiments and to edit notes; successive formulations of the thesis also took shape in conversation with it. The direction of the work, the choice of topic, the decisions about what to accept and what to reject, and responsibility for the content are mine. The background in mathematical logic, semantics and philosophy of language that the work rests on is mine. I treat everything that comes from the AI as material to be checked: citations marked as unverified stay that way until I verify them in the source.
