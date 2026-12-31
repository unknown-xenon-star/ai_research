# MicroMind — Research Findings and Experimental Protocol

**Document:** MICROMIND-EXP-001  
**Status:** Proposed protocol; no empirical results have been produced yet  
**Research area:** Recurrent latent computation for algorithmic reasoning

## 1. Executive summary

MicroMind is being narrowed from a broad “small but intelligent AI” concept into a falsifiable architecture experiment. The first study will test whether recurrent computation over a compact latent state can improve out-of-distribution (OOD) graph reachability relative to recurrent computation over a full token/graph representation, when inference compute is controlled.

The current architecture, **CLN-0 (Cognitive Loop Network, version 0)**, is a shared-weight recurrent latent-state model. It is not claimed to be a fundamentally new architecture: it combines familiar latent bottleneck and recurrent-computation ideas. The contribution, if any, must come from a carefully controlled empirical result.

**Research question**

> Does recurrent latent-state computation improve OOD graph reachability compared with recurrent full-sequence computation at matched inference FLOPs?

A positive result on this experiment would support a claim about the tested graph-reachability distributions only. It would not establish general reasoning ability or broad intelligence.

## 2. Hypothesis

A compact recurrent latent-state network may solve some multi-step graph-reasoning tasks more accurately than:
1. a conventional deep Transformer operating on the full input representation; and
2. a Transformer block repeatedly applied to the full input representation,

when the models are compared under a predeclared, matched inference-FLOP budget.

The hypothesis is empirical. It must be rejected or narrowed if CLN-0 does not outperform the baselines under the frozen evaluation protocol.

## 3. CLN-0 architecture

### 3.1 Components

1. Input embedding and encoder produce an input representation.
2. Learned latent queries initialize a compact latent state.
3. A shared recurrent update block is applied for (T) cycles.
4. A binary output head predicts whether the target node is reachable from the source.

The initial experiment deliberately excludes external memory, a separate planner, a verifier, learned routing, tool use, and general language modeling. These additions would make it harder to attribute any measured effect to latent recurrence.

### 3.2 Tensor definitions

Let:

- (B): batch size
- (L): input sequence length
- (K): number of latent slots
- (d): hidden dimension
- (T): number of recurrent cycles

Input and latent tensors:

[
X \in \mathbb{R}^{B\times L\times d},\qquad
H \in \mathbb{R}^{B\times L\times d},\qquad
S_t \in \mathbb{R}^{B\times K\times d}.
]

Let (E_S\in\mathbb{R}^{1\times K\times d}) be learned latent queries. The initial state is:

[
S_0=E_S+\operatorname{CrossAttn}(E_S,H,H).
]

The shared recurrent update is:

[
A_t=\operatorname{CrossAttn}(\operatorname{LN}(S_t),H,H),
]
[
U_t=S_t+A_t,
]
[
V_t=U_t+\operatorname{SelfAttn}(\operatorname{LN}(U_t)),
]
[
S_{t+1}=V_t+\operatorname{MLP}(\operatorname{LN}(V_t)).
]

The same parameters are reused at every cycle. The prediction is:

[
\hat{Y}=\operatorname{Decoder}(S_T,H).
]

For the first task, use a binary classification head and binary cross-entropy (or an equivalent two-class cross-entropy formulation). Avoid generating answer text: it adds decoding and tokenization confounds without helping the reachability question.

### 3.3 Training gradients

Use full backpropagation through the unrolled recurrent computation initially. Do not truncate gradients in the primary experiment. Activation checkpointing may be used to reduce memory, provided it does not change the mathematical computation.

For:

[
H=E_\phi(X),\quad S_0=g_\phi(H),\quad
S_{t+1}=f_\theta(S_t,H),\quad
\mathcal{L}=\ell_\psi(S_T,H,Y),
]

the encoder gradient must include every recurrent path through (H), the initial-state path, and any direct decoder path:

[
\frac{d\mathcal{L}}{d\phi}
=
\lambda_0\frac{\partial S_0}{\partial\phi}
+
\sum_{t=0}^{T-1}
\lambda_{t+1}
\frac{\partial f_\theta(S_t,H)}{\partial H}
\frac{\partial H}{\partial\phi}
+
\left.\frac{\partial\mathcal{L}}{\partial\phi}\right|_{\mathrm{direct}},
]

