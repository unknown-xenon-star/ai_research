# Representation, Symmetry, and Model Comparison

## 1. Graph encoding

Use a 32-slot node set with:
- directed adjacency relation A[i,j], where A[i,j]=1 means i→j;
- per-node source, target, and active flags;
- an explicit active-node mask.

The serialized K2D1 representation may retain the 67-value row/identity/flag encoding for compatibility, but the Cycle 003 model input path is intended to expose adjacency as a pairwise relation and node flags separately. Do not feed one-hot slot identity or flattened adjacency coordinates through a position-specific dense projection. The model encoder must process node and edge information with shared/equivariant operations. Inactive nodes must be masked consistently.

A fixed 32-slot tensor tests active-node-count generalization within that maximum shape, not arbitrary context-length extrapolation.

## 2. Node relabeling invariance

Let π:V→V be a bijection. Define E'={(π(u),π(v)) : (u,v)∈E}, s'=π(s), t'=π(t).

A path s=v0,...,vp=t maps to π(s)=π(v0),...,π(t)=π(vp), and every mapped consecutive pair is in E'. The inverse bijection maps paths back. Therefore reachability and shortest-path length are unchanged, while node degrees are permuted with their vertices.

## 3. Neural permutation equivariance condition

A node-wise model is permutation-equivariant if consistently permuting node tokens and all node-indexed features permutes node-wise outputs in the same way. A graph/query-level prediction should be permutation-invariant.

Sufficient conditions for standard self-attention blocks include:
- shared token-wise projections and MLPs;
- no fixed node-position embeddings;
- consistent permutation of every node-indexed feature;
- attention masks permuted consistently;
- invariant graph-level readout, or a query-conditioned readout whose markers are permuted with nodes.

For CLN-0, learned latent queries are not node-indexed and remain fixed under relabeling. Cross-attention over a permuted input set is invariant to the order of the key/value set. Any node-wise outputs must still be permuted consistently.

**Implementation evidence (user-run, 2026-12-31):** Cycle 003 reports an encoder equivariance difference of 0.00e0, CLN-0 logit difference of 0.00e0, and Looped Transformer logit difference of 5.96e-8 for the tested deterministic permutation. The data tests passed 11/11. This is finite test evidence, not a proof over all permutations, graphs, masks, or parameter values. The encoder's full equations and implementation still require code review and broader property-based coverage.

**Unresolved regression:** the same run failed CLN-0 tiny-batch overfit (BCE 0.7137 to best 0.6930 after 80 steps). The symmetry result therefore does not establish a usable/learnable implementation. See Cycle 004.

## 4. Why these three models?

### Deep Transformer
A conventional full-sequence Transformer is the non-recurrent depth baseline. It tests whether ordinary stacked sequence processing can solve the task with the same input information.

### Looped Transformer
A shared Transformer block repeatedly updates all node-token states. This controls for recurrence without compressing the recurrent state to K latent slots. Universal Transformer is a direct precedent for recurrent self-attentive processing with shared transformations.

### CLN-0
A latent array is initialized by attending to encoded input. A shared update block recurrently updates latent state while cross-attending to input representations. Perceiver is a precedent for asymmetric attention and iterative latent bottleneck processing.

These are architecture precedents, not proof that CLN-0 is superior.

## 5. Fair comparison requirements

All models share:
- exactly the same train/validation/test examples and labels;
- the same node encoding and active-node mask;
- the same augmentation and relabeling policy;
- the same target and loss;
- the same tuning budget and validation-only model selection;
- the predeclared inference-FLOP budget.

Report parameters, training compute, inference FLOPs/example, peak memory, and latency separately. FLOP matching does not guarantee latency matching. Also plot accuracy versus inference FLOPs.

Do not artificially cripple the deep Transformer or add a latent bottleneck to the full-sequence baseline. State architecture details and hyperparameters.

## 6. Gradient correctness

Use full backpropagation through all T recurrent updates initially. The encoder receives gradients through latent initialization, every recurrent cross-attention read from H, and any direct decoder connection to H.

Verify autograd against finite differences on a tiny deterministic model. Test shared recurrent parameter gradients too. Activation checkpointing is acceptable only if it preserves the same mathematical gradients.

## 7. Effective recurrence

Nominal T does not prove all T cycles contribute. During diagnostics save intermediate predictions and latent states. Report prediction accuracy by cycle, latent-state change by cycle, whether later cycles change the decision, and effective depth under a predeclared convergence criterion. Do not use final test diagnostics to select the winner.


## 8. Cycle 003 evidence and limitations

The Cycle 003 numerical checks support permutation symmetry for the tested deterministic case. They do not replace an algebraic proof of the actual encoder and downstream masking/readout operations. In particular, the model-level result is limited to the tested permutation and sample.

The failed CLN-0 tiny-batch overfit check is a separate acceptance blocker. Finite-difference agreement establishes local derivative consistency at sampled parameters, not useful gradient magnitude or successful optimization. Investigate gradient norms, update norms, masks, representation scale and optimizer integration before interpreting any training/generalization result.
