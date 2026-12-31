# MicroMind Experiment Procedure

**Document:** MICROMIND-PROCEDURE-001  
**Experiment:** MICROMIND-EXP-001 — Recurrent Latent Computation for Graph Reachability  
**Status:** Actionable implementation plan; run as written unless a documented protocol revision is made before test evaluation

This is the operational companion to `research.md` and `findings.md`. It specifies which datasets to use, how to generate them, and the order in which to implement and run the experiment.

## 0. Dataset decision — follow this order

| Priority | Dataset | Role | Decision |
|---|---|---|---|
| 1 | Custom procedural directed-reachability dataset | Primary hypothesis test | **Build this first** |
| 2 | CLRS-30 BFS | External validation | Use after primary experiment |
| 3 | GraphLog | Later relational-generalization study | Do not include in EXP-001 |

### Why this order?

The main hypothesis concerns binary directed reachability under controlled graph-size and path-length shifts. A custom generator lets us create exact path lengths and degree-matched hard negatives. CLRS-30 is an established algorithmic-reasoning benchmark, but it is a broader collection of algorithm execution traces and its BFS sampler must be checked for graph conventions before use. GraphLog studies logical rule induction across domains, which is a different question.

Sources:
- CLRS paper: https://proceedings.mlr.press/v162/velickovic22a.html
- CLRS code/data instructions: https://github.com/google-deepmind/clrs
- GraphLog paper: https://arxiv.org/abs/2003.06560

Do not download a generic graph-classification dataset such as MUTAG, PROTEINS, or social-network labels for this experiment. Those datasets do not supply the controlled source-target reachability labels and extrapolation axes required here.

---

## Phase 1 — Create the experiment environment

### Step 1. Create the project structure

Recommended:

```text
micromind/
├── configs/
│   ├── pilot.yaml
│   └── primary.yaml
├── data/
│   ├── generated/
│   └── clrs/
├── src/
│   ├── data/
│   │   ├── generate_graphs.py
│   │   ├── validate_graphs.py
│   │   └── encode_graphs.py
│   ├── models/
│   │   ├── deep_transformer.py
│   │   ├── looped_transformer.py
│   │   └── cln.py
│   ├── train.py
│   ├── evaluate.py
│   ├── flops.py
│   └── metrics.py
├── tests/
│   ├── test_reachability.py
│   ├── test_generator.py
│   └── test_gradients.py
├── runs/
└── README.md
```

Use Python and PyTorch for the research prototype. Keep dataset generation independent of model code. Record Python, PyTorch, CUDA, GPU, and dependency versions in every run.

### Step 2. Fix reproducibility rules

- Use explicit seeds for graph generation, data shuffling, model initialization, and training.
- Save the seed and full config with every checkpoint.
- Keep train, validation, and test manifests separate.
- Generate test data with a seed namespace that is never used for training.
- Save generator version/hash and metadata with each dataset.
- Do not regenerate the final test set after seeing model results.

---

## Phase 2 — Build the primary dataset

### Step 3. Implement a trusted reachability oracle

Implement breadth-first search (BFS) in ordinary Python. Given adjacency matrix (A), source (s), and target (t), return:
- reachable: Boolean;
- shortest directed path length if reachable;
- (-1) or null if unreachable.

Test it against hand-built graphs:
1. Direct edge (s\to t): reachable, distance 1.
2. Chain (s\to a\to t): reachable, distance 2.
3. Chain with a cycle: still returns the correct shortest distance.
4. Disconnected target: unreachable.
5. Directed one-way edge: reachability must not be symmetric.
6. Source equals target: decide the convention once. Recommended: label reachable with distance 0; exclude this case from the main benchmark to avoid a trivial subset.

The oracle, not the neural model, defines labels.

### Step 4. Implement positive graph generation

For a requested node count (N) and shortest-path length (p):
1. Require (1\le p\le N-1).
2. Sample distinct source and target nodes.
3. Plant a simple directed path containing exactly (p) edges.
4. Add distractor nodes, branches, and extra directed edges.
5. Reject self-loops and duplicate edges.
6. Run the BFS oracle and keep the graph only if the shortest path is exactly (p).
7. Store the actual graph, source, target, label, and shortest-path length.

Do not assume that planting a path guarantees it remains the shortest after adding edges. Always verify with BFS.

### Step 5. Implement hard negatives