where (\lambda_{t+1}=\partial\mathcal{L}/\partial S_{t+1}). The direct term includes paths such as decoder access to (H). Autograd should implement this unrolled graph; validate it with a small numerical gradient check.

## 4. Primary task: directed graph reachability

Given a directed graph (G=(V,E)), source node (s), and target node (v), predict:

[
y=\begin{cases}
1 & \text{if a directed path from }s\text{ to }v\text{ exists},\\
0 & \text{otherwise}.
\end{cases}
]

### 4.1 Dataset design

The generator must create controlled positive and negative examples. Random graphs alone are insufficient because they can contain unexpectedly short paths or trivial labels.

Positive examples should include:
- controlled shortest-path lengths, with candidate buckets such as 2, 4, 8, 12, 16, and 20 where graph size permits;
- distractor edges and branches;
- varied source and target degree;
- varied graph density and topology.

Negative examples should be hard negatives:
- match positive examples on node count, edge count/density, source out-degree, target in-degree, and relevant degree statistics as closely as practical;
- reject trivial cases where the source has zero out-degree or the target has zero in-degree, unless such cases are deliberately included as a separately reported easy subset;
- include adversarial structures that create plausible but invalid near-paths.

For simple shortest paths, path length cannot exceed (|V|-1). The generator must enforce this and document infeasible combinations rather than silently changing requested path lengths.

### 4.2 Proposed splits

Initial size split:

- Training: 8–16 nodes
- Validation: 17–23 nodes
- Test: 24–32 nodes

This is a proposed OOD size-generalization split, not a claim that size is the only extrapolation axis. Path-length extrapolation should be reported separately from graph-size extrapolation. If a path-length bucket cannot be generated at a given size, do not fabricate or relabel it.

Use fresh random graph instances across splits, balance reachable/unreachable labels, and prevent graph-instance leakage. Deduplicate graphs under the chosen representation and account for isomorphic or near-duplicate cases where feasible.

### 4.3 Input representation

Choose and freeze one graph encoding before the main experiment. An adjacency-matrix representation is a straightforward initial choice; an edge-list serialization is also possible, but the choice changes sequence length and computational cost. All models must receive exactly the same graph information, node identifiers, source, and target. Do not give one architecture a precomputed feature or ordering unavailable to the others.

If using edge-list serialization, randomize or systematically vary edge order so the model cannot exploit a fixed serialization pattern. If using an adjacency matrix, specify node ordering and padding/masking rules. Report (L) and (K/L).

### 4.4 Shortcut checks

Train a degree/statistics-only classifier using features such as:
- source out-degree;
- target in-degree;
- node count;
- edge count/density;
- selected global degree statistics.

It should remain near chance on the hard test distribution. Chance performance is necessary but not sufficient: also inspect adversarial examples and per-bucket performance. A strong degree-only result means the generator must be revised before the primary test is frozen.

Set a validation difficulty ceiling in advance (initial proposal: if a baseline exceeds 95% validation accuracy, investigate whether the task is too easy). If the generator is revised, do so before final test evaluation and freeze the revised protocol.

## 5. Models and controls

The primary experiment must include all three models:

1. **Deep Transformer:** conventional full-sequence Transformer; it must not be artificially restricted to (K) latent slots.
2. **Looped Transformer:** shared Transformer block repeatedly updates the full sequence representation.
3. **CLN-0:** shared recurrent update operates on the compact latent state and cross-attends to the input representation.

A two-model pilot (looped Transformer and CLN-0) is acceptable for implementation debugging, but it is not the final comparison.

Use the same dataset, labels, input information, and comparable tuning/training budgets. Report both parameter counts and compute. Do not present a parameter-matched result as compute-matched, or vice versa.

## 6. Compute and model-size controls

### 6.1 Primary compute comparison

Predeclare one inference-FLOP budget. Select configurations using validation data only, then freeze them before test evaluation. Match total forward-pass FLOPs per example within a stated tolerance (initial target: 2%, subject to a documented measurement method).

Count all relevant operations:
- input encoder;
- latent initialization;
- cross-attention;
- self-attention;
- projections;
- MLPs;
- recurrent updates;
- output head and decoding/classification operations.

