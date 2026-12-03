# Neighbour papers, full-text check: do they anticipate "Model identity as a tolerance relation"?

Date of reading: 2026-12-03. Sources: alphaXiv full-text extraction (`get_paper_content`, fullText) for all four papers; Firecrawl research index for the citation graph and searches.

**Reading coverage (be aware of this before relying on any negative claim):**

| Paper | What was read |
|---|---|
| 1. 2607.00220 (v2, 2 Aug 2026) | **Whole text, sequentially**, title to last reference (25 pages). |
| 2. 2605.30448 (v1) | Sec. 1–4.2 in full, Sec. 6–8 and the reference list in full. Sec. 4.3–5 (experimental setup and results, about a third of the paper) **only keyword-searched**, not read. |
| 3. 2609.37887 (v1) | **Partial.** Read: abstract, Sec. 1, Sec. 2 up to Cor. 2.2, Thm 2.4 and the text after it, Sec. 3 "Protocol and scope", Sec. 4 from Prop. 4.2 to the Conclusion, App. A.2 (routing/composition counterexample), A.3 start, A.4 start, A.5 start, B.16 end, B.17, App. C. Everything else of the 43 pages (most proofs, most experimental appendices, most of the reference list) only keyword-searched. |
| 4. 2611.00631 | Abstract; Sec. II, III in full; Sec. IV start; Sec. V implementation and RQ1, start of RQ2; Sec. VI, VII in full; references [1]–[18]. Introduction, the rest of Sec. IV–V and references [19]–[35] only keyword-searched. |

Keyword search on the unread parts of papers 2–4 used: `transitiv, toleran, vague, sorites, theseus, supervalu, epistemic, degree, triangle, chain, accumul, compos, equivalen, bisimul, metric, identity, same model, model card, quantiz, sequence of`. Text extraction breaks formulas across lines, so a formula-level statement could be missed by this search.

Venue status and page counts are taken from the extracted text only; none of the four states a venue. Paper 4's page count was not verified.

---

## 1. "A Category Theory Account of AI Identity", arXiv 2607.00220 (closest neighbour)

### Takeaway
It defines AI identity as an **equivalence relation by construction** (same trustworthiness level, or mutual level-preserving reachability) relative to a fixed datum ♢ = (F, P, L_P). It never mentions non-transitivity, tolerance relations, vagueness, the sorites, supervaluationism, epistemicism, degrees of identity, bisimulation or quantization. It solves the problem the proposed paper raises by fiat: a level function L_P partitions the score space into plateaus. It does notice the symptom of the underlying tolerance structure (systems that "flicker in and out of existence" at level boundaries) and treats it as an engineering matter of choosing L_P.

### Cited Findings