Preferred approach: degree-preserving directed edge rewiring.

For an existing positive graph:
1. Keep the same (N), source, target, and in/out degree sequence.
2. Select two directed edges ((a,b)) and ((c,d)).
3. Propose rewiring to ((a,d)) and ((c,b)).
4. Reject the swap if it creates a self-loop, duplicate edge, or invalid graph.
5. Apply a sequence of valid swaps.
6. Run BFS; accept the negative only if the target is unreachable.
7. If no negative can be found after a bounded retry budget, reject that candidate and record why.

This is preferable to sampling random disconnected graphs because the positive and negative classes can otherwise differ in obvious degree statistics. Preserve the original positive graph too; use pair IDs for analysis, but never put paired variants across train and test splits.

### Step 6. Add generator validation and shortcut checks

Every generated example must pass:
- adjacency is binary;
- no self-loops;
- no duplicate edges;
- source and target are valid and distinct;
- all active node indices are in range;
- BFS label agrees with stored label;
- positive shortest path equals requested bucket;
- negative target is unreachable;
- graph statistics are recorded.

Train a degree/statistics-only baseline using node count, edge count/density, source out-degree, target in-degree, and global in/out-degree summaries. It should be close to chance on the final hard-negative distribution. If it performs materially above chance, stop and repair the generator.

Also create an adversarial holdout with:
- distractor branches that nearly reach the target;
- cycles and strongly connected subgraphs;
- high-degree source/target cases;
- graphs where the target has incoming edges but none from the source's reachable component;
- graphs with matched degree profiles but different reachability.

---

## Phase 3 — Freeze the split protocol

### Step 7. Generate separate evaluation slices

Do not combine graph-size and path-length extrapolation into one score.

**A. Primary graph-size generalization**

| Split | Active node count | Positive shortest-path lengths |
|---|---:|---|
| Train | 8–16 | 2, 4, 6, 8 when feasible |
| Validation | 17–23 | 2, 4, 6, 8 |
| Test | 24–32 | 2, 4, 6, 8 |

**B. Path-length extrapolation**

Use exactly 16 active nodes:
- training examples include path lengths 2, 4, 6, 8;
- validation includes length 10;
- test includes lengths 12 and 14.

This is a separate test slice, not part of the primary size-generalization score.

**C. Combined stress test**

Use 24–32 nodes and path lengths 12, 16, and 20 where feasible. Report separately because both axes shift together.

For every slice:
- balance reachable and unreachable labels;
- balance or stratify path-length buckets;
- generate fresh graph instances;
- keep pair variants in the same split;
- randomize node labels;
- deduplicate exact graphs and queries;
- store a manifest of sample IDs and seeds.

Recommended initial volumes:
- Pilot: 10,000 train / 2,000 validation / 2,000 test examples.
- Main experiment: 50,000–100,000 train / 5,000 validation / at least 10,000 examples per test slice.

These are starting budgets, not sacred numbers. Increase training data if learning curves have not plateaued. Do not shrink the test set after observing results. Use the same frozen examples for all models and seeds.

### Step 8. Freeze the input representation

Use a 32-slot node set with a directed adjacency relation A[i,j] and per-node source, target, and active flags. Keep an explicit active-node mask. The K2D1 serialized format may retain the 67-feature row/identity/flag encoding for storage compatibility, but the neural input path must expose adjacency as a pairwise relation and flags separately. Do not feed one-hot slot identity or flattened adjacency coordinates through a position-specific dense projection.

Use a shared permutation-equivariant graph encoder for all models. Apply every node permutation consistently to both adjacency axes, node flags, and active mask. Mask inactive slots in all attention, message-passing, pooling and readout operations. The encoder must satisfy Encode(PAPᵀ, PF, Pm)=P Encode(A,F,m); graph-level logits must be invariant.

This is an active-node-size OOD test with a fixed maximum tensor shape. Do not describe it as arbitrary sequence-length extrapolation.

**Cycle 003/004 implementation evidence:** Cycle 004 adds a shared-semantics message-passing stack with default enc_hops=4 to both recurrent models. Post-pull user-run tests on d0e553e measured encoder equivariance 0.00e0, CLN-0/Looped logit differences 7.45e-8/4.47e-8, and passed both finite-difference checks. The unchanged CLN-0 tiny-batch overfit test passed: BCE 0.6969 to best 0.3392 after 80 steps. K2 data/model tests passed 11/11 and 7/7. This clears the Cycle 004 implementation gate, but is not OOD evidence or a universal proof. The separate BPE vocabulary mismatch (272 vs 300) remains. Looped Transformer tiny-batch fit has not yet been tested; Cycle 005 adds that gate before a pilot.