Define one multiply-accumulate (MAC) as two FLOPs. State how non-matrix operations, padding, masks, and batch effects are treated. Verify counts with an independent profiler or analytical cross-check.

Equal FLOPs do not imply equal wall-clock latency. Report inference latency separately, with hardware, batch size, precision, warm-up, and timing procedure.

### 6.2 Secondary compute analysis

Also report accuracy versus inference FLOPs as a secondary curve. This reveals whether one architecture is more efficient across budgets rather than only at one selected point.

Report separately:
- parameter count;
- training FLOPs;
- inference FLOPs per example;
- peak VRAM;
- latency.

### 6.3 Capacity

Start with approximately 1–5M parameters for implementation and pilot work. This is a debugging scale, not a final architecture limit. If the smallest model cannot fit the training distribution, increase capacity before drawing conclusions about generalization. Distinguish:
- **capacity failure:** the model cannot fit the training distribution;
- **generalization failure:** it fits training data but fails on held-out larger graphs.

Select the primary model size using validation performance and the predeclared compute budget. Do not restore a fixed 300M-parameter target without evidence that scaling is needed.

### 6.4 Slot and recurrence sweeps

Exploratory slot counts:

[
K\in\{8,32,128\}.
]

Exploratory recurrence depths:

[
T\in\{1,2,4,8,16,32,48\}.
]

The 48-cycle setting tests extrapolation beyond a proposed training-depth range of 1–32. Compare fixed-depth training against random-depth training in the pilot; uniform sampling over 1–32 is an initial condition, not an assumed optimum. Choose the policy using validation only.

Do not assume graph path length equals required neural recurrence depth. Measure performance by path-length bucket.

For latent self-attention and a 4× MLP, a rough per-block estimate is:

[
C_{\mathrm{linear}}\approx12Kd^2,\qquad
C_{\mathrm{quadratic}}\approx2K^2d,
]
[
\frac{C_{\mathrm{quadratic}}}{C_{\mathrm{linear}}}
\approx\frac{K}{6d}.
]

Thus, the (K^2) attention term should not automatically be assumed to dominate: projections and the MLP may be larger. Cross-attention also depends on both (K) and (L). Use actual operation counts for the final comparison.

## 7. Training and statistical protocol

### Pilot
- Use one seed initially for debugging only.
- Verify data generation, model forward passes, gradients, loss reduction, and checkpoint/restart behavior.
- Compare fixed-depth and random-depth training for recurrent models.
- Confirm that each model can fit the training distribution.
- Do not use pilot results as the final evidence.

### Primary experiment
- Train at least five independent seeds per architecture/configuration.
- Evaluate all models on the same held-out test instances.
- Use validation data to select hyperparameters, (K), (T) policy, and the primary compute budget.
- Freeze all decisions before final test evaluation.
- Report mean, dispersion, and uncertainty across seeds and test examples.

For paired model comparisons, define:

[
\Delta_i=A_{\mathrm{CLN},i}-A_{\mathrm{baseline},i}.
]

A proposed success criterion is:
- mean paired accuracy improvement of at least 5 percentage points; and
- a 95% confidence interval for the paired difference entirely above zero.

Compare CLN-0 against both baselines independently. Account for both training-seed variation and test-instance variation. A hierarchical paired bootstrap or a suitable mixed-effects model is preferable to a bootstrap over examples alone.

The 5-point threshold is a proposed practical-effect threshold and should be justified before the primary test. Report raw scores and confidence intervals regardless of whether the threshold is met.

## 8. Metrics

**Primary metric:** exact binary classification accuracy on the held-out larger-graph test distribution.

**Secondary metrics:**
- reachable and unreachable accuracy separately;
- accuracy by shortest-path-length bucket;
- accuracy by graph size and density;
- performance on adversarial/hard-negative subsets;
- accuracy versus inference FLOPs;
- accuracy versus recurrent depth;
- inference latency and peak VRAM.

Do not use test metrics to choose architecture settings or revise the generator.

## 9. Diagnostic: what do recurrent cycles contribute?

After the primary experiment, run a diagnostic to test whether later cycles use and preserve useful latent information, rather than merely re-reading the input:

- measure latent-state changes across cycles;
- compare predictions when the latent state is reset versus preserved;
- test whether later cycles add measurable predictive value;
- probe retention of task-relevant information across cycles.

Treat these as explanatory diagnostics, not as a way to select the primary winner after looking at test results.

## 10. Related work and novelty

CLN-0 is related to, and should be compared conceptually with, prior work on recurrent computation, latent bottlenecks, and adaptive computation. Relevant references include:

- [Universal Transformer](https://arxiv.org/abs/1807.03819) — recurrent application of shared transformations.
- [PonderNet](https://arxiv.org/abs/2107.05407) — adaptive computation time.
- [Perceiver](https://arxiv.org/abs/2103.03206) and [Perceiver IO](https://arxiv.org/abs/2107.14795) — latent bottleneck architectures.
- [Titans](https://arxiv.org/abs/2501.00663) — neural long-term memory.
- [Hierarchical Reasoning Model](https://arxiv.org/abs/2506.21734) — hierarchical recurrent reasoning.
- Tiny Recursive Model (TRM) — recursive small-model reasoning; verify the exact paper/version and cite it in any formal publication.

These works do not establish that CLN-0 is novel. The current framing is a controlled empirical study, not a claim of architectural priority. A positive reachability result alone does not establish broad reasoning or intelligence.

## 11. Risks and validity requirements

| Risk | Mitigation |
|---|---|
| Trivial labels from degree or graph statistics | Degree-only baseline, matched hard negatives, adversarial cases |
| Accidental short paths | Explicit shortest-path construction and validation |
| Graph-size and path-length effects conflated | Report both axes separately; design separate slices |
| Serialization/order shortcuts | Vary edge order or define robust adjacency encoding |
| Unequal input information | Identical graph data and identifiers for all models |
| Unfair compute comparison | Count full forward pass and predeclare budget/tolerance |
| Capacity mistaken for generalization | Verify training fit before interpreting OOD failure |
| Test-set tuning | Validation-only selection; freeze protocol |
| Seed variance hidden | At least five independent seeds and hierarchical uncertainty |
| Novelty overstated | Position as an empirical comparison related to prior work |

## 12. Implementation order

1. Specify and unit-test the graph generator, including shortest-path and hard-negative guarantees.
2. Freeze graph encoding and label/output format.
3. Implement the looped Transformer and CLN-0.
4. Validate gradients and training on a small pilot.
5. Compare fixed-depth and random-depth training.
6. Implement and tune the full-sequence deep Transformer baseline.
7. Implement FLOP accounting and select configurations on validation.
8. Freeze the protocol and run the multi-seed primary experiment.
9. Report results, uncertainty, limitations, and diagnostic analyses.

## 13. Interpretation rules

- If CLN-0 wins against both baselines under the frozen matched-FLOP protocol, report a positive result for the tested graph-reachability distributions.
- If it wins only against one baseline, state that distinction.
- If it fails to fit training data, treat the result as a capacity/optimization failure, not evidence against latent recurrence.
- If it fits training but fails on larger graphs, report a generalization failure.
- If the degree-only baseline performs well, the dataset is not a valid test of the intended reasoning behavior until redesigned.
- Do not describe the result as proof of general intelligence, universal reasoning, or a fundamentally new architecture.

---

**Current conclusion:** The research direction is sufficiently narrow to begin implementation, but no architectural advantage has yet been demonstrated. The next milestone is a validated graph generator and minimal implementations of the two recurrent models.

## 14. Research refinement and dataset decision (2026-12-31)

The expanded literature review and operational procedure are now in:
- [research.md](research.md)
- [procedure.md](procedure.md)

The dataset recommendation is:
1. Custom procedural directed reachability is the primary dataset.
2. CLRS-30 BFS is a separate external validation benchmark.
3. GraphLog is deferred because it tests logical rule induction across domains, not the same binary reachability task.

**Important correction to the earlier split proposal:** graph-size and path-length extrapolation must be evaluated separately. The primary size-generalization split uses path lengths 2, 4, 6, and 8 across train (8–16 nodes), validation (17–23), and test (24–32). A separate fixed-16-node slice trains on path lengths 2, 4, 6, and 8, validates on 10, and tests on 12 and 14. A combined large-graph/long-path slice is stress testing only.

The primary representation is one token per node, with a padded 32-entry outgoing adjacency row and source, target, and active-node indicators. This tests generalization to more active nodes under a fixed tensor shape; it is **not** arbitrary sequence-length extrapolation.

The preferred hard-negative method is directed degree-preserving edge rewiring, accepting a rewired graph only when the target becomes unreachable. Record rejection rates; some degree sequences may not admit valid negative counterparts.

These refinements are motivated by the need to avoid confounding graph size with path length and to prevent degree statistics from revealing labels. No empirical result has yet been produced.


## 15. Implementation correction — node identity (2026-12-31)

The initial token proposal (adjacency row + source/target/active flags) is insufficient when token order is not otherwise meaningful. An adjacency column identifies a destination slot, but without an explicit row identity the model cannot reliably associate each row with its owning node.

The implementation therefore uses 32 values for the outgoing adjacency row, a 32-dimensional one-hot slot identity, and three flags (source, target, active): **67 input features per slot**. Active nodes are randomly assigned across all 32 slots, including in small graphs. Adjacency columns are mapped through the same node-to-slot assignment.

This fixes the row-ownership ambiguity. It does not, by itself, prove that a neural architecture is permutation-invariant. Consistent relabeling and model-level permutation tests remain required.

The exploratory latent-slot sweep is revised to **K in {4, 8, 16}** for the 32-slot input. K=32 and K=128 are not compact bottlenecks relative to this input and are removed from the primary exploratory sweep.

The first code milestone is in `src/micromind/graph.py` with tests in `tests/test_graph.py`. The implementation uses an adjacency matrix, so the reference BFS scan cost is O(V^2); the O(V+E) bound applies to an adjacency-list implementation, not this matrix implementation.


## 16. Cycle 003 — symmetry tests pass; learnability regression remains (2026-12-31)

The user ran the release-mode Rust tests after the Cycle 003 encoder change. These are implementation observations from that run, not results from the research pilot or primary experiment.

### 16.1 Passing checks

- K2 data tests: **11 passed, 0 failed**.
- Encoder equivariance: worst absolute difference **0.00e0**.
- CLN-0 permutation invariance: logits **0.430693 vs 0.430693**, absolute difference **0.00e0**.
- Looped Transformer permutation invariance: logits **0.306941 vs 0.306942**, absolute difference **5.96e-8**.
- CLN-0 finite-difference gradient check: worst absolute difference **8.14e-6**.
- Looped Transformer finite-difference gradient check: worst absolute difference **9.89e-5**.
- Full suite library tests: **12/12 passed**; attention test **1/1 passed**; eight benchmark tests ignored.

These results support the tested implementation path for one deterministic permutation. They do not prove equivariance for all permutations or all possible inputs. The algebraic form of the actual encoder and its masking/readout path still needs independent review and broader property tests before R4 can be upgraded to a general PROVED claim.

### 16.2 Failed learnability check

The CLN-0 tiny-batch overfit test failed:

- initial BCE: **0.7137**;
- best BCE after 80 steps: **0.6930**;
- the original assertion was not met.

This is an optimization/fit regression in the current candidate. It must be diagnosed before proceeding to a pilot. The finite-difference checks passing does not rule out vanishing/small gradients, incorrect masks, scale mismatch, weak updates, optimizer issues, or inadequate optimization dynamics. No cause is established by the current evidence.

Cycle 004 is assigned to investigate and fix this regression without weakening the overfit assertion or undoing permutation symmetry.

### 16.3 Separate BPE failure

The full suite still reports `train_encode_decode_roundtrip` failing because actual vocabulary size is **272** rather than expected **300**. This is tracked as a pre-existing/separate issue; the current evidence does not establish that Cycle 003 caused it. Do not conflate it with K2 model acceptance.

### 16.4 Research interpretation

No OOD accuracy, multi-seed training, matched-FLOP comparison, or architectural advantage has been measured. The Cycle 003 evidence is limited to unit-level symmetry/gradient checks and a failed tiny-batch fit check. The primary research hypothesis remains untested.


## 17. Cycle 004 — multi-round equivariant encoder restores tiny-batch fit (2026-12-31)

Implementation commit: [d0e553efd61ffc96c82b8e68244993846acf38d6](https://github.com/alphamax7/ffhq-diffusion-rs/commit/d0e553efd61ffc96c82b8e68244993846acf38d6), branch main. Sarvam changed src/k2/model.rs, src/bin/k2.rs, tests/k2_model.rs, k2/README.md and LOOP.md.

### 17.1 Root cause reported by implementation

The single-round encoder mapped each node from its own three flags and the sum of neighbouring flag embeddings. Plain active nodes therefore began with highly similar states, making the 16-sample batch representations nearly identical. Sarvam's NumPy port (reported to reproduce the deterministic Rust test path) measured initial logit spread 0.009 versus 0.044 for the old dense encoder, H standard deviation 0.065, and pooled-latent standard deviation 0.027. The balanced batch's gradient norm reportedly decayed 1.05 (step 1) → 0.045 (step 5) → 0.003 (step 60), while finite differences and groupwise gradient flow were present. This supports a representation-diversity / gradient-cancellation diagnosis rather than a broken backward path or optimizer. These diagnostics are Sarvam-reported NumPy measurements, not independently reproduced Rust traces.

### 17.2 Fix

The shared encoder now uses enc_hops message-passing rounds:

u = SiLU(b_f + F W_f), h^(0)=u
a^(r)=A h^(r), h^(r+1)=SiLU(b_h^(r)+h^(r)W_s^(r)+a^(r)W_n^(r)).

Each round has its own self, neighbour and bias parameters. Default depth is 4; both CLN-0 and Looped Transformer use the same encoder semantics. Reported controlled 80-step best losses were 0.693 (1 round), 0.54 (2), 0.34 (4), and 0.20 (8). No optimizer, learning-rate, clipping, seed, batch or assertion change was reported. The overfit threshold was not weakened.

### 17.3 User-run post-pull Rust evidence

The uploaded log shows the first commands ran before the pull and failed as in Cycle 003. After git pull fast-forwarded from 20fc519 to d0e553e, the user reran both commands. Post-pull results:

- K2 data: 11/11 passed.
- K2 model: 7/7 passed.
- Encoder equivariance: 0.00e0.
- CLN-0 permutation logits: -0.162124 vs -0.162124; difference 7.45e-8.
- Looped permutation logits: -0.153483 vs -0.153483; difference 4.47e-8.
- Looped finite-difference worst absolute difference: 1.10e-4, passed.
- CLN-0 finite-difference worst absolute difference: 5.77e-6, passed.
- CLN-0 tiny-batch loss: 0.6969 → best 0.3392, last 0.3429, 80 steps; original assertion passed.
- Full suite: library 12/12; attention 1/1; eight benchmarks ignored.
- BPE remains 1/2: train_encode_decode_roundtrip actual vocabulary 272, expected 300.

### 17.4 Verdict and limits

Cycle 004 accepted for its stated implementation gate. It resolves the tiny-batch regression while preserving tested symmetry and gradient checks. The initial pre-pull failure is historical Cycle 003 evidence, not a failure of d0e553e. BPE remains a separate visible failure. The four-round encoder adds input-side capacity to both recurrent models; fair final comparison still requires explicit FLOP accounting and matching. No pilot, OOD accuracy, five-seed evaluation, matched-FLOP comparison or architectural advantage has yet been measured. The main research hypothesis remains open.


## 18. Cycle 004 acceptance and next implementation gate

The post-pull test output supplied by the user is the authoritative Rust evidence for commit `d0e553e`. Cycle 004 is accepted for its narrow objective: restoring CLN-0 deterministic tiny-batch fit while retaining the tested symmetry and gradient checks. The exact measured result is BCE 0.6969 → best 0.3392 (last 0.3429) over 80 steps, with the original assertion unchanged.

The full suite is not green: the K2 tests, library unit tests and attention test pass, but the separate BPE round-trip test still fails because the observed vocabulary is 272 rather than 300. Eight benchmark tests are ignored. This BPE issue is not part of Cycle 004 acceptance and must remain visible.

### Next gate — Cycle 005: verify Looped Transformer learnability

The current evidence establishes CLN-0 tiny-batch fit, not that the Looped Transformer can fit the same deterministic batch. Because Looped is a required recurrent baseline and now shares the deeper encoder, add an equivalent unchanged-threshold tiny-batch overfit check for Looped. Keep the CLN-0 check, all existing invariance/equivariance and finite-difference tests, and the same data, labels, initialization policy and optimizer semantics wherever applicable. Do not begin a pilot or OOD run until both recurrent models pass their small-batch fit gates. See `instructions/CYCLE_005.md`.

No OOD accuracy, multi-seed evaluation, matched-FLOP comparison or architectural advantage has been measured.

## 19. Cycle 005 — Looped Transformer tiny-batch fit passes (2026-12-31)

Implementation commit: [6b0c5d92ccc242f53681d558f601946023124b7a](https://github.com/alphamax7/ffhq-diffusion-rs/commit/6b0c5d92ccc242f53681d558f601946023124b7a), branch main. The implementation adds `looped_can_overfit_a_tiny_batch` to `tests/k2_model.rs`, and updates `k2/README.md` and `LOOP.md`.

### 19.1 Test setup

The Looped test mirrors the CLN-0 test: same deterministic 16-sample TRAIN split from `Rng::new(5)`, slot maps from `Rng::new(11)), `LoopedConfig { slots:32, d:32, heads:4, cycles:4, d_ff:64, enc_hops:4 }`, model initialization seed 7, 80 AdamW steps at learning rate 1e-3, batch-mean gradient and global norm clipping at 1.0. Acceptance remains best BCE < 0.85 × initial BCE. The CLN-0 test and assertion were not changed.

### 19.2 User-run Rust evidence

Post-pull user output for commit `6b0c5d9`:

- K2 data: 11/11 passed.
- K2 model: 8/8 passed.
- CLN-0 tiny-batch BCE: 0.6969 → best 0.3392; final 0.3429.
- Looped tiny-batch BCE: 0.7036 → best 0.1035; final 0.1238.
- Both unchanged 15% relative-reduction assertions passed.
- Encoder equivariance: 0.00e0.
- CLN-0 permutation logit difference: 7.45e-8.
- Looped permutation logit difference: 4.47e-8.
- Looped finite-difference worst absolute difference: 1.10e-4; passed.
- CLN-0 finite-difference worst absolute difference: 5.77e-6; passed.
- Full suite: library 12/12 and attention 1/1 passed; eight benchmark tests ignored.
- BPE round-trip remains failed: actual vocabulary 272, expected 300.

Sarvam's seed 8/9 losses and gradient-spike diagnostics are implementation-reported NumPy-port evidence, not user-run Rust results. The Rust acceptance test directly covers seed 7 only. The user-run Rust result is the authoritative evidence for the Cycle 005 gate.

### 19.3 Verdict and limits

Cycle 005 is accepted. Both recurrent architectures now pass the same deterministic tiny-batch learnability gate while retaining tested permutation and gradient checks. This is only a minimal optimization sanity check; it does not establish convergence on the full training distribution, OOD generalization, or superiority of either model. The separate BPE failure remains open and visible.

### 19.4 Next gate

The third planned architecture, the non-recurrent Deep Transformer baseline, is still required for the intended three-way comparison. Cycle 006 should implement and validate that baseline with the same graph information, labels, split interfaces, and symmetry semantics. Do not start the pilot until the three model families, data/oracle checks, and compute-accounting path are ready.

## 20. Cycle 006 — Deep Transformer implementation gate passed

FFHQ commit `f98b1597ba56627e2d10a3e9a4cd6e703c1c5255` adds a non-recurrent full-sequence Transformer baseline with independently parameterized blocks. Its input path uses the same four-hop equivariant graph encoder, directed adjacency, node flags and active mask as CLN-0 and Looped. The reported default test configuration (32 slots, d=32, 4 heads, 4 independent layers, d_ff=64, 4 encoder hops) has 42,145 parameters. No matched-FLOP claim is made: a trustworthy operation counter is not yet implemented.

User-run Rust evidence after the commit:
- K2 data: 11/11 passed.
- K2 model: 12/12 passed.
- Deep tiny-batch BCE: 0.6925 initial → 0.0090 best/final over 80 steps.
- Deep permutation logit difference: 0.00e0; encoder equivariance difference: 0.00e0.
- Deep finite-difference worst absolute error: 1.55e-5.
- Existing CLN-0 and Looped fit, invariance, and finite-difference tests passed.
- Full suite: library 12/12 and attention 1/1 passed; 8 benchmarks ignored. The known BPE round-trip test still fails at 272 actual versus 300 expected vocabulary entries.

Cycle 006 is accepted for the narrow architecture/implementation sanity gate. Tiny-batch fitting is not full-distribution learnability, and none of these results is OOD evidence or evidence that one model is superior. The three model families are now implemented; matched inference-FLOP accounting remains the next blocking gate before a fair pilot or primary comparison.

## 21. Cycle 007 review — accounting implementation passes tests, but gate remains conditional

FFHQ commit `271ec02e0b7946e7bdc0f820cee8149ece693181` adds the cost module, CLI, and seven accounting tests. User-run evidence in the uploaded `output(2).txt`: K2 data 11/11, K2 model 12/12, K2 cost 7/7, library 12/12, attention 1/1; eight benchmarks ignored. The known BPE test still fails at 272 versus 300. The reported exact matched triple is 755,216 MACs/example: CLN-0 d16/K8/cycles14; Looped d16/cycles7; Deep d16/layers7; heads2, ff32, hops2.

**Review outcome: implementation tests pass; matched-compute claim is not yet fully accepted.** Source inspection confirms that the encoder aggregation loop skips absent edges (`if adj[i*l+j] != 0`), while the primary `encoder_macs` formula charges the dense `L²d` bound. The optional edge-aware function is useful, but the primary number must be described as a dense upper-bound / dense-equivalent estimate, not exact executed inference MACs. Likewise, the flags projection loops only over nonzero flag values, whereas the reported term `3Ld` is a dense upper bound. The shared encoder is common across the three matched configurations, so the architecture-specific comparison remains useful, but the absolute total is not an exact executed-cost measurement.

Two search/documentation gaps also remain:
1. `find_matched_triple` loops cycles through 32 and sets Deep layers equal to cycles, despite the documented Deep grid maximum of 16. The search must enforce its stated bounds.
2. The CLI prints one selected triple; the claimed count of 1,526 feasible triples and the full considered candidate set are not emitted or persisted. The search output should make its candidate domain, feasible count, and selected result reproducible.

The selected triple itself uses 7 Deep layers and is within the stated bound. Do not treat this review as a model-performance result.


## 22. Cycle 010 evidence review — no confirmatory result

The Cycle 010 Windows output supplied on 2026-12-31 reports 70/70 targeted K2 release tests passing (data 11/11, model 12/12, cost 12/12, audit 13/13, final 12/12, manifest 10/10). It reports balanced primary splits, zero BFS/regeneration mismatches, zero cross-split duplicate graphs/queries/relabelled duplicates, and a degree-statistics-only baseline of 50% on all six primary splits.

The same audit reports 3 relabelled duplicates in the primary training split and duplicate reports in `adv_cycles` (5,719), `adv_branch` (1,746), and `adv_highdeg` (27,920); `adv_degmatch` is reported clean. The output says exact directed colour-preserving isomorphism decides 1-WL candidates, but does not include candidate-level IDs/verdicts. The handling of within-split duplicates is therefore not documented sufficiently for a confirmatory claim.

Most importantly, `tools/k2_stats.py` reports no seeds for CLN-0, Looped, or Deep, no paired seeds, and `NOT SUPPORTED`. No training/evaluation results are present. This is absence of model evidence, not evidence that the architectures are equivalent or that CLN-0 failed.

The test binary reports build time 2026-12-31 14:24:43 UTC. FFHQ main was subsequently observed at `0d2ede618c04522b7a46330644c96a971f3e7a48` (commit time 17:29:59 UTC), which changes HighDegree generation, adds an isomorphism step budget, and normalizes manifest hash line endings. Thus the pasted tests are not revision-bound to the latest observed main. The first manifest validation in the output also prints a schema-1 Cycle 009 manifest; the later Cycle 010 fill writes a new manifest hash but no post-fill validation is shown.

**Current verdict:** implementation progress is real, but Cycle 010 is not complete. No OOD performance claim or architectural comparison is supported. A fresh run on the latest FFHQ SHA, candidate-level duplicate disposition, and a complete report are required before deciding Outcome A or a documented Outcome B. Cycle 010 remains final; no Cycle 011 is planned.
