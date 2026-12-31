# Claims and Proof Status

This ledger prevents architectural motivation from being confused with evidence of performance.

## A. Task and data claims

| ID | Claim | Status | Evidence / required check |
|---|---|---|---|
| D1 | BFS decides directed reachability in a finite unweighted graph. | PROVED | See graph-task-and-oracle.md. |
| D2 | BFS runs in O(V+E) with adjacency lists. | PROVED | Each vertex is enqueued at most once; each outgoing edge is examined once. |
| D3 | A positive can have a specified shortest-path length p. | PROVED, conditional | Construct a simple path of p edges and accept only if BFS distance is exactly p after adding distractors. Requires p+1 distinct active nodes. |
| D4 | Directed two-edge swaps preserve each node's in-degree and out-degree. | PROVED, for valid swaps | See degree-preserving-negatives.md. |
| D5 | A rewired graph is unreachable. | TEST REQUIRED per sample | Degree preservation alone does not imply unreachability; run BFS after rewiring. |
| D6 | Random node relabeling preserves reachability and shortest-path length. | PROVED | A vertex bijection maps paths to paths of equal length. |
| D7 | The generator avoids shortcut labels. | TEST REQUIRED | Audit metadata-only classifiers, split leakage, and adversarial holdouts. |

## B. Representation claims

| ID | Claim | Status | Evidence / required check |
|---|---|---|---|
| R1 | Adjacency rows plus source/target markers determine the query. | PROVED | Rows encode all directed edges; markers identify source and target. |
| R2 | A fixed 32-slot tensor tests active graph-size generalization within a fixed maximum shape. | PROVED by setup | It is not arbitrary context-length extrapolation. |
| R3 | Consistent node relabeling preserves the target label. | PROVED | See representation-and-models.md. |
| R4 | The neural model is permutation-equivariant/invariant. | OPEN, architecture-dependent | Requires no node-position embeddings, consistent masks, and invariant graph readout. Verify numerically. |
| R5 | An outgoing adjacency row preserves edge direction. | PROVED | Row i stores edges i→j; unit-test asymmetric examples. |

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