**Bibliographic**
- Single author: Andrea Ferrario; affiliations: Institute of Biomedical Ethics and History of Medicine, University of Zürich; SUPSI, Dalle Molle Institute for Artificial Intelligence (IDSIA), Lugano; ETH Zürich. The text read is `arXiv:2607.00220v2 [math.CT] 2 Aug 2026` (title page dated August 4, 2026); 25 pages including references; no venue stated. — [arXiv 2607.00220](https://arxiv.org/abs/2607.00220)
- The index gives creation date 2026-06-30 and update 2026-08-04. — [arXiv 2607.00220](https://arxiv.org/abs/2607.00220)
- Acknowledgments: SNSF grant 229061; "OpenAI's ChatGPT version GPT-5.6 Thinking was used for language editing ... and assistance in drafting and refining the TikZ code". — [arXiv 2607.00220](https://arxiv.org/abs/2607.00220)

**What it defines (Sec. 3–5)**
- Def. 10: trustworthiness profile P = {p_1,…,p_n} with measurement conventions; quantified assessment q_P ∈ I_P = [0,1]^n; level function L_P : I_P → [K] = {1,…,K}. Def. 11: type datum ♢ = (F, P, L_P), F a techno-function. — [arXiv 2607.00220, Sec. 3.1.2](https://arxiv.org/abs/2607.00220)
- Def. 12 (inherited from Ferrario 2025): synchronic identity `a(t) =♢ b(t) ⇔ τ♢(a(t)) = τ♢(b(t))`; diachronic identity `a(t1) =♢ a(t2) ⇔ τ♢(a(t1)) = τ♢(a(t2))`, with τ♢ = L_P(q_P). — [arXiv 2607.00220, Sec. 3.1.3](https://arxiv.org/abs/2607.00220)
- The paper itself classifies the relation: "the biconditionals in Definition 12 characterize =♢ as a type-relative equivalence relation induced by equality of trustworthiness levels." — [arXiv 2607.00220, Sec. 3.1.3; repeated in Sec. 7.1](https://arxiv.org/abs/2607.00220)
- Def. 13: state x = (q_P, L_P(q_P)) ∈ S♢ (the graph of L_P). Def. 14: primitive lifecycle transformations r ∈ U♢, each a relation R_r ⊆ S♢ × S♢ (examples: "model retraining, fine-tuning, threshold adjustment, data refresh, model rollback, and documentation update"). Def. 15: free path category Path♢. Def. 16: level-preserving paths (every intermediate state has the same level; "a path that leaves a level fibre and later returns to it is excluded"). Def. 17–18: Sys♢ := Path^τ♢ / ∼τ (all parallel paths identified). Def. 19: preorder `x ⪯τ y ⇔ there exists a level-preserving path x ⇝ y`, stated to be "reflexive ... and transitive". — [arXiv 2607.00220, Sec. 4](https://arxiv.org/abs/2607.00220)
- Def. 20–26: time poset category, history functors A♢ : T_t0 → Sys♢ with time-ordered representatives, realized histories, time-synchronous natural transformations, category Traj♢,[t0,T]. — [arXiv 2607.00220, Sec. 5](https://arxiv.org/abs/2607.00220)
- Def. 27: weak identity `x ≡τ y ⇔ τ♢(x) = τ♢(y)`; strong identity = isomorphism in Sys♢, i.e. `x ⪯τ y and y ⪯τ x`. — [arXiv 2607.00220, Sec. 6.2](https://arxiv.org/abs/2607.00220)

**What it proves**
- Prop. 2 (∼τ is a congruence), Prop. 3 (Sys♢ is the thin category of the preorder ⪯τ), Prop. 4 (Traj is thin), Prop. 5 (pointwise-equal histories are equal functors). — [arXiv 2607.00220, Sec. 4–6](https://arxiv.org/abs/2607.00220)
- Theorem 1: (i) every realized history satisfies weak diachronic identity; (ii) strong diachronic identity throughout [t0,T] iff the history factors through Core(Sys♢); (iii) a time-synchronous comparison morphism implies weak synchronic identity; (iv) A♢ ≅ B♢ in Traj iff strong synchronic identity holds at every t. All proofs are short consequences of thinness. — [arXiv 2607.00220, Sec. 6.2](https://arxiv.org/abs/2607.00220)
- A consequence stated in Sec. 5.2: because every morphism preserves level, "the entire image of A♢ lies within a single trustworthiness-level fibre"; "A change of trustworthiness level marks the end of one such history and, where appropriate, the beginning of another." — [arXiv 2607.00220, Sec. 5.2](https://arxiv.org/abs/2607.00220)

**Passages that come closest to the proposed thesis (adversarial search)**
- Plateaus as tolerance: "changes within a plateau are treated as tolerable variation, whereas crossing a boundary marks a governance-relevant transition requiring escalation, reassessment, or updated safeguards". — [arXiv 2607.00220, Sec. 3.1.2](https://arxiv.org/abs/2607.00220)
- Granularity dependence: "how much profile variation is compatible with weak identity depends on the granularity of L_P: a finer level function distinguishes smaller changes, whereas a coarser function permits greater variation within one level fibre." — [arXiv 2607.00220, Sec. 6.3, Example 1](https://arxiv.org/abs/2607.00220)
- A chain of small steps, Example 2: choose "1 = λ_0 > λ_1 > ⋯ > λ_m = λ", rescale one profile coordinate step by step, assume each consecutive pair is joined by an admissible primitive transformation; the endpoints are then weakly identical. This works only because the example assumes "L_P is insensitive to changes in the i-th coordinate along the rescaling range under consideration". — [arXiv 2607.00220, Sec. 6.3, Example 2](https://arxiv.org/abs/2607.00220)
- The boundary problem, Sec. 7.2: "The function L_P should not be so sensitive to ordinary variation, measurement noise, or expected operational fluctuation in q_P that minor changes repeatedly push the system across level boundaries. If this happens, the system may appear to flicker in and out of existence with respect to a single identity-preserving history functor. This would make identity unstable, evidence transfer difficult to justify, and governance continuity practically unauditable". Remedy offered: "margin conditions around level boundaries, scenario testing, and robustness analysis"; "Metaphysically, an unstable L_P creates unstable identity histories." — [arXiv 2607.00220, Sec. 7.2](https://arxiv.org/abs/2607.00220)
- Ship of Theseus: one mention, as the standard objection to individuating artifacts by material parts: "ordinary repair, replacement, redesign, or reconfiguration threaten their persistence, as the ship of Theseus puzzle shows [Hobbes, 1655]". No further use. — [arXiv 2607.00220, Sec. 3.1.1](https://arxiv.org/abs/2607.00220)
- Williamson's *Identity and Discrimination* is in the reference list, cited once, only as one of "competing metaphysical theories of persistence [Lowe, 1983, Baker, 2004, Williamson, 2013]". Its content on non-transitive indiscriminability is not used. — [arXiv 2607.00220, Sec. 1 and References](https://arxiv.org/abs/2607.00220)
- Not present anywhere in the text (whole text read): non-transitivity as a problem, "tolerance relation", vagueness, sorites, supervaluationism, epistemicism, degrees of identity, bisimulation, quantization, compression, precision, model cards, benchmarks, weight signing. The word "transitive/transitivity" occurs only for the preorder ⪯τ and for ≤ on time. — [arXiv 2607.00220](https://arxiv.org/abs/2607.00220)

**Transformations, chains, composition**
- Retraining, fine-tuning, recalibration, rollback, data refresh, migration are primitive transformations; composition is path concatenation; relational composition is given for "weak improvement" relations: `R_J2 ∘ R_J1 = R_{J2 ∩ J1}`. — [arXiv 2607.00220, Sec. 4.1](https://arxiv.org/abs/2607.00220)
- Large language models appear only in footnote 3 (techno-function of multi-purpose systems). — [arXiv 2607.00220, footnote 3](https://arxiv.org/abs/2607.00220)

**Practical criterion**
- None that can be checked on data. Sec. 7.5: "the detailed methodology for recognizing these relations 'in the wild' requires an epistemology of AI system identity for governance and MLOps practice, and lies beyond the scope of the present paper." Footnote 4: "Realization is understood here in a metaphysical rather than epistemic sense." — [arXiv 2607.00220, Sec. 7.5, fn. 4](https://arxiv.org/abs/2607.00220)
- The governance claim it does make: applying an evaluation "to a later version or a different deployment presupposes that the relevant object has remained sufficiently identical"; the framework "identifies identity-related preconditions for transferring responsible AI claims ... without treating categorical identity as sufficient by itself for such transfer". Conclusion: where profiles, level functions and lifecycle records are absent, "the identity of a changing AI system remains insufficiently specified for reliable AI governance". — [arXiv 2607.00220, Sec. 1, Abstract, Sec. 8](https://arxiv.org/abs/2607.00220)

**References from philosophy, logic, concurrency**
- Philosophy of identity and artifacts: Quine 1969 (*Ontological Relativity*, "no entity without identity"); Carrara and Vermaas 2009 (Synthese 169); Baker 2004; Elder 2004; Lowe 1983 ("On the identity of artifacts"), Lowe 2014; Wiggins 2001 (*Sameness and Substance Renewed*); Williamson 2013 (*Identity and Discrimination*, Wiley edition); Hobbes 1655 (*De Corpore*); Marquis 2008 (history and philosophy of category theory). — [arXiv 2607.00220, References](https://arxiv.org/abs/2607.00220)
- Category theory: Eilenberg and Mac Lane 1945; Mac Lane 1963, 1965, 1971; Freyd 1964; Spivak 2014; Fong and Spivak 2018; Yanofsky 2024. — [arXiv 2607.00220, References](https://arxiv.org/abs/2607.00220)
- Philosophy of language, vagueness literature, formal logic, concurrency theory: nothing cited. Sec. 7.3 concedes the construction could partly be done in "graph-theoretic or transition-system language". — [arXiv 2607.00220, Sec. 7.3](https://arxiv.org/abs/2607.00220)
- Own programme: Ferrario 2025 (FAccT, pp. 1360–1370), Ferrario 2026a "Convex compositionality of AI identity", Ferrario 2026b (EU AI Act, FAccT '26 non-archival), Ferrario 2026c arXiv 2607.16130, Ferrario and Hatherley 2026 arXiv 2606.00037. — [arXiv 2607.00220, References](https://arxiv.org/abs/2607.00220)

**Limitations and future work (no dedicated section; scattered)**
- Refinements of the transformation vocabulary U♢ are not studied (Sec. 4.1). No monoidal structure, composition of system tokens left to related work (Sec. 7.3). Neutral between endurantism, perdurantism, stage theory (Sec. 7.4). Epistemology of recognising identity is out of scope (Sec. 7.5). Histories with different type data are not comparable at all (Sec. 5.3). — [arXiv 2607.00220](https://arxiv.org/abs/2607.00220)

### Inferences
- Every identity relation in the paper is transitive by construction (kernel of a function, or the symmetric part of a preorder). The paper therefore cannot express the proposed thesis; it sidesteps it.
- In vagueness terms, L_P is a sharp-boundary stipulation: two score vectors arbitrarily close to each other but on opposite sides of a threshold are non-identical, and two far-apart vectors in the same plateau are identical. The "flicker" passage is the paper meeting the cost of that stipulation. This is the natural point of attack and the natural point of contact.
- Ferrario's identity is about governance scores of a *system*, not behavioural distance between *model artifacts*. A Q4 and a Q8 build can be "identical" in his sense (same level) or not, depending purely on L_P; behavioural ε never appears.
- The proposed paper's claim "same-model claims are ill-defined unless relativised" is, in general form, already Ferrario's position (identity only relative to ♢). What is not his: the reason (non-transitivity of the relation people actually use), and any criterion.
- A referee who knows this paper may say: "Ferrario already shows you need a partition; your tolerance relation is just the pre-partition raw data." The answer has to be that a partition of a tolerance space is not canonical (many maximal coverings, none privileged), which is exactly why practice disagrees.

### Gaps
- Ferrario 2025 (FAccT) was not read; its content is known only through this paper's restatement.
- arXiv 2607.16130 ("boundary margins") was read at abstract level only; it may contain a quantitative treatment of borderline cases.
- v1 (30 June 2026) was not compared with v2.

---

## 2. "Bounded Behavioral Indistinguishability for Black-Box LLM Distillation", arXiv 2605.30448

### Takeaway
It already gives the formal primitive the proposed paper needs: a parametrised relation "S is (ε, q, t, A)-behaviourally indistinguishable from T". It never asks what kind of relation that is, never composes it along a chain, and does not treat quantization. It insists that indistinguishability is a claim relative to an evaluation regime and "not ... that two models are identical".

### Cited Findings
- Single author: Munawar Hasan, Michigan Technological University. `arXiv:2605.30448v1 [cs.LG] 28 May 2026`, 15 pages, no venue stated; code at github.com/mhasan08/bounded-llm-distillation. — [arXiv 2605.30448](https://arxiv.org/abs/2605.30448)
- Def. 1 (game): challenger draws hidden bit b; adversary A with budget t submits at most q prompts drawn from or selected with respect to a prompt distribution P; receives T(x_i) if b=0, S(x_i) if b=1; outputs b′. `Adv(A,q,t) = Pr[b′ = b] − 1/2`. — [arXiv 2605.30448, Sec. 3.2](https://arxiv.org/abs/2605.30448)
- Def. 2: `Adv(𝒜,q,t) = sup_{A ∈ 𝒜(q,t)} Adv(A,q,t)`; "S possesses (ε, q, t, A)-behavioral indistinguishability from T if Adv ≤ ε." — [arXiv 2605.30448, Sec. 3.2](https://arxiv.org/abs/2605.30448)
- Empirical version: discriminator accuracy minus 1/2 on balanced held-out sets; maximum over a finite adversary suite (eq. 9–11). Policy-level analogue through an evaluator π(x,y) (Sec. 3.4, eq. 12–14). — [arXiv 2605.30448, Sec. 3.3–3.4](https://arxiv.org/abs/2605.30448)
- Status of the relation: not characterised. The paper does not say whether it is symmetric, an equivalence or a metric, and no triangle inequality or composition statement appears in the parts read or in the keyword search. — [arXiv 2605.30448](https://arxiv.org/abs/2605.30448)
- Relativity of the claim: "This notion is intentionally bounded. It should not be interpreted as universal indistinguishability between T and S." "A low distinguishing advantage does not imply that the student and teacher are identical." "Behavioral indistinguishability is not a single model-level scalar independent of the test used to measure it." "not to claim that two models are identical, but to specify how difficult they are to distinguish under explicit query, computational, and adversary-class constraints." — [arXiv 2605.30448, Sec. 3.2, 3.4, 6.2, 6.7](https://arxiv.org/abs/2605.30448)
- Data: Qwen2.5-3B→0.5B and Llama-3.2-3B→1B; LoRA raises semantic similarity 0.788→0.862 (Qwen) and 0.814→0.874 (Llama); pairwise-judge advantage for Qwen falls from 0.158 (base student) to 0.081 (LoRA student). — [arXiv 2605.30448, Abstract, Sec. 6.3](https://arxiv.org/abs/2605.30448)
- Quantization, compression levels: not treated (no keyword hit for "quantiz"). Fine-tuning: LoRA distillation only. Chains: none; "multi-stage distillation" is named only as a possible extension. — [arXiv 2605.30448, Sec. 7](https://arxiv.org/abs/2605.30448)
- Non-transitivity, tolerance, vagueness, sorites, Theseus, supervaluationism, degrees of identity: no occurrence (parts read plus keyword search). — [arXiv 2605.30448](https://arxiv.org/abs/2605.30448)
- Relevant references: cryptographic indistinguishability only: Goldwasser and Micali; Rogaway and Zhang 2018; Shoup 2004 "Sequences of games"; Liu, Evans, Xiong 2026 "Beyond Indistinguishability" (IEEE S&P 2026); Hasan 2026 arXiv 2604.04876. No philosophy, no bisimulation. — [arXiv 2605.30448, References](https://arxiv.org/abs/2605.30448)
- Limitations (Sec. 7): prompt distribution is a controlled template suite; adversaries not exhaustive; two model families, LoRA only; finite samples, no confidence intervals. — [arXiv 2605.30448, Sec. 7](https://arxiv.org/abs/2605.30448)

### Inferences
- For a fixed adversary class, the sup-advantage is a pseudometric-like quantity (it is half an integral-probability-style distance), so it obeys a triangle inequality; thresholding it at ε gives a reflexive, symmetric, non-transitive relation. The paper cites Shoup's game-sequence technique, in which advantages add along a chain of hybrids, but does not draw this consequence for a chain of models. This is the exact step the proposed paper would add. (My derivation, not stated in the paper.)
- The proposed paper should adopt this definition, credit it, and not present "ε-indistinguishable" as its own contribution.
- The paper states the relation asymmetrically ("S from T", teacher as reference). That reference-centred habit is shared by papers 3 and 4 and is itself a finding: the literature measures stars around a reference, not pairwise relations.

### Gaps
- Sec. 4.3–5 not read in full; a remark on composition there is unlikely but not excluded.

---

## 3. "Behavioral Capacity Certificates for Quantized Language Models", arXiv 2609.37887

### Takeaway
It works with an **exact** behavioural equivalence (identical bounded loss on every declared input) and quotients by it; approximate sameness appears only as ε-balls around a fixed reference implementation. It never treats the approximate notion as a relation between arbitrary pairs and says nothing on transitivity. It offers the rival answer to the proposed paper: make identity exact on a declared domain and certify it.

### Cited Findings
- Authors: Arian Eamaz, Mojtaba Soltanalian, Department of Electrical and Computer Engineering, University of Illinois Chicago. `arXiv:2609.37887v1 [cs.LG] 29 Sep 2026`, 43 pages with appendices, no venue stated; code at github.com/eamaz/bcc. — [arXiv 2609.37887](https://arxiv.org/abs/2609.37887)
- Core definition: implementations e ∈ E (weights, scales, thresholds, residual and cache rules); Π(e) = g_e : X → [0,1] bounded loss; fiber `F(g) = {e ∈ E : g_e(X) = g(X) for every X ∈ X}`; "The behavioral quotient E/∼ is the set of these fibers ... e ∼ e′ exactly when g_e = g_e′"; complexity `K_{W,A}(g) = −ln ν(F(g))`. — [arXiv 2609.37887, Sec. 1, eq. (1)](https://arxiv.org/abs/2609.37887)
- Approximate notions, all centred on a reference e_0: exact sample cell `C_S(e_0)` (same loss on every X_i ∈ S); "A uniformly verified approximate cell lies in E_{η0}(e_0) = {e : sup_X |g_e(X) − g_{e0}(X)| ≤ η_0}"; tolerance cell `C_{S,ε}(e_0)` of implementations whose mean construction-loss (Brier) discrepancy from e_0 is at most ε, primary ε = 1/1024, also 1/4096, 1/256 and 0. — [arXiv 2609.37887, Sec. 3 "Protocol and scope"; App. B.17](https://arxiv.org/abs/2609.37887)
- Results stated: Thm 2.1 (behavioural Occam–KL bound holding simultaneously for every behaviour g); Cor. 2.2 (certificate-guided deployment under a damage budget); Prop. 2.3 (exact composition of fibers under fixed routing); Thm 2.4 (transfer from a sample cell to the population with independent probes); Prop. 4.1 (margin-certified sign-flip and pruning families); Prop. 4.2 (fiber mass bounds both complexity and expected perturbation damage). — [arXiv 2609.37887, Sec. 2, 4](https://arxiv.org/abs/2609.37887)
- Weights are not behaviour: "deployments with byte-identical weight checkpoints compute different functions, while activation rounding absorbs weight differences, allowing distinct checkpoints to produce identical outputs." — [arXiv 2609.37887, Sec. 1](https://arxiv.org/abs/2609.37887)
- Nearest thing to an accumulation remark, App. A.2: "With one scalar output ab and reference (a, b) = (0, 0), either individual edit to one preserves the output, while editing both changes it. Separate loss equality therefore does not compose in general sequential systems." This is non-compositionality of two edits to one reference, under exact equality. — [arXiv 2609.37887, App. A.2](https://arxiv.org/abs/2609.37887)
- Sample-relative sameness: "observed merging can support certification even when cell members differ on new inputs." Scope caveat: "A large coding-prior fiber alone does not establish a worst-case margin, tolerance to arbitrary hardware faults, or robustness to another input distribution." — [arXiv 2609.37887, after Thm 2.4; App. A.5](https://arxiv.org/abs/2609.37887)
- Data point: at mean absolute Brier tolerance 1/1024, construction-cell coverage is 86.0% under QAT and 3.2% under PTQ; "At zero tolerance, both methods have zero nonreference coverage". — [arXiv 2609.37887, Sec. 4; App. B.17](https://arxiv.org/abs/2609.37887)
- Quantization is the subject (weight, activation, KV-cache precision; GPT-2, Qwen2.5, SmolLM2, OLMoE). No chain across precision levels is analysed; comparisons are to a reference implementation. — [arXiv 2609.37887](https://arxiv.org/abs/2609.37887)
- No occurrence of non-transitivity, tolerance relation (the word "tolerance" is used only for numeric thresholds), vagueness, sorites, Theseus, supervaluationism, identity of models, model cards, signing (parts read plus keyword search). — [arXiv 2609.37887](https://arxiv.org/abs/2609.37887)
- References seen: PAC-Bayes and compression (McAllester; Maurer; Arora et al. 2018; Dziugaite and Roy 2017; Zhou et al. 2019; Lotfi et al.), functional-equivalence covers (Shen 2024), symmetry-based PAC-Bayes (Beck and Ochs 2025), HAWQ-V2, SmoothQuant, Dinh et al. 2017. No philosophy, logic or concurrency references seen. — [arXiv 2609.37887, Sec. 1](https://arxiv.org/abs/2609.37887)
- Future work (App. C): larger models and MoE, learned routing, "larger behavioral families spanning multiple layers and formats". — [arXiv 2609.37887, App. C](https://arxiv.org/abs/2609.37887)

### Inferences
- The paper keeps transitivity by demanding exactness on a declared domain; it pays with tiny or sample-relative classes. This is one horn of the dilemma the proposed paper can state: exact equivalence is well-defined but almost never holds across quantization levels; ε-closeness holds often but is not an equivalence.
- The ε-cells are closed balls around e_0. Two members of the same ball can be 2ε apart, and membership in a ball around e_0 does not give membership in a ball around another member. The paper does not need or state this.
- Useful as a citation against "same weights hash ⇒ same model" and "different weights ⇒ different model".

### Gaps
- Not a full reading (see coverage table). The reference list was not read in full; absence of philosophy or bisimulation references rests on keyword search.

---

## 4. "TopoQuant", arXiv 2611.00631

### Takeaway
Purely empirical. It measures distance from the full-precision base to each of eight quantized variants, never between adjacent levels, and has no notion of identity or equivalence. Its data show a plateau followed by a cliff below 4 bits, which bears directly on whether the proposed sorites premise holds.

### Cited Findings
- Authors and affiliations: Baha Rababah (University of Manitoba; Red River College Polytechnic), Shahzeb Qamar, Lorenz Sparrenberg, Rafet Sifa (b-it, University of Bonn), Murat Kantarcioglu (Virginia Tech), Carson K. Leung (University of Manitoba), Cuneyt Gurcan Akcora (University of Central Florida). IEEE conference layout ("Abstract—", "Index Terms"); no venue stated in the text read. — [arXiv 2611.00631](https://arxiv.org/abs/2611.00631)
- Definitions: PTQ as an operator `T_c(θ) := D_c(Q_c(θ))` for configuration c with bit width b(c) ∈ {2,3,4,5,6,8}; topological drift `δ_M(Ŵ_i^{L,(c)}, W_i^L)` between persistence diagrams of base and quantized attention matrices for M ∈ {Betti, Entropy, Landscape, PFD, PI, SWD, TSWD}; Top-1 exact-match attended token; Top-3 IoU (Jaccard) of attended tokens between base M_0 and quantized M_q. The section says it will "define two metric spaces: (1) structural drift in the weight space and (2) decision-level consistency in the output space". — [arXiv 2611.00631, Sec. III](https://arxiv.org/abs/2611.00631)
- All quantities compare a quantized variant with the base model; no adjacent-level comparison (Q5 vs Q4, etc.) is defined or reported in the parts read. — [arXiv 2611.00631, Sec. III–V](https://arxiv.org/abs/2611.00631)
- Setup: Llama-3.2-3B, Vicuna-7B-v1.5, Mistral-7B-v0.1, Llama-3.1-8B; llama.cpp formats Q8_0, Q5_0, Q4_0 and Q6_K, Q5_K, Q4_K, Q3_K, Q2_K; 500 samples each from ARC, HellaSwag, WinoGrande. K-quants give the V projection higher precision (Q6_K inside Q5_K and Q4_K; Q5_K inside Q3_K; Q4_K inside Q2_K). — [arXiv 2611.00631, Sec. V](https://arxiv.org/abs/2611.00631)
- Result: "At higher precisions (Q8_0 to Q5_K), SWD drift remains near zero while Top-1 Agreement and Top-3 IoU typically exceed 0.98. In contrast, aggressive quantization (Q3_K and Q2_K) produces large increases in topological drift accompanied by substantial declines in attention agreement, with Top-1 Agreement dropping to 0.61 and Top-3 IoU falling to 0.58 in some configurations." — [arXiv 2611.00631, Sec. V, RQ1](https://arxiv.org/abs/2611.00631)
- Practical guidance offered: "principled, data-free quantization stopping points (e.g., before the sub-4-bit exponential drift threshold)"; "identifying safe compression operating regions". No statement on model cards, benchmarks, signing or "same model". — [arXiv 2611.00631, Sec. VI, VII](https://arxiv.org/abs/2611.00631)
- It cites the authors' own "The illusion of equivalency: Statistical characterization of quantization effects in LLMs" (arXiv 2607.08734) for the point that a quantized model can keep accuracy and perplexity while its attention allocation shifts. — [arXiv 2611.00631, Sec. VI, ref. [4]](https://arxiv.org/abs/2611.00631)
- No occurrence of non-transitivity, tolerance, vagueness, sorites, identity, bisimulation (parts read plus keyword search). References [1]–[18] are ML only. — [arXiv 2611.00631](https://arxiv.org/abs/2611.00631)
- Limitations: only Q/K/V attention matrices; only llama.cpp uniform and K-quants; persistence diagrams cost O(d³); mixed per-projection precision confounds the V result. — [arXiv 2611.00631, Sec. VI](https://arxiv.org/abs/2611.00631)

### Inferences
- A warning for the proposed paper. The reported shape is a long plateau (Q8 to Q5 near-identical to base) and then a sharp drop at Q3/Q2. If the Q4→Q3 or Q3→Q2 step is itself large, the premise "each adjacent step is indistinguishable" fails at that step and there is no sorites, only a threshold. The proposed chain FP16 ≈ Q8 ≈ … ≈ Q2 must be shown on adjacent-pair data; this paper does not supply it and mildly suggests the opposite for the low-bit end.
- The llama.cpp labels do not form a clean one-parameter chain (Q5_0 vs Q5_K; mixed precision inside K-quants), so "the quantization chain" is itself an idealisation that needs stating.
- Usable as a source of base-referenced numbers, not as support for non-transitivity.

### Gaps
- Introduction and part of Sec. IV–V read by keyword only; Table I values were not extracted reliably; page count and venue unverified.

---

## 5. One hop along references and citers; further papers on model identity, tolerance-equivalence, sorites

### Takeaway
No paper was found that states non-transitivity or a sorites structure for model identity under quantization or updates. The nearest further items are (a) Halpern's "Intransitivity and Vagueness", a general-logic paper arguing that intransitive indistinguishability can be modelled away, (b) Model Equality Testing, which already treats fp32 and fp16 as a disjunctive "same model" null, and (c) approximate-bisimulation work on neural network compression.

### Cited Findings
Abstract-level reading unless marked.

Citers of paper 1 (the index returned exactly two):
- arXiv 2607.20729, Denise M. Case, "Operational Identity: A Finite Audit of Declared and Implemented Rules of Sameness": declared vs implemented sameness as two partitions of a finite record domain compared in the refinement lattice; "A passing verdict is non-monotone because extending the transformation history can merge declared classes". Partition-based, so equivalence relations throughout. — [arXiv 2607.20729](https://arxiv.org/abs/2607.20729)
- arXiv 2609.24784, Andrea Ferrario, "Convex AI Compositionality and the Governance of AI System Populations": convex combinations of operational states that preserve the identity relations of paper 1. — [arXiv 2609.24784](https://arxiv.org/abs/2609.24784)

Paper 1's own programme:
- arXiv 2607.16130, Ferrario, "A Methodology for Auditable Trustworthiness Levels in AI Lifecycle Governance": level functions as auditable rules; monitoring "through level transitions, boundary margins, and profile drift". The closest thing in that programme to a treatment of borderline cases. — [arXiv 2607.16130](https://arxiv.org/abs/2607.16130)
- arXiv 2606.00037, Ferrario and Hatherley, "Update opacity": cited by paper 1; not read. — [arXiv 2607.00220, References](https://arxiv.org/abs/2607.00220)

Vagueness and intransitive indistinguishability:
- arXiv cs/0410049, Joseph Y. Halpern, "Intransitivity and Vagueness": "if the uncertainty perception and the question of when an agent reports that two things are indistinguishable are both carefully modeled, the problems disappear, and indistinguishability can indeed be taken to be an equivalence relation"; gives a logic of vagueness that handles the sorites. A direct counter-position the proposed paper must answer. — [arXiv cs/0410049](https://arxiv.org/abs/cs/0410049)
- arXiv 2603.11624, Tzouvaras, observer-based sorites semantics equal to strong Kleene logic; arXiv 1704.00450, Dinis, survey plus nonstandard-analysis approach; arXiv 2502.06596, Dean and Sanders, reverse mathematics of the sorites contrasted with supervaluationist and epistemicist responses. General logic, no ML. — [arXiv 2603.11624](https://arxiv.org/abs/2603.11624); [arXiv 1704.00450](https://arxiv.org/abs/1704.00450); [arXiv 2502.06596](https://arxiv.org/abs/2502.06596)

Model identity and equality as an empirical question:
- arXiv 2410.20247, Gao, Liang, Guestrin, "Model Equality Testing: Which Model Is This API Serving?" (passages read): two-sample test of H0: π(x)P(y|x) = π(x)Q(y|x), exact equality; in the API audit the null is composite, "the full-precision weights (P1) and the fp16-precision weights (P2)", H0 holding if the endpoint equals either; reported power against nf4 is 1.00 in all four model columns of Table 17, against int8 0.00, 0.12, 1.00, 0.92. — [arXiv 2410.20247](https://arxiv.org/abs/2410.20247)
- arXiv 2605.25673, Ristea and Mavroudis, "Referential Security as a New Paradigm for AI Evaluations": "current evaluations frequently apply to superficial labels rather than identifiable and distinct systems"; "reframes model identity as an empirically verifiable property". — [arXiv 2605.25673](https://arxiv.org/abs/2605.25673)
- arXiv 2603.19022, Leshin et al., "Behavioral Fingerprints for LLM Endpoint Stability and Identity": an endpoint can stay "healthy" while "its effective model identity changes". — [arXiv 2603.19022](https://arxiv.org/abs/2603.19022)
- arXiv 2611.10628, Kang et al., "Towards Identity-Preserving LLM Agents under Model Transition": whether agent identity is preserved "depends on the specific model pairing". — [arXiv 2611.10628](https://arxiv.org/abs/2611.10628)
- arXiv 2603.10023, Sun et al., "Defining AI Models and AI Systems": definitional boundary between model and system for regulation. — [arXiv 2603.10023](https://arxiv.org/abs/2603.10023)
- arXiv 2409.10472, Ajibode et al., semantic versioning of pre-trained language model releases on Hugging Face. — [arXiv 2409.10472](https://arxiv.org/abs/2409.10472)
- arXiv 2407.01929, Zhu and Rzeszotarski, "the Ship of Language Models": Theseus applied to the *term* "language models" in NLP papers, not to model artifacts. — [arXiv 2407.01929](https://arxiv.org/abs/2407.01929)
- Lineage and fingerprinting (same-ancestry rather than same-model): arXiv 2608.14929, 2502.00706, 2611.27831, 2610.28434. — [arXiv 2608.14929](https://arxiv.org/abs/2608.14929); [arXiv 2502.00706](https://arxiv.org/abs/2502.00706); [arXiv 2611.27831](https://arxiv.org/abs/2611.27831); [arXiv 2610.28434](https://arxiv.org/abs/2610.28434)

Quantization "looks the same but is not":
- arXiv 2607.08734, Rababah et al., "The Illusion of Equivalency: Statistical Characterization of Quantization Effects in LLMs". — [arXiv 2607.08734](https://arxiv.org/abs/2607.08734)
- arXiv 2407.09141, Dutta et al., "Accuracy is Not All You Need" (NeurIPS 2024): close accuracies hide answer flips. — [arXiv 2407.09141](https://arxiv.org/abs/2407.09141)
- arXiv 2610.00694, Almeida Felicio, "How Divergence Becomes Decision Flips in Compressed Language Models": "total variation, not KL, answers this directly"; 802 compressed and perturbed copies. — [arXiv 2610.00694](https://arxiv.org/abs/2610.00694)
- arXiv 2609.18005, Kaplan, "A Calibrated Instrument for Measuring How Inference Optimizations Affect Output Quality". — [arXiv 2609.18005](https://arxiv.org/abs/2609.18005)
- arXiv 2608.27512, Dardini et al.: quantization is "often treated as a semantically neutral optimization", creating a "validation–deployment gap". — [arXiv 2608.27512](https://arxiv.org/abs/2608.27512)

Approximate bisimulation and ε-equivalence for neural networks (prior art for the third candidate formalism):
- arXiv 2110.03726, Prabhakar, "Bisimulations for Neural Network Reduction": exact bisimulation and "an approximate notion of bisimulation that provides semantic closeness, rather than, semantic equivalence". — [arXiv 2110.03726](https://arxiv.org/abs/2110.03726)
- arXiv 2202.01214, Xiang and Shao, "Approximate Bisimulation Relations for Neural Networks and Application to Assured Neural Network Compression". — [arXiv 2202.01214](https://arxiv.org/abs/2202.01214)
- arXiv 2112.06582, Teuber et al.: "the epsilon-equivalence problem is coNP-complete" for neural networks. — [arXiv 2112.06582](https://arxiv.org/abs/2112.06582)
- arXiv 2505.15587, Spork et al., (ε, δ)-bisimulation for CTMCs; arXiv 2111.03117, Bartoletti et al., approximate bisimilarity where the error after composition is computed from the component errors. — [arXiv 2505.15587](https://arxiv.org/abs/2505.15587); [arXiv 2111.03117](https://arxiv.org/abs/2111.03117)

### Inferences
- Model Equality Testing is a closer empirical neighbour than three of the four assigned papers: it operationalises "is this the same model" and already had to decide by stipulation that fp16 counts as the same and nf4 does not. That stipulation is the thing the proposed paper theorises.
- The approximate-bisimulation literature already contains the standard fact that ε-bisimilarity is not transitive and that precisions add under composition. Choosing that formalism gives less novelty in the mathematics; the novelty would lie in the application to identity claims.
- The "illusion of equivalency / accuracy is not all you need" line is established. "Quantized models differ behaviourally more than benchmarks show" is not a new claim.

### Gaps
- Only one index (Firecrawl research: arXiv, PubMed, bioRxiv, medRxiv) was used: two citation-graph calls and four searches. Philosophy journals (Synthese, Minds and Machines, Journal of Philosophical Logic, PhilPapers) are not covered by it and were not searched. Non-arXiv work is invisible here.
- References of papers 2–4 were not expanded one by one through the graph tool; the "similar" call seeded with all four returned mainly quantization-method papers.
- None of the one-hop papers was read in full. Whether Halpern's argument applies to a thresholded statistical distance needs a full reading.

---

## 6. Verdict

### Takeaway
The proposed paper is **not already done**. Against the four neighbours: paper 1 adjacent (general relativisation claim taken), paper 2 adjacent (the ε-definition taken), paper 3 adjacent (rival exact-equivalence answer), paper 4 no theoretical overlap (data only, and a caution). The open part is the statement and consequences of non-transitivity, and a checkable criterion. The main risks are a triviality objection and a weak empirical premise, not prior publication.

### Cited Findings
- Paper 1 identity relations are equivalence relations by construction and the paper defers any operational recognition method. — [arXiv 2607.00220, Sec. 3.1.3, 7.5](https://arxiv.org/abs/2607.00220)
- Paper 2 defines (ε, q, t, A)-behavioural indistinguishability and says it is not an identity claim. — [arXiv 2605.30448, Sec. 3.2, 6.7](https://arxiv.org/abs/2605.30448)
- Paper 3 defines exact behavioural fibers and reference-centred ε-cells. — [arXiv 2609.37887, Sec. 1, 3, App. B.17](https://arxiv.org/abs/2609.37887)
- Paper 4 reports base-referenced agreement above 0.98 from Q8_0 to Q5_K and a drop to 0.61 / 0.58 at Q3_K, Q2_K in some configurations. — [arXiv 2611.00631, Sec. V](https://arxiv.org/abs/2611.00631)

### Inferences

**Per-paper verdicts**

| Neighbour | Verdict | What is taken | How to position |
|---|---|---|---|
| 1. Category theory account (2607.00220) | **Adjacent**; partially anticipates one general claim | (i) Identity of AI systems is only defined relative to an explicit datum; without it identity "remains insufficiently specified". (ii) Transfer of evaluations across versions presupposes identity. (iii) A formal identity framework for AI with weak/strong grades. (iv) Awareness that boundaries make identity unstable ("flicker"). | Present it as the partition answer: it gets transitivity by stipulating a level function. Show that the relation practitioners actually use (ε-closeness to a neighbouring artifact) is a tolerance, that turning it into a partition requires a non-canonical choice, and that Sec. 7.2 "flicker" is that choice showing through. Do not claim to be the first formal account of AI identity. |
| 2. Bounded behavioural indistinguishability (2605.30448) | **Adjacent**; the base definition is taken | The formal definition of "behaviourally indistinguishable within ε", with prompt distribution, query budget, compute budget and adversary class, and the point that it is regime-relative and not identity. | Adopt and cite the definition. New content: the algebra of the relation (reflexive, symmetric, not transitive), additivity of advantage along a chain, and what follows for identity claims. |
| 3. Behavioural capacity certificates (2609.37887) | **Adjacent** | Exact behavioural equivalence on a declared domain with a quotient; ε-balls around a reference; "byte-identical weights can compute different functions". | Use as the exact horn of a dilemma (well-defined but almost never satisfied across precision levels) and as evidence against weight-hash identity. |
| 4. TopoQuant (2611.00631) | **No overlap** in theory | Nothing theoretical. Base-referenced data across eight precision levels. | Cite as data, and address its plateau-then-cliff shape openly. |

**Overall verdict: adjacent, with the base relation and the general relativisation moral partially anticipated; the central thesis is open on the evidence gathered.**

**Sharpest formulation of what remains new**

> The relation that the literature already defines (paper 2) and measures (paper 4, Model Equality Testing), "ε-indistinguishable under a fixed evaluation regime", is a tolerance relation and not an equivalence. So "is the same model as" has no well-defined extension over a family of artifacts unless a reference artifact or a partition is stipulated, and any such stipulation is non-canonical. A same-model claim about a set of artifacts is well-defined at tolerance ε exactly when the set has diameter at most ε under the regime's distance (it is a clique of the tolerance). From adjacent-step data alone this is guaranteed only if the adjacent distances sum to at most ε; otherwise the endpoints must be measured directly. Existing answers either pick a partition by fiat (Ferrario's level function) or retreat to exact equality on a declared domain (BCC), and neither says which published identity claims survive.

None of the four papers, and nothing found one hop out, contains this statement, the sorites reading of a quantization chain, a supervaluationist or tolerance-space treatment, or a diameter-style criterion checked on published data.

**Adversarial points the proposed paper has to survive**

1. Triviality. "A thresholded pseudometric is not transitive" is a two-line observation, and the approximate-bisimulation literature states the analogous fact with additive precisions. The contribution has to be the consequences (which identity claims in model cards, benchmarks and signatures are well-formed, and a criterion), not the observation.
2. Halpern (cs/0410049) argues intransitivity of indistinguishability disappears under careful modelling of the observer. A statistical ε-test with finite samples is close to his setting. The paper needs an explicit reply.
3. The sorites premise may be empirically false at the low-bit end. TopoQuant's numbers suggest Q8 through Q5 are all near the base and the damage arrives in one or two large steps. If so, the chain has a detectable jump and the structure is a threshold, not a sorites. Adjacent-pair measurements are required before the title claim is made; none of the four papers reports them.
4. The chain is not a clean one-parameter family in llama.cpp (legacy vs K-quants, mixed precision per projection), and the README's own evidence says a label such as "Q4_K_M" does not determine a file. The objects of the relation need fixing before the relation can be studied.
5. Regime dependence cuts both ways. With a strong enough adversary and budget, FP16 vs Q8 is already distinguishable (Model Equality Testing reports power up to 1.00 against int8 for 70B models); with a weak one, FP16 vs Q2 may pass. Non-transitivity then holds only for intermediate regimes, and the paper should say for which.
6. Ferrario cites Williamson's *Identity and Discrimination* without using it. A reader from that programme will know the source of the non-transitivity argument; the proposed paper should engage Williamson directly.

### Gaps
- The novelty verdict rests on four papers read as described in the coverage table, plus abstract-level reading of about 35 further papers from one index. It does not cover philosophy databases. It is evidence that the thesis is absent from the arXiv ML neighbourhood, not that it is absent from the literature.
- Whether adjacent quantization levels are in fact mutually indistinguishable under any stated regime is unanswered by these papers.
- Ferrario 2025 (FAccT) and arXiv 2607.16130 should be read in full before the positioning against paper 1 is finalised.
