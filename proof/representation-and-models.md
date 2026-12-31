# Representation, Symmetry, and Model Comparison

## 1. Graph encoding

Use one token per node. Each token contains:
- the node's outgoing adjacency row;
- source indicator;
- target indicator;
- active-node indicator.

Pad to 32 node slots and mask inactive slots. Row i stores whether directed edge i→j exists at each column j. Source and target markers are permuted with the graph.

This fully specifies the query graph: adjacency rows encode E, and markers identify s and t. A fixed 32-slot tensor tests active-node-count generalization within that maximum shape, not arbitrary context-length extrapolation.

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

**Test required:** permute node IDs, regenerate each encoding, and compare logits for all models within numerical tolerance. Absolute node-position embeddings or incorrect adjacency-column permutation can break the property.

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