---

## Phase 4 — Implement the models

### Step 9. Implement the two recurrent models first

**Looped Transformer**
- Full node-token sequence state.
- Shared Transformer block applied repeatedly.
- Same input encoding and output target as CLN.
- The recurrent block must be reused, not copied into separate layers.

**CLN-0**
- Encode the same node-token sequence into (H\).
- Initialize (K) learned latent slots by cross-attending to (H\).
- Repeatedly apply the shared latent update block.
- Decode a binary source-target reachability logit.

Use the equations in `findings.md`. Start with (K=8) or (K=16), a small hidden dimension, and a small number of cycles. The initial aim is to validate the code, not optimize the architecture.

### Step 10. Add the deep Transformer baseline

The primary experiment must include a conventional full-sequence Transformer. It should receive the same graph information and a comparable tuning budget. Do not artificially bottleneck it to (K) slots.

A simple BFS algorithm is useful as a correctness ceiling. It is not a neural baseline and should not be included in the learned-model win/loss claim.

### Step 11. Validate gradients and training

Before any large run:
- run a forward pass and check output shapes;
- verify loss decreases on a tiny fixed batch;
- check that all intended parameters receive gradients;
- run a numerical gradient check on a tiny model;
- verify full BPTT through all recurrent cycles;
- verify that activation checkpointing, if enabled, preserves outputs/gradients within tolerance.

Then verify that each model can fit a small training subset. If not, debug or increase capacity before testing OOD generalization.

---

## Phase 5 — Pilot and configuration selection

### Step 12. Run a pilot, not the final experiment

Use one seed for implementation debugging. Compare:
- fixed recurrence depth;
- random recurrence depth, initially sampled uniformly from 1–32.

Keep architecture and training compute comparable. Check:
- training fit;
- validation accuracy by graph size and path length;
- loss stability;
- recurrence-depth sensitivity;
- runtime and peak VRAM.

Do not treat the best pilot result as evidence. Use validation only to choose a fixed-depth or random-depth policy and candidate (K,T) settings.

### Step 13. Select a compute budget

Implement FLOP counting before selecting the final configurations. Count:
- input encoder;
- latent initialization;
- cross-attention;
- self-attention;
- MLP;
- all recurrent cycles;
- output head.

Use the convention 1 MAC = 2 FLOPs. Document what is included/excluded. Cross-check analytical estimates with a profiler or operation counter.

Select one inference-FLOP budget and configurations within a predeclared tolerance (initial target 2%). Report parameters, training FLOPs, inference FLOPs, latency, and peak VRAM separately. Do not claim equal latency from equal FLOPs.

Also plan a secondary accuracy-versus-FLOPs curve.

---

## Phase 6 — Primary experiment

### Step 14. Freeze the protocol

Before evaluating the final test set, freeze:
- dataset generator and version;
- train/validation/test manifests;
- graph encoding;
- architecture definitions;
- model configs;
- optimizer and training schedule;
- recurrence policy;
- FLOP budget and counting method;
- primary metric and statistical method.

Record this in a versioned config and commit it.

### Step 15. Train at least five seeds per model

Run:
1. Deep Transformer.
2. Looped Transformer.
3. CLN-0.

Use the same train/validation data and comparable tuning budget. Save best checkpoints by validation metric according to a predeclared rule. Do not select checkpoints using test accuracy.

### Step 16. Evaluate once on the frozen test set

Primary metric:
- binary accuracy on the primary graph-size test slice (24–32 active nodes, path lengths seen during training).

Secondary metrics:
- reachable accuracy;
- unreachable accuracy;
- accuracy per graph-size bucket;
- accuracy per shortest-path bucket;
- path-length extrapolation slice;
- combined stress slice;
- adversarial holdout;
- accuracy versus inference FLOPs;
- latency and peak VRAM.

Report each model's result for every seed, not only the best seed.

### Step 17. Statistical comparison

For each baseline, calculate paired per-example differences between CLN-0 and that baseline. Account for both seed and example variability with a hierarchical paired bootstrap or suitable mixed-effects model.

