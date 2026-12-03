# Model identity as a tolerance relation

**Status: closed on 3 December 2026 as a negative result.** The original thesis did not survive measurement. A quantization ladder is not a sorites, and the failure of interchangeability inside the class accepted relative to the base weights is real but small: κ_b peaks at 1.2 to 1.3 across three model sizes (Qwen2.5 0.5B, 3B, 7B), four test sets and three measures, and on 1000 ARC items it cannot be established at bootstrap probability 0.95. What the data do show is that quantizations behave like nearly independent perturbations of the base, d(x,y) ≤ sqrt(d(x,b)² + d(y,b)²), so a base-anchored test at ε bounds mutual distance by about √2·ε. Not tested: fine-tunes and merges, other model families, same-level files from different publishers. Summary: `notes/pairwise_distances_qwen7b_and_synthesis.md`. The code in `experiments/` runs as documented. The rest of this file is kept as the record of the project.

A theoretical project (logic, philosophy of language) on when two language-model artifacts are "the same model".

## Working thesis

"Behaviourally indistinguishable within ε" is reflexive and symmetric but not transitive. The original framing treated the quantization ladder FP16 ≈ Q8 ≈ Q6 ≈ Q5 ≈ Q4 ≈ Q3 ≈ Q2 as a sorites: each step indistinguishable, the endpoints not. The first measurement (see "Next steps") contradicts that picture for the ladder tested: the levels form a star around the base weights, and the failure of transitivity comes from pairs of siblings that are each close to the base and far from each other. The consequence stands either way: claims of "the same model" in model cards, benchmarks and weight signatures are often ill-defined.

The paper should give a formal framework (candidates: tolerance spaces, supervaluations, approximate bisimulation), derive from it which identity claims are well defined, and end with a criterion that can be checked on published quantization data.

## Empirical material

Collected in the repository th00masml/NLTK, branch `th00masml/cool-edison-ipfnpt` (reports and notes from December 2026):

- The label "Q4_K_M" does not determine a file: Liu and Tsai, arXiv 2610.19498.
- Same quantization level, different behaviour depending on who built the file: Patodiya, arXiv 2609.05881 v3; Singh et al., arXiv 2610.04403, sec. 4.9.
- Model cards from different vendors report conflicting results for the same model.
- Backend and runtime version change behaviour with identical weights: arXiv 2605.19537, 2608.04714.

## Novelty check (3 December 2026)

Verdict: partially anticipated. No source found states that ε-indistinguishability of model artifacts is a tolerance relation, or that a quantization ladder is a sorites. Most of the surrounding pieces already exist. Details and search log: `notes/neighbour_fulltext.md`, `notes/philosophy_prior_art.md`.

Work the paper has to position itself against:

- Ferrario: arXiv 2607.00220 (read in full), FAccT 2025 (arXiv 2506.03233), arXiv 2605.23922 on the EU AI Act. Identity as an equivalence relation via a stipulated level function; the author describes the cost ("flicker in and out of existence").
- Hasan, arXiv 2605.30448: a definition of (ε, q, t, A)-indistinguishability, without studying the properties of the relation.
- Jones, Ladyman, Nefdt, "Counting (on) large language models", PhilSci-Archive 27985.
- Rababah et al., arXiv 2607.08734, and TopoQuant 2611.00631: Q8 to Q2 data, each level compared with the base only.
- Xiang and Shao, arXiv 2202.01214: approximate bisimulation for compressed networks.

Risks:

1. The mathematics is elementary (triangle inequality). The contribution has to be the consequences and the criterion.
2. The sorites premise can be false on data: the base to Q8_0 step is sometimes already large (Llama-3.2-3B, ARC 0.741 to 0.628), and there is a cliff below 4 bits. The chain is a sorites only for some metrics and some ε.
3. Opposing positions: Halpern 2008, "Intransitivity and Vagueness"; Dzhafarov and Dzhafarov 2010.
4. The criterion may not be checkable on published data, because nobody compares adjacent levels with each other.

