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
| R4 | The implemented neural models are permutation-equivariant/invariant. | IMPLEMENTATION-TESTED, LIMITED; general guarantee OPEN | User-run Cycle 003 tests on one deterministic nontrivial permutation: encoder worst difference 0.00e0; CLN-0 logit difference 0.00e0; Looped Transformer difference 5.96e-8. These tests support the tested input/model path only. The actual encoder equations and broader permutation/property coverage have not yet been independently reviewed; do not mark the general architectural claim PROVED. |
| R6 | The revised equivariant encoder preserves CLN-0 learnability on the deterministic tiny batch. | FAILED TEST / OPEN ROOT CAUSE | User-run Cycle 003 test: CLN-0 BCE 0.7137 to best 0.6930 after 80 steps; existing overfit assertion failed. Cycle 004 investigates the cause. This is an optimization/fit regression, not OOD evidence. |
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


## F. Cycle 003 implementation evidence (2026-12-31)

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
