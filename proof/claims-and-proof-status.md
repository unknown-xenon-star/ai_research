# Claims and Proof Status

This ledger separates mathematical guarantees from implementation checks and empirical hypotheses.

## A. Task and data claims

| ID | Claim | Status | Evidence / required check |
|---|---|---|---|
| D1 | BFS decides directed reachability in a finite unweighted graph. | PROVED; implementation added | Correctness argument in graph-task-and-oracle.md; unit tests in tests/test_graph.py. |
| D2 | BFS runs in O(V+E) with adjacency lists. | PROVED | Each vertex is enqueued at most once; each outgoing edge is examined once. The current reference implementation uses an adjacency matrix, so its scan cost is O(V^2); do not claim O(V+E) for that implementation. |
| D3 | A positive can have specified shortest-path length p. | PROVED, conditional | Plant a simple path of p edges and accept only if BFS distance remains exactly p after distractors. Requires p+1 distinct active nodes. |
| D4 | Directed two-edge swaps preserve every node's in-degree and out-degree. | PROVED, for valid swaps | See degree-preserving-negatives.md. |
| D5 | A rewired graph is unreachable. | TEST REQUIRED per sample | Degree preservation does not imply unreachability; run BFS after rewiring. |
| D6 | Consistent node relabeling preserves reachability and shortest-path length. | PROVED | A vertex bijection maps paths to paths of equal length. |
| D7 | The generator avoids shortcut labels. | TEST REQUIRED | Audit metadata-only classifiers, neighbourhood-size baselines, split leakage, and adversarial holdouts. |

## B. Representation claims

| ID | Claim | Status | Evidence / required check |
|---|---|---|---|
| R1 | Adjacency rows plus source/target markers, without row identity, determine the query from an unordered token collection. | FALSE | Counterexample: rows for 0->1,1->3 and 0->1,2->3 can produce the same token multiset while labels differ. |
| R1a | Adjacency rows plus explicit node identity and source/target markers determine the graph query. | PROVED by construction | Each token includes a one-hot slot identity; adjacency columns refer to those same slot identities. Verify with counterexample and round-trip/property tests. |
| R2 | A fixed 32-slot tensor tests active graph-size generalization within a fixed maximum shape. | PROVED by setup | This is not arbitrary context-length extrapolation. |
| R3 | Consistent node relabeling preserves the target label. | PROVED | See representation-and-models.md. |
| R4 | The implemented neural models are permutation-equivariant/invariant. | IMPLEMENTATION-TESTED, LIMITED; general guarantee OPEN | Cycle 004 user-run tests: encoder equivariance 0.00e0; CLN-0 logit difference 7.45e-8; Looped difference 4.47e-8. The commit diff shows shared node-wise transforms and directed-neighbour sums, equivariant by construction. Finite tests and equation review do not establish correctness for all inputs, masks or execution paths. |
| R6 | The revised equivariant encoder preserves CLN-0 learnability on the deterministic tiny batch. | IMPLEMENTATION-TESTED, LIMITED | Cycle 004 post-pull Rust test passes the unchanged assertion: BCE 0.6969 to best 0.3392 (last 0.3429) over 80 steps. Sarvam's NumPy diagnostics attribute the prior failure to insufficient one-hop representation diversity and report logit spread 0.009, gradient norm decay 1.05 → 0.045 → 0.003, and hop-sweep best losses 0.693/0.54/0.34/0.20 for 1/2/4/8 rounds. Diagnosis is implementer-reported; user-run Rust confirms the acceptance test. This is not OOD evidence. |
| R7 | The Looped Transformer can fit the same deterministic tiny batch with the Cycle 004 shared encoder. | IMPLEMENTATION-TESTED, LIMITED | Cycle 005 user-run Rust test on commit 6b0c5d9: BCE 0.7036 → best 0.1035 (final 0.1238) in 80 steps; unchanged best < 0.85 × initial assertion passed. Same deterministic 16-example batch, slot-map seed 11, model seed 7, enc_hops=4 and optimizer criterion as CLN-0. This is a tiny-batch sanity check, not full-distribution or OOD learnability evidence. |
| R5 | An outgoing adjacency row preserves edge direction. | PROVED | Row i stores edges i->j; unit-test asymmetric examples. |

## C. Architecture and literature claims

| ID | Claim | Status | Evidence |
|---|---|---|---|
| A1 | Shared recurrent full-sequence Transformer computation is established. | LITERATURE | Universal Transformer (Dehghani et al., 2018). |
| A2 | Iterative latent bottleneck processing with asymmetric attention is established. | LITERATURE | Perceiver (Jaegle et al., 2021). |
| A3 | These works prove CLN-0 will win on reachability. | FALSE | They do not prove this specific architecture/task comparison. |
| A4 | CLN-0 has fewer recurrent state slots than input tokens when K<L. | PROVED by dimensions | This does not guarantee lower total FLOPs or latency. |
| A5 | Latent recurrence improves OOD reachability at equal inference FLOPs. | TEST REQUIRED | This is the primary hypothesis. |
| A6 | A particular neural recurrence depth suffices for a path length. | OPEN | Do not equate graph path length with neural update count without evidence. |

