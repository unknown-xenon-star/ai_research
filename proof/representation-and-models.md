# Representation, Symmetry, and Model Comparison

## 1. Graph encoding

Use a 32-slot node set with:
- directed adjacency relation A[i,j], where A[i,j]=1 means i→j;
- per-node source, target, and active flags;
- an explicit active-node mask.

The serialized K2D1 representation retains the 67-value row/identity/flag encoding for compatibility, while the neural model input path exposes adjacency as a pairwise relation and node flags separately. Do not feed one-hot slot identity or flattened adjacency coordinates through a position-specific dense projection. The model encoder must process node and edge information with shared/equivariant operations. Inactive nodes must be masked consistently.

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


## 9. Cycle 004: multi-round message-passing encoder

Commit d0e553efd61ffc96c82b8e68244993846acf38d6 replaces the single message-passing round with enc_hops rounds (default 4). Let F contain source/target/active flags and A[i,j] indicate i→j:

u = SiLU(b_f + F W_f), h^(0)=u

a^(r)=A h^(r), h^(r+1)=SiLU(b_h^(r)+h^(r)W_s^(r)+a^(r)W_n^(r)).

Under node permutation P, A'=PAPᵀ and F'=PF. If h'^(r)=P h^(r), then A'h'^(r)=P A h^(r); shared node-wise linear maps and pointwise SiLU preserve the permutation. By induction each layer and final H are equivariant, assuming flags and masks are permuted consistently and no position-dependent operation is introduced. Graph-level invariance additionally depends on downstream masks and invariant readout.

Sarvam reports that one round made the 16 deterministic examples nearly indistinguishable (initial logit spread 0.009; pooled-latent standard deviation 0.027), with gradient norm decaying 1.05 → 0.045 → 0.003. Reported 80-step best-loss sweep: 0.693/0.54/0.34/0.20 for 1/2/4/8 rounds. These are implementer-supplied NumPy diagnostics. User-run Rust with four rounds measured BCE 0.6969 → 0.3392 and passed the unchanged threshold.

Post-pull symmetry/gradient evidence: encoder equivariance 0.00e0; CLN-0/Looped logit differences 7.45e-8/4.47e-8; CLN-0/Looped finite-difference worst differences 5.77e-6/1.10e-4. K2 data 11/11 and K2 model 7/7 passed. This is finite implementation evidence, not exhaustive property testing. The deeper shared encoder adds input-side capacity to both models; final comparison still requires explicit FLOP accounting and matching. No OOD result follows from these tests.


## 10. Cycle 004 multi-round encoder evidence

The four-round encoder in FFHQ commit `d0e553efd61ffc96c82b8e68244993846acf38d6` applies the same permutation-equivariant message-passing form at each round, with round-specific weights. If adjacency and flags are consistently permuted, each aggregation transforms as (A'H' = P A H); shared node-wise affine maps and pointwise SiLU preserve equivariance by induction. The user's post-pull Rust tests measured encoder equivariance 0.00e0 and graph-level logit differences 7.45e-8 (CLN-0) and 4.47e-8 (Looped). These finite tests agree with the algebraic argument but do not exhaustively cover all masks, graphs or execution paths.

The four-round encoder also restored the CLN-0 tiny-batch fit (0.6969 → 0.3392 best in 80 steps). The additional encoder depth is shared by CLN-0 and Looped; it adds input-side capacity and must be included in future FLOP accounting. Looped tiny-batch fit remains unverified.

## 11. Cycle 005 — recurrent baseline learnability

The Looped Transformer now passes a deterministic tiny-batch fit test on the same 16-example TRAIN batch recipe as CLN-0. User-run Rust measured BCE 0.7036 → best 0.1035 (final 0.1238) over 80 steps; CLN-0 measured 0.6969 → best 0.3392 (final 0.3429). Both pass the same best < 0.85 × initial criterion. This establishes only local tiny-batch optimization sanity. It does not compare generalization, and the differing loss values do not imply Looped is the better architecture.

Both use the same four-hop equivariant graph encoder. Future matched-compute accounting must include this shared encoder and all model-specific recurrence/attention costs. The non-recurrent Deep Transformer baseline remains necessary.

## 12. Cycle 006 — Deep Transformer baseline

FFHQ commit `f98b1597ba56627e2d10a3e9a4cd6e703c1c5255` adds `Deep`, a full-sequence non-recurrent stack. Its graph input is the same `GraphInput` contract (node flags, directed adjacency and active mask) and the same four-hop equivariant encoder used by CLN-0 and Looped. Each block has its own attention, normalization and MLP parameters; there is no weight sharing across depth. The stack uses masked self-attention and an active-slot masked-mean graph readout.

At slots=32, d=32, heads=4, layers=4, d_ff=64, enc_hops=4, the reported parameter count is 42,145. User-run Rust tests measured Deep permutation logit difference 0.00e0, encoder equivariance difference 0.00e0, and finite-difference worst absolute error 1.55e-5. Its 80-step tiny-batch BCE was 0.6925 → 0.0090. The targeted K2 data/model suites passed 11/11 and 12/12.

These are finite implementation checks, not a proof over all inputs and not OOD evidence. The model's operation count has not been implemented; parameter count does not establish compute parity. The next gate must count the full encoder and model forward paths for all three families under one explicit MAC/FLOP convention.
