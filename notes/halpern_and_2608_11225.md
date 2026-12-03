# Halpern, "Intransitivity and Vagueness", and arXiv 2608.11225: what each implies for "Model identity as a tolerance relation"

Date of reading: 2026-12-03. Everything under "Cited Findings" is taken from text I opened. Everything under "Inferences" is my own reasoning and is not in the sources.

Read depth:

| Item | What was read |
|---|---|
| Halpern, arXiv cs/0410049 v1 (19 Oct 2004, 19 pp.) | **Whole text**, title to last reference, in two independent extractions (alphaXiv full text; the author's Cornell PDF dated 24 Aug 2004). One extraction gap in both: in Sec. 3.3 a displayed line is missing between "there are two worlds w and w′ such" and "As a consequence, (M,w) ⊨ ¬D_j R_j φ". |
| Halpern, journal version, Review of Symbolic Logic 1(4), 2008 | **Not read** (paywalled). Only the Cambridge landing page, metadata and reference list. The 24-item reference list is the same as the arXiv list, so the text is probably close, but I cannot confirm that Sec. 2 is unchanged. The 2009 corrigendum was not read. |
| arXiv 2608.11225 v1 (14 pp.) | **Whole text**, title to reference 32. |
| Bonnay & Égré, "Vagueness and Introspection" (HAL ijn_00141415, 2007) | Introduction, Sec. 3 ("Halpern's semantics") and conclusion in full; Sec. 2 and 4 skimmed. |
| Bonnay & Égré, "Inexact Knowledge with Introspection" (HAL) | Keyword search only (4 mentions of Halpern). |
| Cohen, "Inexact Knowledge and Dynamic Introspection" (PhilArchive) | Passages mentioning Halpern only. |
| Nixon, arXiv 2603.21399 | Partial: pp. 1, 2, 4–6, 9–11, 13, 16, 17, 24, 28, 30, 31 and appendix tables. |
| All other one-hop items | Abstract only, as marked. |

---

## 1. Halpern: what exactly is claimed about intransitivity, and how is it argued?

### Takeaway
Halpern does not show that the relation between *objects* (cups, artifacts) is transitive. He keeps an intransitive relation at the level of reports, and places underneath it an equivalence relation whose relata are different things: worlds that agree on the agent's subjective state. His own noise-free example gets transitivity only by binning, and he notes that binning makes neighbours distinguishable.

### Cited Findings
- Citation, verified: Joseph Y. Halpern, "Intransitivity and Vagueness", The Review of Symbolic Logic 1(4), 530–547, published online 1 December 2008, DOI 10.1017/S1755020308090084. — [Cambridge Core](https://www.cambridge.org/core/journals/review-of-symbolic-logic/article/intransitivity-and-vagueness/8EDBD403B750D848169F6A537938433A)
- arXiv has a single version, v1 of 19 Oct 2004, cs.AI, with the comment that a preliminary version appeared at KR 2004. — [arXiv cs/0410049](https://arxiv.org/abs/cs/0410049). A citing paper gives the KR 2004 pages as 121–129. — [Égré & Bonnay, Synthese, reference list](https://link.springer.com/article/10.1007/s11229-009-9684-8)
- A corrigendum exists: Review of Symbolic Logic 2(3), 591, 2009, DOI 10.1017/S175502030999027X (DOI from a ResearchGate snippet, not opened). — [PhilPapers](https://philpapers.org/rec/HALIAV-2)
- Sec. 2, step 1 (deterministic sensor): a robot's sensor is "sensitive only at the 10-grain level ... a cup with 0–9 grains results in a sensor reading of 0, 10–19 grains results in a sensor reading of 1". Then "indistinguishability would in fact be an equivalence relation", but "a cup of coffee with 9 grains of sugar would be distinguishable from cups with 10 grains". — [arXiv cs/0410049](https://arxiv.org/abs/cs/0410049)
- Step 2 (indeterminacy): drop "the assumption that the number of grains of sugar uniquely determines the reading of the sensor" (unreliable sensor, dependence on the robot's state, misreading). Assume the reading lies "between ⌊(n − 4)/10⌋ and ⌊(n + 4)/10⌋". — same source
- Step 3 (report rule): "it seems reasonable that two cups of sugar that result in a sensor reading that differ by no more than one are reported as indistinguishable, since they could have come from cups of coffee with the same number of grains of sugar. It is immediate that reports of indistinguishability will be intransitive, even if the sweetness readings themselves clearly determine an equivalence relation." A one-grain difference is always reported equivalent; a difference of at least eighteen is reported inequivalent. — same source
- Step 4 (change of relata): replace Sweeter-Than(n, n′) on grain counts by Sweeter-Than′((c, s), (c′, s′)), where s is the agent's "(subjective) state (where the state includes the time, and other features of the agent's state ...)". "The former relation may not be transitive; the latter is. But note that the latter relation does not completely determine when the agent reports c as being sweeter than c′. Intransitivity in reports of perceptions does not necessarily imply intransitivity in actual perceptions." — same source
- Sec. 2 contains no theorem or proposition. The only numbered results in the paper are Theorem 3.1 (completeness) and Theorem 3.2 (complexity). — same source
- The paper cites Poincaré 1902 for the claim "that the physical world is not transitive in this sense". Its reference list has no entry for Luce, semiorders, Goodman, Zeeman or tolerance spaces. — same source; the journal reference list is the same 24 items. — [Cambridge Core](https://www.cambridge.org/core/journals/review-of-symbolic-logic/article/intransitivity-and-vagueness/8EDBD403B750D848169F6A537938433A)

### Inferences
- The report rule in step 3, "readings differ by no more than one", is itself a threshold on a distance between readings. Halpern therefore does not remove the tolerance relation. He derives one, and adds an equivalence relation on a richer space.
- Step 1 states the trade-off the proposed paper is about. A transitive relation on the objects requires a partition with boundaries placed by the sensor design (9 against 10), and such a partition separates neighbours. A relation that never separates neighbours is intransitive. Halpern does not present this as a result, but it is what his example shows.
- The abstract's sentence "indistinguishability can indeed be taken to be an equivalence relation" is true of the relation between worlds with the same subjective state. Read as a claim about cups, it is contradicted by his own sentence "The former relation may not be transitive".

### Gaps
- I did not read the 2008 journal text or the corrigendum. If Sec. 2 was revised, the quotations above are from the 2004 text only.
- The 2004 text states the triangle inequality for Williamson's metric backwards ("d(w1,w2) + d(w2,w3) ≤ d(w1,w3)") and writes R_j(φ) where R_j(w) is meant. I do not know whether the corrigendum concerns these.

---

## 2. Halpern: the formal model and the logic of vagueness

### Takeaway
The logic has two modal operators per agent, "reports" (R) and "definitely" (D), interpreted over worlds that are pairs of an objective state and subjective states. Both operators quantify over equivalence classes. Halpern shows that the composite DR reproduces Williamson's fixed-margin "clearly" operator, which is defined by a metric ball.

### Cited Findings
- Sec. 3.1, language: L^DR_n with operators R_1..R_n ("agent i reports φ") and D_1..D_n ("according to agent i, φ is definitely the case"). — [arXiv cs/0410049](https://arxiv.org/abs/cs/0410049)
- Structures: "A vagueness structure M has the form (W, P_1, ..., P_n, π_1, ..., π_n), where P_i is a nonempty subset of W ... and π_i is an interpretation". P_i is the set of worlds "agent i initially considers plausible". "I assume that W ⊆ O × S_1 × ... S_n, where O is a set of objective states, and S_i is a set of subjective states for agent i." In the robot case "o could be the actual number of grains of sugar ... and s_i could be the reading on the robot's sensor"; the subjective state may also include "the agent's cutoff points" and "its rule for deciding when to report something as sweet". — same source
- Relations: "I write w ∼_i w′ if w and w′ agree on agent i's subjective state, and I write w ∼_o w′ if w and w′ agree on the objective part of the state ... Note that the indistinguishability relation is transitive (indeed, it is an equivalence relation)". — same source
- Truth is relative to agent and world: (M, w, i) ⊨ p iff w ∈ π_i(p). R_j φ holds iff φ holds for j at all plausible worlds with the same subjective state for j. D_j φ holds iff φ holds for j at all w′ with w ∼_o w′. — same source
- Theorem 3.1: "AX is a sound and complete axiomatization with respect to vagueness structures for the language L^DR_n." AX has KD45 axioms for each R_j (R1–R4), D1–D4, D5 "D_j φ ⇒ φ if φ is necessarily agent-independent", D6 "(D_1 φ_1 ⇒ φ_1) ∨ ... ∨ (D_n φ_n ⇒ φ_n)", necessitation for R and D, and modus ponens. — same source
- Theorem 3.2: validity and satisfiability for L^DR_n are PSPACE-complete for all n ≥ 1. — same source
- Vagueness in the logic (Sec. 3.3): conflicting reports R_i φ ∧ R_j ¬φ are consistent only when the agents' plausible sets differ; "a formula such as φ ∧ ¬D_j R_j φ is consistent ... This can be viewed as one of the hallmarks of vagueness". The logic is two-valued: "propositions do not have borderline cases ... there are borderline cases between Dφ and D¬φ". — same source
- Sorites (Sec. 3.3): he rejects the inductive step, and denies that this commits him to a sharp n, "because I do not assume an objective notion of heap ... What constitutes a heap in my framework depends not only on the objective aspects of the world ... but also on the agent and her subjective state." The step is recast with a dynamic operator, "R(Heap) ⇒ [remove 1 grain]R(Heap)", which "cannot be expressed in the logic". It fails because "at some point the agent ... is bound to say that it is no longer a heap". The step seems true because people read it as holding "in a world where I have before never been asked". — same source
- He answers Graff's three questions (semantic, epistemological, psychological) by agent- and state-dependence, adding that "the response may not even be a deterministic function of the agent's state". — same source
- Against fuzzy logic (Sec. 3.1, 4.2): "Even if p is vague, the notion 'p is true to degree .3' is precise." A degree of truth can be recovered as "the fraction of agents i such that (M, w, i) ⊨ φ", but this "does not support the semantics for ∧ typically taken in fuzzy logic". — same source
- On supervaluations (Sec. 4.3): "Both the R_j and D_i operators have some of the flavor of supervaluations"; D_i φ holds at an objective state if φ holds in all worlds extending it. — same source
- On higher-order vagueness (Sec. 4.4): iterate D and R together, as in D_i R_i D_i Red; "D_i R_i p does not imply D_i R_i D_i R_i p". — same source
- Against Williamson (Sec. 4.5): R validates Rφ ⇒ RRφ, whereas Williamson denies KK; Halpern rejects Williamson's margin premise and his "supervenience thesis", and says "rejecting this viewpoint is a central component of my approach to intransitivity and vagueness". — same source
- The link to metric tolerance (Sec. 4.5): Williamson's model is (W, d, α, π) with "(M, w) ⊨ Cφ iff (M, w′) ⊨ φ for all w′ such that d(w, w′) ≤ α". Taking worlds (t, t′) with |t − t′| ≤ α/2, Halpern shows that for objective φ, "(M, (t, t′)) ⊨ Cφ iff (M, (t, t′)) ⊨ DRφ", and that DR(Tall(TW)) holds iff t ≥ t* + α. — same source
- Closest relatives by his own account (Sec. 4.1): the context-dependent approaches of Graff, Kamp, Soames and above all Raffman 1994; his stated difference is the explicit split between objective and subjective features. — same source

### Inferences
- The result in Sec. 4.5 is a representation result: a relation defined by a metric ball of radius α is reproduced by composing two equivalence relations on a product space. The ball relation is not shown to be transitive. For the proposed paper this means the thresholded relation and Halpern's pair of equivalences are two presentations of one structure.
- DR gives a three-zone picture with fixed boundaries: definitely reported the same, definitely reported different, and a band of width set by the measurement error in between. That is a usable formal core for the proposed paper's treatment of finite-sample tests.

### Gaps
- The proof of Theorem 3.1 is not given in the text I read ("Using standard techniques of modal logic").

---

## 3. Does Halpern's dissolution apply to model artifacts?

### Takeaway
It applies to the noise in an evaluation and not to the threshold. Nothing in Halpern's paper shows that "distance at most ε" is transitive on artifacts. Everything in this section apart from the quoted lines is my inference.

### Cited Findings
- Halpern locates the intransitivity in a report rule applied to readings that "differ by no more than one", after introducing indeterminacy of the reading. — [arXiv cs/0410049](https://arxiv.org/abs/cs/0410049)
- In his deterministic case the equivalence classes are bins and "a cup of coffee with 9 grains of sugar would be distinguishable from cups with 10 grains". — same source
- He holds that a vague predicate has no objective extension and that truth is relative to agent and subjective state; conflicting reports by two agents are consistent in the logic. — same source
- The project's own material records that backend and runtime version change behaviour for the same weights, and that model cards from different vendors report conflicting results for the same model. — /home/user/model-identity-tolerance/README.md

### Inferences
- Mapping. Objective state o: the artifacts and their population-level distance d on the stipulated test distribution. Agent i: an evaluation regime (test set, metric, statistical test, ε, runtime). Subjective state s_i: the realised run (sampled items, seeds, measured statistic). R_i(same(A, B)): the regime's verdict. D_i R_i(same(A, B)): the verdict is the same on every admissible run. This mapping is natural and Halpern's objective/subjective split does correspond to true distance against test outcome.
- What transfers:
  1. The paper must say at which level its relation lives. A finite-sample verdict ("the test did not reject") is intransitive for a reason Halpern does explain, namely noise plus a cautious report rule. A referee can fairly say that this part is Halpern's robot.
  2. Multiple agents. Different vendors are different agents with different π_i and P_i, so "same model" has no agent-independent extension. This is Halpern's general position on vague predicates, and it is close to the proposed claim that there is no canonical extension. On this point he anticipates the general shape of the thesis, though not for models.
  3. The DR construction gives "robustly the same" as a margin-shrunk threshold, by the Sec. 4.5 equivalence.
  4. Non-deterministic artifacts. With sampling temperature above zero, or with runtime-dependent numerics, the subjective state is not a function of the objective state, and Halpern's two-dimensional structure fits without strain.
- What does not transfer:
  1. The threshold. Take the idealised regime: deterministic decoding, fixed test set, exact distance. The subjective state is then a function of the objective state, D and R collapse, and Halpern's apparatus has nothing left to model. The relation d(A, B) ≤ ε is still intransitive whenever some triple has d(A, B) ≤ ε, d(B, C) ≤ ε and d(A, C) > ε. Halpern's only transitive alternative here is binning, which is a stipulated partition. That is the proposed paper's claim.
  2. The change of relata. Halpern's equivalence holds between (object, state) pairs. Same-model claims in model cards and weight signatures quantify over artifacts.
  3. The psychology. His explanation of why the sorites step seems true (first-time judgments, "psychic energy", being asked repeatedly) has no counterpart for a test harness.
- A consequence the proposed paper should accept. In the deterministic regime, with a fixed reference, the predicate "within ε of the base" has a sharp cut-off at a definite rung. There is no vagueness and no paradox, only a non-transitive relation. Halpern's analysis makes plain that a sorites needs a tolerance premise that is believed and false at no identifiable point. The quantization ladder supplies that only if ε, the test or the reference is left unspecified. The word "sorites" is justified for the practice of unqualified same-model claims and is not justified for the mathematics of a fixed regime.

### Gaps
- Whether a real quantization ladder contains any triple violating transitivity at a natural ε is an empirical question that no source read here settles.

---

## 4. Responses to Halpern in the literature

### Takeaway
The most useful response is Bonnay and Égré's: Halpern's transitive two-dimensional model and a one-dimensional non-transitive model are intertranslatable, so which relation is "primitive" is a modelling choice, and they choose the non-transitive one. I found no paper that attacks Halpern's Sec. 2 from the semiorder or tolerance-space side.

### Cited Findings
- Bonnay & Égré, "Vagueness and Introspection", preprint, HAL ijn_00141415, 2007. They state the disagreement: "unlike Halpern, but in agreement with Williamson, we are ready to see non-transitivity as a property of perceptual knowledge proper." — [HAL](https://hal.science/ijn_00141415)
- Their Proposition 1 uses a "layering" L(M) of any Kripke model M = ⟨W, R, V⟩, with worlds (w, w′) and (w, w′)R′(u, u′) iff w′ = u′ and w′Ru. "R′ in L(M) is necessarily transitive and euclidian for every R, and is an equivalence relation if R is reflexive." The proposition states that truth at w under their centered semantics equals truth at (w, w) in L(M). It "applies also to Williamsons's fixed margin models ... in which two worlds w, w′ are accessible iff d(w, w′) ≤ α". — same source
- Their reading: "the operation of layering shows how it is possible to recover transitivity (and euclideanness) from a non-transitive (and non-euclidian) relation. In Halpern's approach, the intransitivity characteristic of qualitative comparison is simulated by means of two operators." — same source
- On which relation is basic: "Proposition 1 can be interpreted in two opposite ways. Like Halpern, we may consider that the relation of perceptual indiscriminability fundamentally is transitive ... But conversely, one could interpret the situation the other way around, and consider that the non-transitive relation R ... is the primitive relation." And: "we can take such a non-transitive relation as primitive ... We do not think, therefore, that any epistemic uncertainty relation should necessarily be transitive." — same source
- They group Halpern with Fara and Raffman, who also hold that perceptual indiscriminability is transitive once the context of comparison is made explicit: "phenomenal indiscriminability is transitive once it is explictly contextualized". — same source
- They say Halpern uses "perceptual" narrowly, for sub-personal sensor processing, and that what he calls a report "is in fact the qualitative notion of 'perception' that we intend". — same source
- Bonnay & Égré, "Inexact Knowledge with Introspection" (journal version of the earlier paper) refers to the 2007 preprint for "a detailed comparison of centered semantics with Halpern's 2004 treatment of inexact knowledge". — [HAL PDF](https://hal.science/ijn_00261673/file/main_jpl_1.pdf)
- Égré & Bonnay, "Vagueness, uncertainty and degrees of clarity", Synthese 174(1), 2010, p. 47, DOI 10.1007/s11229-009-9684-8: compares "Williamson's margin for error semantics, Halpern's two-dimensional semantics, and the system we call Centered semantics", then proposes degrees of clarity based on signal detection theory. Abstract only. — [Springer](https://link.springer.com/article/10.1007/s11229-009-9684-8)
- Cohen, "Inexact knowledge and dynamic introspection", Synthese 199, 2021, p. 5509: lists Halpern (2008) among the "non-dynamic critiques" of Williamson; describes it as a "different approach that uses two relations"; notes that "Dutant (2007) builds on Halpern's approach"; and says of the two-operator proposals, Halpern's included, that unlike them "my formal framework cannot be accused of being ad-hoc". — [PhilArchive](https://philarchive.org/archive/COHIKA)
- Crossref lists 12 citing works, among them Égré & Bonnay 2010, Égré & Klinedinst 2011, Alxatib & Pelletier 2011, Dietz 2013, Halpern & Kets 2014 and 2015, Cobreros, Égré, Ripley & van Rooij 2016, Cohen 2021 and 2024, and Renear 2026. — [Cambridge Core](https://www.cambridge.org/core/journals/review-of-symbolic-logic/article/intransitivity-and-vagueness/8EDBD403B750D848169F6A537938433A). PhilPapers and Google Scholar report 68 citations. — [PhilPapers](https://philpapers.org/rec/HALIAV)
- The opposite programme, which keeps a non-transitive similarity relation and changes the logic: Cobreros, Égré, Ripley & van Rooij, "Tolerant, Classical, Strict", "makes use of indifference relations to model similarity". Abstract only. — [Consensus record](https://consensus.app/papers/details/w:cb333c28-eecd-4373-93a5-c394550ea562/?utm_source=claude_desktop). Van Rooij holds that "the Sorites paradox only arises because ... the observably taller than-relation should be a semi-order, rather than a strict weak one". Abstract only. — [Consensus record](https://consensus.app/papers/details/w:65d862e2-c6b0-4886-852d-04ba470fe200/?utm_source=claude_desktop)
- Alex Silk, "Vagueness and the Comparative Form", Mind, 2026: sorites cases with comparatives that "cannot be assimilated to cases of indiscriminability or fuzziness in relevant dimensions, standards, or measurement procedures", treated with "semiorders, a well-studied threshold structure". Abstract only. — [Consensus record](https://consensus.app/papers/details/w:b43e34b3-96e5-4210-8cca-b4354cec4e32/?utm_source=claude_desktop)

### Inferences
- Bonnay and Égré give the reply the proposed paper needs, with a proof attached: Halpern's transitivity is obtained by enlarging the relata, the enlargement is always available (Proposition 1 holds for every Kripke relation), and it leaves the object-level relation as intransitive as before. The paper can add a reason for preferring the object-level relation that Bonnay and Égré lack: for artifacts there is no perceiver whose internal state is the natural relatum, and same-model claims are about artifacts.
- Silk 2026 is the most recent philosophical support for the claim that threshold intransitivity is not reducible to measurement or indiscriminability. It should be read in full before submission, since it may also be a competitor on the semiorder formalism.
- Cohen's "ad hoc" remark is a second, weaker line: two-relation models buy transitivity at the price of extra structure with no independent motivation.

### Gaps
- I could not confirm that Cobreros et al., van Rooij, Silk, Dietz or Dzhafarov & Dzhafarov discuss Halpern's Sec. 2 critically. Dietz 2013 has Halpern only in its reference list on the page I could open. Dzhafarov & Dzhafarov, Theoria 76(1), 2010, was not opened.
- Dutant 2007 was not located.
- I found no published paper whose main business is a rebuttal of Halpern's intransitivity argument. The paper's citations are mostly from the inexact-knowledge literature and concern Sec. 4.5.

---

## 5. arXiv 2608.11225: identification, definitions, and what kind of identity it defines

### Takeaway
The paper is a single-author conceptual framework about AI clones of persons. It defines a graded indiscernibility score relative to a judge and a protocol, and, as an idealisation, a family of exact depth-bounded observational equivalences. It never thresholds the score, so no tolerance relation appears.

### Cited Findings
- Title: "Identity from the Outside: A Conceptual Framework and Research Program for AI Personality Clones". Author: Luc E. Brunet (submitter name Luc Émile Brunet). Affiliation on the PDF: "R&D Mediation". Subject class cs.AI, licence CC BY 4.0, one arXiv version (v1, 27 Jul 2026), no journal reference or comment. — [arXiv 2608.11225](https://arxiv.org/abs/2608.11225)
- The PDF header reads "Preprint — v2, July 2026" although arXiv holds only v1. Length 14 pages, 32 references. — [arXiv 2608.11225](https://arxiv.org/abs/2608.11225)
- Stance: "we refrain from ruling on the interiority of a system and approach identity through the indiscernibility of manifestations". The author calls this "a methodological, relational operationalism". — same source
- Three criteria: I_target (fidelity to a target person), I_human (generic human-likeness), I_indiv (individuality); "These criteria are logically independent". — same source
- Relativity: "we index indiscernibility by the observation protocol: calendar duration, number and depth of interactions, and judge class. Identity, on this approach, admits of degrees, and the degree is a property of the (system, observer, protocol) triple — not of the system alone." The "admits of degrees" claim carries a citation to Parfit 1971. — same source
- Definition, Sec. 3.1: a judge j acts under a protocol π specifying "(i) whether the judge sees one system or a matched pair, (ii) whether the judge knows the target person, (iii) an interrogation budget, and (iv) a decision task". For original P and clone Q the distinguishing advantage is Adv_{π,j}(P, Q) ∈ [0, 1], "for a binary forced choice, Adv = |2 · accuracy − 1|", and "I_{π,j} = 1 − Adv_{π,j}(P, Q)" (Eq. 3). For a class J of judges one reports "the empirical mean (typical-judge indiscernibility) or the infimum over J (adversarial indiscernibility)". — same source
- Idealised Boolean counterpart, Sec. 4.1: "Two terms are equivalent iff no context C[·] distinguishes them by observable behaviour. The judge becomes, formally, a context"; "equivalence bounded to k exchanges defines a hierarchy ≅_1 ⊇ ≅_2 ⊇ ... ⊇ ≅_∞". Sec. 4.5: "E_1 ≅_k E_2 iff no context of interaction depth ≤ k distinguishes them". — same source
- The author marks the limit of the Boolean notions: "both are Boolean, whereas our subject is graded and stochastic: the appropriate tools are probabilistic transition systems equipped with behavioural pseudometrics or depth-bounded distinguishing games. Developing the framework in that quantitative setting is future work". — same source
- Sec. 4 is labelled "a disciplined analogy, not a theory". — same source
- Self-comparison baseline, Sec. 7.1: "the original is not exact to itself, and a clone's fidelity ceiling is set by the person's own self-consistency, not by technology". Evaluation should be benchmarked "against the original's own longitudinal variability". — same source

### Inferences
- Indiscernibility here is not Leibnizian. It is relative to a class of observers and a protocol, and it comes in degrees. The exact relations ≅_k are equivalence relations by construction, though the paper does not say so in those words. The graded score is never turned into a binary relation, so the question of transitivity does not arise in the text.
- The relata differ from the proposed paper's. Brunet compares a clone with a person. The proposed paper compares model artifacts with each other.

### Gaps
- No venue information beyond arXiv. Firecrawl's citation index returned no citing papers.

---

## 6. arXiv 2608.11225: non-transitivity, tolerance, sorites, thresholds, quantization, and the relativity claim

### Takeaway
None of the proposed paper's specific vocabulary or claims appears. The paper does anticipate, for persona clones, the statement that identity is relative to an observer and protocol and is a matter of degree.

### Cited Findings
- Term search over the full text: "transitiv" 0 occurrences, "toleran" 0, "vague" 0, "sorites" 0, "epsilon" or "ε" 0, "quantiz" 0, "fine-tun" 0, "Leibniz" 0. "threshold" occurs once, about moral status: "We do not claim to know where thresholds lie". "compress" occurs only in the Kolmogorov sense. — [arXiv 2608.11225](https://arxiv.org/abs/2608.11225)
- "Version" occurs as "versionability", meaning that an agent's state can be checkpointed, reverted or duplicated. The central conjecture: "Under (H1)–(H4), versionability and resettability tend to degrade long-horizon indiscernibility". This concerns the agent's behaviour under known revocability and not successive releases of a model. — same source
- The one mention of chains: Experiment 4 asks how detection scales "in iterated spawn–testament–respawn chains". No property of the relation along a chain is stated. — same source
- The nearest thing to the relativity thesis is the "(system, observer, protocol) triple" sentence quoted in Sec. 5 above, with "Talk of an 'indiscernibility score' is empty without a protocol." — same source
- Divergence over time is treated as expected: "A clone perfect at t0 diverges from the original because they consume different streams. This is no defect". — same source
- Philosophy cited: Chalmers 1995, Turing 1950, Locke, Parfit 1971, Strohminger & Nichols 2014 and 2015. Logic and computer science cited: Church 1936, Barendregt 1984, Morris 1968, Milner 1999, Desharnais et al. 2004 ("Metrics for labelled Markov processes"), Girard 1987, Moggi 1991, Rutten 2000, Jacobs 2016. Nothing from the vagueness, semiorder or tolerance-space literature. — same source
- Limitations (Sec. 8): "This is a conceptual framework and research program, not a body of results"; the factorization is "heuristic and not yet identifiable"; the formal part's "quantitative version (probabilistic bisimulation metrics) remains to be built"; the central claim is "a conditional conjecture". Future work is the four experiments of Sec. 6. — same source

### Inferences
- Anticipated: that behavioural indiscernibility, relative to a stated judge class and protocol, can serve as an operational identity criterion for an AI system, and that the result is a degree belonging to a triple and not to the system. The proposed paper cannot claim either point as new and should cite this paper for it, alongside Hasan (2605.30448).
- Not anticipated: thresholding the degree at ε; the resulting relation being reflexive and symmetric but not transitive; any chain or ladder argument; the absence of a canonical partition; the diameter criterion; quantization or any other family of model artifacts.
- One point cuts against the proposed paper. Brunet's "the original is not exact to itself" means that for stochastic systems the measured self-distance is positive. At the level of test outcomes, reflexivity holds only if ε exceeds the noise floor. The paper should state this condition.

### Gaps
- None for this paper; it was read in full.

---

## 7. One hop from 2608.11225: further work on behavioural indiscernibility as an identity criterion

### Takeaway
One item matters: Nixon (2603.21399) proves that exact probe-bounded indistinguishability yields a canonical, unique quotient, and then uses classes of pairwise distance at most ε in the approximate case. That is the diameter condition, in a different domain, used as a soundness condition for merging. The other items are adjacent.

### Cited Findings
- arXiv 2603.21399, Anthony T. Nixon, "The Myhill–Nerode Theorem for Bounded Interaction: Canonical Abstractions via Agent-Bounded Indistinguishability" (partial read). Opening: "When are two environments 'the same'? The answer depends on who is asking." A probe family Π induces a pseudometric (Prop. 3.2). Def. 4.1: histories are Π-equivalent iff their probe distance is 0; Prop. 4.2 proves this is an equivalence relation. Theorem 4.4 as summarised by the paper: "for a fixed probe family, the probe-exact quotient is canonical, minimal, and unique up to isomorphism". — [arXiv 2603.21399](https://arxiv.org/abs/2603.21399)
- Same paper, approximate case. Def. 5.1 is named "ε-equivalence": "M ∼ε N if D(M, N) ≤ ε". Theorem 3.6 assumes "a partition of histories into classes with pairwise probe-distance at most ε". Figure 1 builds it by "ε-Clustering ... complete linkage". The paper says "In the approximate setting, the canonical object is the partition of histories", and applies "canonical" to the uniform belief-aggregation rule (Prop. A.1). A larger probe family gives a finer partition (Prop. 4.11). In the pages I read there is no statement that the relation with ε > 0 is not transitive or that a partition into classes of diameter at most ε is not unique. — same source
- arXiv 2605.30448, Hasan, "Bounded Behavioral Indistinguishability for Black-Box LLM Distillation": already covered in notes/neighbour_fulltext.md. — [arXiv 2605.30448](https://arxiv.org/abs/2605.30448)
- arXiv 2602.12084, Forster, Schröder, Wild, König, Nora, "Computing Distinguishing Formulae for Threshold-Based Behavioural Distances": ε-bisimulation distance and "a two-valued logic with a notion of satisfaction up to ε". Abstract only. — [arXiv 2602.12084](https://arxiv.org/abs/2602.12084)
- arXiv 2611.10628, Kang et al., "Towards Identity-Preserving LLM Agents under Model Transition": whether an agent's identity survives a backend swap "depends on the specific model pairing"; 5,760 compliance runs. Abstract only. — [arXiv 2611.10628](https://arxiv.org/abs/2611.10628)
- arXiv 2601.22977, Lei You, "Quantifying Model Uniqueness in Heterogeneous AI Ecosystems": a model's uniqueness as the part of its behaviour "irreducible to any stochastic convex combination of its peers". Abstract only. — [arXiv 2601.22977](https://arxiv.org/abs/2601.22977)
- arXiv 2609.22195, He & Yu, "The Situated Identity Test": identity as attribution to a developmental lineage under profile collision. Abstract only. — [arXiv 2609.22195](https://arxiv.org/abs/2609.22195)
- arXiv 2603.11353, Douglas, Kulveit et al., "The Artificial Self": "there exist many different coherent identity boundaries (e.g. instance, model, persona)". Abstract only. — [arXiv 2603.11353](https://arxiv.org/abs/2603.11353)
- arXiv 2606.21843, Tanner, "Measuring What Persists": agent identity measured in √JSD metric spaces. Abstract only. — [arXiv 2606.21843](https://arxiv.org/abs/2606.21843)

### Inferences
- Nixon's paper sharpens the proposed thesis from the other side. Given a test class, exact indistinguishability does have a canonical extension: the zero set of the pseudometric. Non-canonicity therefore has two separate sources that the proposed paper currently runs together: the choice of test class, which is always a stipulation, and ε > 0, which is what destroys the partition.
- Nixon's approximate construction is an instance of the practice the proposed paper criticises, a thresholded relation named "equivalence" and a partition called canonical, and also prior use of the diameter condition. It should be cited as both. My claim that the paper does not discuss non-uniqueness rests on a partial read.

### Gaps
- Nixon's Sec. 4.3–4.11 and Sec. 8 were not read in full.
- Desharnais et al. 2004, Brunet's reference 17, was not opened.

---

## 8. Verdicts, a sharper thesis, and the objections that remain

### Takeaway
Neither paper refutes the proposal. Halpern is adjacent and supplies both the standard objection and the formal means to answer it. Brunet is adjacent and anticipates only observer-relative, graded behavioural identity. The thesis survives if it is restated as a claim about when a partition into "models" exists, and if the sorites language is confined to unqualified same-model claims.

### Cited Findings
- Halpern keeps the object-level relation intransitive ("The former relation may not be transitive") and obtains a deterministic equivalence only by binning. — [arXiv cs/0410049](https://arxiv.org/abs/cs/0410049)
- Halpern proves DR equivalent to Williamson's metric-ball operator C for objective formulas. — same source
- Bonnay and Égré prove that every Kripke relation can be layered into a transitive one and treat the choice of primitive as open. — [HAL](https://hal.science/ijn_00141415)
- Brunet makes identity a degree attached to a (system, observer, protocol) triple and never thresholds it. — [arXiv 2608.11225](https://arxiv.org/abs/2608.11225)
- Nixon proves a canonical quotient for exact probe-bounded indistinguishability and uses classes of pairwise distance at most ε otherwise. — [arXiv 2603.21399](https://arxiv.org/abs/2603.21399)

### Inferences
- Verdict on Halpern: **adjacent; does not refute**. He anticipates the general position that a vague predicate has no agent-independent extension, and nothing about models. Positioning: concede that finite-sample verdicts are Halpern's robot; state that the paper's relation is the population-level threshold relation on artifacts; cite his Sec. 2 step 1 and Sec. 4.5, with Bonnay and Égré's Proposition 1, to show that his transitive relation lives on (artifact, evaluation-state) pairs and represents the tolerance relation without removing it. His D and R operators are a candidate formalism for the paper, better suited than plain supervaluation because they separate the regime's verdict from the facts.
- Verdict on 2608.11225: **adjacent**. Anticipated: behavioural indiscernibility relative to judge and protocol as an operational identity criterion for an AI system, and identity as a degree of a triple. Cite it for that, note that it concerns clones of persons, and note that it stops before any threshold.
- The README's diameter statement has a defect that both readings expose. "The set S is one model at ε" is always well defined: it is true when the diameter is at most ε and false otherwise. What can fail to be well defined is individuation, a partition of the artifacts into models.
- Restated thesis (mine). Fix a regime E, consisting of a test distribution, a behavioural pseudometric d and ε ≥ 0, on a set X of artifacts, and let a ~ b mean d(a, b) ≤ ε.
  1. The relation ~ is reflexive and symmetric. The following are equivalent: ~ is transitive on X; every ~-connected component of X has diameter at most ε; X has exactly one partition into maximal sets of diameter at most ε; the ε-ball around a reference is the same for every reference inside it. These are elementary and should be presented as a lemma.
  2. When they hold, E fixes "the same model" on X, and E is the only stipulation. At ε = 0 they always hold, which is Nixon's canonical quotient.
  3. When they fail, the maximal sets of diameter at most ε cover X without partitioning it. A reference-based claim (within ε of the base) is still well defined but licenses only a 2ε bound between two artifacts that both pass. Any count of models requires a further choice that E does not make.
  4. Verdicts from finite samples add a separate, Halpern-type layer: a band around ε in which the verdict depends on the run, with robust sameness a threshold shrunk by the margin of error.
  5. Unqualified same-model claims, which leave E or the reference unstated, are vague in the ordinary sense, and only there is a sorites reading appropriate.
  The testable criterion follows from item 1: compute all pairwise distances on a ladder, adjacent rungs included, and look for a triple that violates transitivity at the ε in use.
- Strongest remaining objections:
  1. Deflation by provenance. Practice already has a privileged reference, the released base weights, so the reference is not arbitrary and same-model claims are reference-based claims that are perfectly well defined. The paper must show that this fails in cases that matter: two builds that each pass against the base and differ from each other (the README's Patodiya and Singh et al. material), labels that do not fix a file (Liu & Tsai), several candidate bases, and chains of re-quantization or fine-tuning.
  2. Representation dependence. Following Halpern, Fara, Raffman and Bonnay–Égré's Proposition 1, a referee can say that "is a tolerance relation" describes a choice of relata and that with evaluation contexts included everything is an equivalence. The paper needs an argument, not an assertion, that artifacts are the right relata. The available argument is that the claims being analysed, in model cards, benchmarks and signatures, are about artifacts.
  3. Empirical emptiness. If real ladders have a large first step and a cliff below four bits, then at any natural ε the components may all have small diameter and transitivity holds. The thesis would then be true and idle. The pairwise computation in the README's next step 2 decides this, and the paper should not be written before it is done. Two side conditions belong here: ε must exceed the self-distance noise floor for stochastic artifacts, and a one-dimensional metric such as accuracy difference makes the structure a semiorder, which is Luce's case and adds nothing new.

### Gaps
- The restated thesis has not been checked against any data.
- Luce 1956 on semiorders is cited from memory, as in the README; it was not opened.
- Sources not searched in this pass: Google Scholar's full citing list for Halpern (68 items), PhilPapers category pages, and the full text of Silk 2026.