Initial success criterion:
- at least +5 percentage points mean accuracy for CLN-0 over each baseline at the matched compute budget;
- 95% confidence interval for each paired difference entirely above zero;
- at least five seeds;
- generator and shortcut checks pass.

Report confidence intervals and raw scores even if the criterion is not met.

---

## Phase 7 — CLRS-30 external validation

### Step 18. Install CLRS-30

Use the official project instructions:

```bash
python -m venv .venv
# Activate the environment for your shell.
python -m pip install --upgrade pip
python -m pip install git+https://github.com/google-deepmind/clrs.git
```

Official repository: https://github.com/google-deepmind/clrs

The repository also documents installation through `pip install dm-clrs` and a downloadable CLRS30 dataset. Use the official README as the source of truth because package dependencies and dataset interfaces may change.

### Step 19. Inspect the BFS sampler before training

Inspect the installed version's BFS specification and sampler. Confirm:
- directed versus undirected graph semantics;
- source-node representation;
- output fields;
- whether final parent/distance information can be converted into a reachability label;
- how padding and masks work;
- train/eval/test graph sizes.

Do not assume the standard BFS dataset is equivalent to the custom dataset. Do not use intermediate ground-truth hints as model input in the main comparison. If using hints for a separate supervised-trajectory experiment, label it clearly as a different setting.

### Step 20. Run the same model families where feasible

Use the same three conceptual families:
- deep full-sequence Transformer;
- looped full-sequence Transformer;
- latent recurrent CLN.

For a fair external validation, use the same graph information and avoid leaking target BFS trajectories into the input. Report CLRS results separately from the custom reachability results. Do not merge scores across datasets.

---

## Phase 8 — Diagnostic analysis and reporting

### Step 21. Test whether later cycles do useful work

After the primary comparison, measure:
- latent-state norm/change per cycle;
- prediction confidence and accuracy after each cycle;
- predictions with state preserved versus reset;
- performance when input cross-attention is ablated after initialization (diagnostic only);
- correlation between number of cycles and correction of initially wrong predictions.

These are diagnostics, not post-hoc selection criteria.

### Step 22. Write the result honestly

The final report must include:
- exact dataset generation and split protocol;
- all model sizes and FLOP counts;
- training seeds and compute environment;
- all test metrics and uncertainty;
- negative and inconclusive results;
- generator shortcut checks;
- known limitations.

Permitted conclusion if successful: “CLN-0 improved OOD directed-reachability accuracy on the tested synthetic distribution at the selected inference-FLOP budget.”

Not permitted from this experiment alone:
- “MicroMind is generally intelligent.”
- “CLN-0 is a fundamentally new architecture.”
- “Latent recurrence solves reasoning in general.”
- “The model generalizes to arbitrary graph sizes or arbitrary sequence lengths.”

---

## Final execution checklist

- [ ] Custom BFS oracle passes unit tests.
- [ ] Positive generator verifies exact shortest-path length.
- [ ] Negative generator produces degree-matched unreachable cases.
- [ ] Degree-only baseline is near chance.
- [ ] Adversarial holdout is generated and frozen.
- [ ] Size and path-length extrapolation are separate.
- [ ] All models receive identical graph information.
- [ ] Looped Transformer and CLN-0 pass gradient checks.
- [ ] Shared graph encoder passes broad permutation-equivariance tests (finite Cycle 004 tests pass; broader property coverage remains open).
- [ ] Both recurrent models pass graph-level permutation-invariance tests.
- [x] CLN-0 passes the unchanged tiny-batch overfit check on Cycle 004 (d0e553e).
- [x] Looped Transformer passes an equivalent tiny-batch overfit check on Cycle 005 (6b0c5d9).
- [ ] Deep Transformer baseline is implemented and passes input/symmetry/gradient/fit sanity checks (Cycle 006).
- [ ] All models can fit the training distribution.
- [ ] FLOP counter is validated.
- [ ] Configurations are selected on validation only.
- [ ] Test manifests are frozen before the main run.
- [ ] At least five seeds are trained per model.
- [ ] Statistical uncertainty includes seed and example variation.
- [ ] CLRS BFS is treated as separate external validation.


## Implementation correction — node identity and first code milestone