## D. Evaluation claims

| ID | Claim | Status | Required check |
|---|---|---|---|
| E1 | Three models isolate latent recurrence from full-sequence recurrence. | PARTIALLY SUPPORTED | Useful controlled contrast, but model families differ. Match inputs, data, tuning budget, and FLOPs. |
| E2 | Equal inference FLOPs imply equal latency. | FALSE | Kernel efficiency, memory traffic, and launch overhead differ. |
| E3 | One seed estimates model performance adequately. | NOT ACCEPTED | Use at least five independent training seeds initially. |
| E4 | Example-only bootstrap captures all uncertainty. | FALSE | It ignores training-seed variability. |
| E5 | A positive result generalizes beyond tested distributions. | NOT ESTABLISHED | Restrict conclusions to tested graph distributions and sizes. |

## E. Provisional success criterion

- At least five independent training seeds per architecture/configuration.
- Same held-out examples for every model.
- Primary inference-FLOP budget matched within a predeclared tolerance (initial target: 2%).
- Mean paired accuracy improvement of at least 5 percentage points for CLN-0 over each neural baseline.
- A 95% interval for each paired improvement entirely above zero.
- Generator, oracle, leakage, and shortcut checks pass.

This is a proposed decision rule, not a result. Freeze it before final test access and report raw outcomes, including negative results.


## F. Cycle 003 implementation evidence (2026-12-31; superseded for acceptance by Cycle 004)

The user's release-mode run provides the following implementation evidence for the current Cycle 003 candidate:

- K2 data integration: 11/11 tests passed.
- Encoder permutation-equivariance test: worst absolute difference 0.00e0.
- CLN-0 permutation test: logits 0.430693 and 0.430693; difference 0.00e0.
- Looped Transformer permutation test: logits 0.306941 and 0.306942; difference 5.96e-8.
- CLN-0 finite-difference check: worst absolute difference 8.14e-6.
- Looped Transformer finite-difference check: worst absolute difference 9.89e-5.
- CLN-0 tiny-batch overfit test failed: loss 0.7137 to best 0.6930 after 80 steps.
- Full suite: 12/12 library unit tests and 1/1 attention test passed; eight benchmark tests were ignored. The known BPE round-trip test still failed with vocabulary size 272 rather than expected 300.

Interpretation: symmetry checks and sampled gradient checks pass, but Cycle 003 is not accepted because the overfit regression remains unresolved. One numerical permutation test is not a proof for all permutations or all inputs. BPE is tracked separately and is not attributed to Cycle 003 without causal evidence.


## G. Cycle 004 implementation evidence (2026-12-31)