The thesis after reading Halpern and arXiv 2608.11225 (details: `notes/halpern_and_2608_11225.md`). The earlier formulation in terms of the diameter of a set was flawed: "the set S is one model at ε" is always well defined. What can fail is individuation, the partition of artifacts into models.

1. For a fixed regime (test distribution, pseudometric, ε), the threshold relation is transitive on a set of artifacts exactly when every connected component has diameter at most ε, that is, when there is a unique partition into maximal sets of diameter ε. This is an elementary lemma.
2. When the condition holds, the regime alone fixes "the same model". At ε = 0 it always holds (Nixon, arXiv 2603.21399: canonical quotient).
3. When it fails, a claim relative to a reference point is still well defined, but it only gives a 2ε bound between two artifacts that both pass; counting models requires a choice the regime does not make.
4. Finite-sample verdicts add a separate band of uncertainty around ε. This is the case Halpern covers; his argument does not touch the threshold itself.
5. Non-canonicity has two sources: the choice of test class (always) and ε > 0 (which is what breaks the partition).

Points 1 to 5 are my own inference from the reading, not results taken from the sources.

Open objections: (a) practice has a privileged reference point (the released base weights); (b) dependence on how the relata are represented; (c) empirical emptiness if real ladders have a large first step and a cliff. Objection (c) is settled by computing distances between adjacent levels, which should come before writing.

To read before submission: Silk 2026 (Mind), Bonnay and Égré 2007 "Vagueness and Introspection", the journal version of Halpern (RSL 1(4), 530-547, DOI 10.1017/S1755020308090084) with the 2009 corrigendum.

Not checked: Google Scholar, DBLP, ACM DL, OpenReview; OpenSSF, NIST and ISO texts; the model-regression literature (Bansal, Yan, Milani Fard). Some classical citations (Luce 1956, Zeeman 1962, Goodman 1951 and others) are given from memory.

## Next steps

1. Done (3 December 2026): distances between quantization levels of Qwen2.5-0.5B, see `notes/pairwise_distances_qwen05b.md`. The sorites does not hold; the ladder is a star around fp16. Transitivity fails on more than half of the ε range, and the failures come from sibling pairs. To be repeated on a larger model with files below 4 bits per weight and on text other than English Wikipedia.
2. Done (3 December 2026): Qwen2.5-3B, 13 files down to 2.96 bits per weight, on WikiText-2, Polish reviews, Python code and ARC-Challenge; see `notes/pairwise_distances_qwen3b.md`. On next-token distributions the star is close to ultrametric and κ_b stays below about 1.3. On per-item answers (ARC, 200 items) κ_b reaches 1.7, but the sample is too small for a bootstrap verdict. Files with identical accuracy differ on up to 8.5% of items. Distance to the base depends strongly on the test language.
3. Done (3 December 2026): Qwen2.5-7B on GPU, 1000 ARC items; see `notes/pairwise_distances_qwen7b_and_synthesis.md`. Across three model sizes, four test sets and three measures, κ_b peaks at 1.2 to 1.3. The task metric has the same geometry as the distributional ones; the larger effects seen at 3B (κ_b = 1.7 on 200 items, collapse of K-quants on Polish) did not replicate. The stable regularity is d(x,y) ≤ sqrt(d(x,b)² + d(y,b)²): quantizations behave like nearly independent perturbations of the base, so κ_b is bounded by √2 in practice. The claim that base-anchored identity fails interchangeability is true qualitatively and weak quantitatively.
4. Choose the formalism and sketch the definitions. Two statistics: κ_b(ε) for interchangeability inside the class accepted relative to the base, κ(ε) for whether the regime alone fixes a partition.

## Use of AI

I use an AI assistant (Claude, Anthropic) in this project. It was used to search and summarise the literature, to write and fix code, to run experiments and to edit notes; successive formulations of the thesis also took shape in conversation with it. The direction of the work, the choice of topic, the decisions about what to accept and what to reject, and responsibility for the content are mine. The background in mathematical logic, semantics and philosophy of language that the work rests on is mine. I treat everything that comes from the AI as material to be checked: citations marked as unverified stay that way until I verify them in the source.