The initial identity-free token representation is withdrawn. Each of 32 slots now contains 32 adjacency values, a 32-dimensional one-hot slot identity, and source/target/active flags (67 features total). Active node IDs are randomly assigned across all 32 slots, including in small graphs. The same mapping is used for adjacency rows and columns.

This resolves the row-ownership ambiguity, but does not establish neural permutation invariance. Consistent relabeling and model-level tests remain necessary.

Use K in {4, 8, 16} for the initial latent-slot sweep. K=32 and K=128 are not compact bottlenecks relative to a 32-slot input.

The first implementation milestone is in src/micromind/graph.py, tested by tests/test_graph.py. The reference BFS currently scans an adjacency matrix and therefore costs O(V^2); O(V+E) is the adjacency-list bound.


## Cycle 005 gate result

Both recurrent models pass the deterministic 16-example tiny-batch fit gate under the shared four-hop encoder. CLN-0 best BCE is 0.3392 from 0.6969; Looped best BCE is 0.1035 from 0.7036, each within 80 steps and under the unchanged 0.85 × initial threshold. K2 data 11/11 and model 8/8 pass. The separate BPE mismatch remains. This is not evidence of full-distribution learnability or OOD performance.

Next, implement the Deep Transformer baseline and validate it before any three-way pilot.

## Cycle 006 gate result and next prerequisite

Cycle 006 is accepted for the narrow Deep Transformer implementation gate. User-run Rust output: K2 data 11/11, K2 model 12/12; Deep tiny-batch BCE 0.6925 → 0.0090 in 80 steps; Deep permutation invariance, encoder equivariance, parameter round-trip, and finite-difference checks passed. CLN-0 and Looped regression checks also passed. The full suite retains the known unrelated BPE vocabulary mismatch (272 versus 300).

**Next: implement and validate inference-FLOP/MAC accounting for all three model families before any pilot.** Count the shared graph encoder and each model's complete forward path, including attention, projections, MLPs, recurrent cycles/layers, masked readout and classifier. Define treatment of non-MAC operations and masks; report parameters separately. Add analytical unit tests on tiny configurations and cross-check representative counts independently. Do not claim compute matching from equal layer/cycle counts or parameter counts. Only after accounting is trusted should validation-only configuration search select a common inference budget within the predeclared tolerance. No OOD/test evaluation or multi-seed primary run yet.

## Cycle 007 review and remaining cost gate

Cycle 007's targeted Rust tests pass (K2 data 11/11, K2 models 12/12, K2 cost 7/7); the full suite still has the known BPE mismatch (272 vs 300). The matched triple is 755,216 reported MACs/example for all three models.

Do not yet call this exact executed inference-FLOP matching. The encoder source conditionally accumulates only present edges and projects only nonzero flags, while the primary counter charges dense upper bounds. Cycle 008 must expose both dense-equivalent and graph-dependent executed-cost estimates (or clearly restrict claims to a dense upper-bound comparison), correct the Deep layer search cap, and persist/print the feasible candidate count and search domain. The selected triple is a candidate, not final experiment configuration.


## Cycle 010 evidence review — outstanding final verification

The pasted Windows log reports 70/70 targeted K2 tests passing, but its test binary was built at 2026-12-31 14:24:43 UTC. The latest FFHQ main observed during review is `0d2ede618c04522b7a46330644c96a971f3e7a48`, committed later at 17:29:59 UTC. That revision modifies HighDegree adversarial generation, exact-isomorphism search budgeting, and manifest line-ending hashing. Re-run the targeted tests against the exact current SHA and record `git rev-parse HEAD`.

The audit reports zero cross-split duplicates and zero BFS/regeneration mismatches, but reports 3 relabelled duplicates in train and duplicate reports in three adversarial slices. The exact-isomorphism method is stated, but candidate-level IDs/verdicts and a pre-training disposition are not in the pasted output. Preserve those details and decide how within-split duplicates are handled before confirmatory training.

The statistics output lists no seeds for any model and says `NOT SUPPORTED`; therefore no training, paired evaluation, confidence intervals, or model comparison has been demonstrated. The first manifest validation shown is still Cycle 009/schema 1; the later final-fill operation needs a subsequent validation and hash verification.

**Do not describe the study as a completed negative result.** The current state is provisional and blocked before confirmatory training. If these blockers cannot be resolved within Cycle 010, document Outcome B. No Cycle 011 is planned.