Implementation commit: [d0e553efd61ffc96c82b8e68244993846acf38d6](https://github.com/alphamax7/ffhq-diffusion-rs/commit/d0e553efd61ffc96c82b8e68244993846acf38d6). The shared encoder now uses configurable multi-round message passing (default enc_hops=4), with per-round self, neighbour and bias weights; CLN-0 and Looped Transformer use the same encoder semantics.

Post-pull user-run release tests: K2 data 11/11; K2 model 7/7; encoder equivariance 0.00e0; CLN-0 permutation difference 7.45e-8; Looped difference 4.47e-8; Looped finite-difference worst difference 1.10e-4; CLN-0 finite-difference worst difference 5.77e-6; all passed. CLN-0 tiny-batch BCE 0.6969 → best 0.3392 (last 0.3429) after 80 steps; unchanged assertion passed. Full suite: library 12/12 and attention 1/1 passed; eight benchmarks ignored. BPE remains 1/2, with vocabulary 272 rather than expected 300.

The uploaded log includes a pre-pull failing run (0.7137 → 0.6930). It is Cycle 003 evidence and is superseded for Cycle 004 by the post-pull run after git pull advanced 20fc519 → d0e553e. Sarvam's NumPy diagnostic measurements are implementer-reported, not independently reproduced Rust traces. Cycle 004 meets its implementation gate; no pilot, OOD evaluation, five-seed result, matched-FLOP comparison or architectural advantage has been demonstrated. R4 remains limited implementation evidence, not a universal proof.


## H. Cycle 004 acceptance and remaining implementation gate

Cycle 004 (FFHQ commit `d0e553efd61ffc96c82b8e68244993846acf38d6`) passes its stated implementation gate on the user's Rust environment. The post-pull narrow suite passed K2 data 11/11 and K2 model 7/7. CLN-0's unchanged tiny-batch test passed at BCE 0.6969 → 0.3392 (best; last 0.3429) over 80 steps. Encoder equivariance and both model invariance checks passed; both finite-difference checks passed.

The full suite remains partially failing: library 12/12 and attention 1/1 passed, eight benchmark tests were ignored, and BPE round-trip failed with vocabulary 272 versus expected 300. Keep BPE separate from the K2 acceptance gate.

**Next:** Looped Transformer tiny-batch learnability is unverified. Cycle 005 adds an equivalent baseline-fit gate before any pilot or OOD training. No architectural advantage or OOD claim is supported.

## I. Cycle 005 implementation evidence (2026-12-31)

FFHQ commit [6b0c5d92ccc242f53681d558f601946023124b7a](https://github.com/alphamax7/ffhq-diffusion-rs/commit/6b0c5d92ccc242f53681d558f601946023124b7a) adds the Looped Transformer tiny-batch fit test. User-run post-pull release tests: K2 data 11/11; K2 model 8/8. CLN-0 BCE 0.6969 → best 0.3392 (final 0.3429); Looped BCE 0.7036 → best 0.1035 (final 0.1238), each in 80 steps and each passing the unchanged best < 0.85 × initial criterion. Both models use the shared four-hop encoder and same deterministic batch recipe. Encoder equivariance and both model permutation checks passed; both finite-difference checks passed.

The full suite has library 12/12 and attention 1/1 passed; eight benchmark tests ignored. BPE round-trip remains failed (272 actual vocabulary entries versus 300 expected), separate from K2 acceptance. Cycle 005 is accepted for the tiny-batch gate. This does not establish full training convergence, OOD performance, or model superiority. The Deep Transformer baseline remains to be implemented before the three-way pilot.

## Cycle 006 status — Deep baseline implementation

**R8 — The non-recurrent Deep Transformer baseline is implemented and passes the current K2 implementation checks. Status: IMPLEMENTATION-TESTED, LIMITED.**

Evidence: FFHQ commit `f98b1597ba56627e2d10a3e9a4cd6e703c1c5255`; user-run Rust tests show K2 data 11/11 and K2 model 12/12 passing. The Deep model has independent parameters per block, passes the tested permutation-invariance/equivariance and finite-difference checks, and its deterministic tiny-batch BCE falls from 0.6925 to 0.0090 in 80 steps. The full suite still has the separate known BPE 272-versus-300 vocabulary failure.

This supports implementation correctness only for the tested cases. It does not establish full training-distribution fit, OOD generalization, matched compute, or comparative advantage. The Deep model's reported 42,145 parameters are not a FLOP match. A validated three-model inference-cost counter and configuration selection remain prerequisites for the pilot.

## Cycle 007 status — inference cost accounting

**R9 — All three models have a tested analytical cost estimator and a deterministic matched-cost candidate. Status: IMPLEMENTATION-TESTED, CONDITIONAL.** User-run K2 cost tests pass 7/7 and the selected triple reports 755,216 MACs/example for each model.

The current primary encoder term is a dense upper bound, not exact executed work: the forward encoder skips absent adjacency edges and skips zero-valued flag entries. Therefore the reported total is a dense-equivalent estimate. The selected configurations share the same encoder dimensions, so architecture-specific cost matching is informative, but the absolute total must not be called exact executed inference FLOPs until graph-dependent encoder work and assumptions are reported correctly. Search bounds and candidate enumeration reporting also need correction. No pilot/OOD claim is supported.


## J. Cycle 010 — current evidence does not test the hypothesis

**R10 — The K2 implementation has a passing targeted test report, but the experiment has no model-performance evidence. Status: IMPLEMENTATION-TESTED, REVISION-UNBOUND; EMPIRICAL HYPOTHESIS OPEN.**

The pasted Windows output reports 70/70 targeted tests passing. It reports zero BFS/regeneration mismatches, zero cross-split duplicate reports, and 50% degree-statistics baseline accuracy on all six primary splits. It also reports within-split relabelled duplicates (3 in train; additional duplicate reports in three adversarial slices), without candidate-level records in the pasted log.

The statistics tool reports empty seed lists for CLN-0, Looped, and Deep and `NOT SUPPORTED` due to zero shared seeds. Thus no model accuracy, paired difference, interval, or architecture comparison exists. The test binary build time predates latest FFHQ main `0d2ede618c04522b7a46330644c96a971f3e7a48`, so the tests do not validate that latest revision.

This evidence supports neither a positive nor a negative architectural conclusion. It is not Outcome A. A final Outcome B requires documenting why the remaining integrity/revision blockers cannot be resolved within Cycle 010. No Cycle 011 is planned.
