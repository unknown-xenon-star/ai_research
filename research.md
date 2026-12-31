# MicroMind Research Review

**Document:** MICROMIND-RESEARCH-001  
**Purpose:** Literature review, design rationale, and methodological recommendations for the first MicroMind experiment  
**Status:** Research synthesis and proposed study design; not empirical findings

## 1. Executive position

MicroMind should not begin as a general-purpose language model or as a claim to have discovered a new reasoning architecture. The defensible first project is a controlled study of **recurrent latent-state computation** on a well-defined algorithmic task.

The proposed question is:

> At a matched inference-compute budget, does repeatedly updating a compact latent state improve out-of-distribution directed-graph reachability compared with (a) a conventional full-sequence Transformer and (b) a recurrent full-sequence Transformer?

My recommendation is to use:

1. **A custom procedural directed-reachability dataset as the primary dataset.** It allows exact control over shortest-path length, graph size, degree distributions, negative examples, and train/test shifts.
2. **CLRS-30 BFS as a secondary external benchmark.** It provides a recognized algorithmic-reasoning benchmark and a standardized small-to-larger problem-size evaluation, but its task format and sampler are not identical to our binary reachability problem.
3. **GraphLog only as a later, distinct relational-generalization study.** It studies rule induction across logical graph domains, not the same reachability question.

This separation is important: the custom dataset tests the narrow hypothesis cleanly; CLRS tests whether an observation transfers to a recognized algorithmic benchmark; GraphLog would test a different kind of generalization.

No source cited here demonstrates that CLN-0 will win. The literature motivates the experiment, not its outcome.

## 2. Why this question is worth testing

### 2.1 Recurrent computation is a credible hypothesis, not a guaranteed advantage

The Universal Transformer applies shared transformations recurrently over sequence positions. Its authors motivate recurrence partly through generalization failures of fixed-depth Transformers on tasks whose input lengths exceed training lengths. This is directly relevant to the full-sequence recurrent baseline: recurrence itself is already an established idea and must not be presented as MicroMind's novelty.

Reference: Dehghani et al., *Universal Transformers* (ICLR 2019).  
https://arxiv.org/abs/1807.03819

### 2.2 Latent bottlenecks are established

Perceiver introduces a small set of latent units that attend to a large input and then process information through a compact bottleneck. It argues that this can decouple internal processing depth from input size and reduce the cost of all-to-all attention. CLN-0 shares this broad design principle.

The key unresolved question for MicroMind is not whether a latent bottleneck is possible. It is whether **repeatedly updating the latent bottleneck** gives a measurable advantage over repeatedly updating the full representation at the same inference compute.

Reference: Jaegle et al., *Perceiver: General Perception with Iterative Attention* (ICML 2021).  
https://proceedings.mlr.press/v139/jaegle21a.html

### 2.3 Small recursive reasoning models make the question timely, but do not settle it

The Hierarchical Reasoning Model (HRM) proposes two coupled recurrent modules operating at different timescales and reports results on Sudoku, maze/pathfinding, and ARC-style tasks. The Tiny Recursive Model (TRM) studies a simpler recursive network and reports results on ARC tasks. These works make recurrent latent computation a relevant research direction.

However:
- Their tasks, training procedures, compute accounting, and baselines differ from this proposed reachability experiment.
- Their reported parameter counts do not imply that a much smaller model will work on this task.
- A high score on a task-specific puzzle benchmark is not proof of general reasoning.
- MicroMind should not copy HRM's two-module hierarchy or TRM's training scheme into the first experiment. Doing so would add confounds before the simpler hypothesis is tested.

References:
- Wang et al., *Hierarchical Reasoning Model* (2025): https://arxiv.org/abs/2506.21734
- Jolicoeur-Martineau, *Less is More: Recursive Reasoning with Tiny Networks* (2025): https://arxiv.org/abs/2510.04871

The broader lesson is to test **effective use of additional recurrent computation**, not merely to report that a model can execute more recurrent steps. A model may converge early and later steps may contribute little. This motivates the state-reset and per-cycle diagnostics in `findings.md`.

## 3. Dataset choices

### 3.1 Primary: custom procedural directed reachability

**Recommendation: build this dataset first.**

Each sample contains a directed graph (G=(V,E)), a source (s), a target (t), and a binary label indicating whether a directed path exists from (s) to (t).

Why this is the right primary dataset:
- We know the exact shortest path for every positive sample.
- We can deliberately create hard negatives rather than relying on random non-reachable pairs.
- We can hold out larger graph sizes and longer path lengths independently.
- We can match positive and negative examples on graph statistics.
- We can generate unlimited fresh examples and avoid benchmark contamination.
- The target is a simple binary output, so differences are less likely to come from sequence decoding or answer formatting.

The custom generator is also a risk: a flawed generator can create artifacts that models exploit. The generator therefore needs explicit invariants, unit tests, shortcut baselines, and a frozen test set.

**Recommended graph encoding:** one token per node. Each node token contains:
- the node's outgoing adjacency row, padded to a fixed maximum of 32 entries;
- a source-node indicator;
- a target-node indicator;
- an active-node indicator.

The sequence contains 32 node slots; inactive slots are masked. All three architectures receive the same tensor and mask. This representation gives the models the same graph information without edge-order serialization artifacts. Randomly permute node labels per sample and permute adjacency rows/columns and source/target indicators consistently.

Important limitation: because the sequence is padded to 32 positions, this tests generalization to a larger **active graph size**, not arbitrary sequence-length extrapolation. A separate variable-length edge-list experiment would be needed to claim context-length extrapolation.

### 3.2 Secondary: CLRS-30 BFS

CLRS-30 is the strongest choice for a recognized external validation task in this project. It provides procedural input/output trajectories for classical algorithms, including graph algorithms, and includes an out-of-distribution problem-size setup. The official repository documents 1,000 training trajectories at problem size 16 and test trajectories at size 64 for its standard setup. It also provides algorithm samplers and generated datasets.

Sources:
- Veličković et al., *The CLRS Algorithmic Reasoning Benchmark*, ICML 2022: https://proceedings.mlr.press/v162/velickovic22a.html
- Official implementation and data-generation instructions: https://github.com/google-deepmind/clrs

**How to use it:** after the custom experiment, run the CLRS BFS task using only the input graph and source at inference. Derive target reachability from the BFS output (for example, whether a target has a valid discovered/parent state), not from intermediate hint trajectories. Do not feed ground-truth hints to the model in the primary comparison.

Before using it, inspect the current CLRS sampler/specification and verify graph directedness, input probes, output probes, and masking conventions. Do not assume that its graph distribution exactly matches the custom directed graph task. If the standard sampler is undirected or differs in a material way, report it as a separate BFS benchmark rather than silently treating it as the same dataset.

Why not use CLRS as the primary dataset? It is valuable for standardized algorithmic reasoning, but the custom study requires degree-matched hard negatives and independent control over path-length and size shifts. CLRS was designed as a broad benchmark across many algorithms, not specifically as a controlled binary reachability benchmark.

### 3.3 Later: GraphLog

GraphLog studies logical generalization in graph-structured knowledge bases, with 57 logical domains and relation-prediction tasks. Its authors find that generalization is affected by the diversity of logical rules encountered during training.

Source: Sinha et al., *Evaluating Logical Generalization in Graph Neural Networks* (2020).  
https://arxiv.org/abs/2003.06560

GraphLog is not a replacement for reachability. It changes the task from path existence in a single graph to relation prediction under different logical rule systems. It is a sensible later test if MicroMind is expanded toward compositional relational reasoning, but adding it now would broaden the research question too early.

## 4. Dataset protocol: separate the generalization axes

The earlier idea of training on small graphs with short paths and testing on larger graphs with much longer paths risks confounding graph-size extrapolation with path-length extrapolation. These should be separate evaluation slices.

### 4.1 Primary size-generalization split

| Split | Active nodes | Shortest-path buckets for positives |
|---|---:|---|
| Train | 8–16 | 2, 4, 6, 8 where feasible |
| Validation | 17–23 | 2, 4, 6, 8 |
| Primary test | 24–32 | 2, 4, 6, 8 |

This asks whether the model handles larger graphs while path lengths remain within the training range.

A simple path of length (p) requires at least (p+1) nodes. The generator must skip infeasible size/path combinations rather than altering the requested path length.

### 4.2 Separate path-length extrapolation

Hold graph size fixed at 16 nodes:
- Train on shortest-path lengths 2, 4, 6, 8.
- Validation on length 10.
- Test on lengths 12 and 14.

This isolates longer-path generalization without changing the number of active nodes. Keep these examples separate from the primary size-generalization score.

### 4.3 Combined stress test

As a secondary stress test, use graph sizes 24–32 and path lengths 12, 16, and 20 where feasible. This deliberately combines size and path-length shifts; it should not be used to attribute which shift caused a failure.

### 4.4 Negative examples

For each positive graph/query, attempt to construct a negative graph/query with the same node count, source and target, and exact in/out degree sequence. A useful method is directed degree-preserving edge rewiring:
- select two edges ((a,b)) and ((c,d));
- propose replacing them with ((a,d)) and ((c,b));
- reject self-loops, duplicate edges, or invalid swaps;
- retain a rewired graph only if the target is no longer reachable.

This preserves each affected node's in-degree and out-degree. Some degree sequences may not admit a non-reachable graph for the selected source/target; reject those pairs and record the rejection rate. Do not weaken the matching condition silently.

Use balanced labels. Also include a degree/statistics-only classifier. If it performs materially above chance, inspect the generator before running the main experiment.

## 5. Architecture comparison and controls

Compare three models:

1. **Deep Transformer:** full-sequence representation, ordinary stacked blocks.
2. **Looped Transformer:** full-sequence representation, shared block repeated (T) times.
3. **CLN-0:** compact latent state, shared latent update repeated (T) times, cross-attending to the input representation.

The deep Transformer tests whether recurrence helps at all. The looped Transformer isolates the latent bottleneck question: it has recurrence too, but operates on the full representation.

Do not use a GNN as the only baseline. A GNN is a useful additional algorithmic baseline, but it has a different relational inductive bias and can make the main architectural comparison harder to interpret. If resources allow, add a simple BFS implementation as a non-neural correctness ceiling, not as a learned-model competitor.

### Compute fairness

The primary comparison must match total inference FLOPs per example, not just parameter count or number of layers. Count the encoder, all recurrent steps, cross-attention, self-attention, MLPs, and output head. Report parameter count and latency separately.

Also report accuracy-versus-FLOPs curves. A single matched budget is the confirmatory comparison; curves are exploratory.

### Training fairness

- Same examples, labels, input information, and train/validation/test splits.
- Comparable optimizer-search and hyperparameter budgets.
- At least five independent training seeds for the primary experiment.
- Select hyperparameters on validation only.
- Freeze model configurations and evaluation code before test evaluation.
- Verify each model can fit the training distribution before interpreting OOD failure.

## 6. Important threats to validity

1. **Generator artifacts:** a neural model may learn how the generator constructs graphs rather than reachability. Mitigate with independent generation modes, node relabeling, hard negatives, and an adversarial holdout.
2. **Degree shortcuts:** random negatives can be trivially classified from source/target degrees. Use degree-preserving negative construction and a degree-only baseline.
3. **Confounded shifts:** graph size, path length, density, and topology must be varied and reported separately.
4. **Representation advantage:** all models must receive the same adjacency information and node masks.
5. **Unfair compute:** parameter matching is not FLOP matching. Count all operations and disclose the counting convention.
6. **Optimization/capacity failure:** failure to fit training data is not evidence that recurrence cannot generalize.
7. **Seed variance:** one successful seed is not evidence of an architecture-level effect.
8. **Effective-depth illusion:** more recurrent steps do not guarantee more useful computation. Measure per-cycle state and prediction changes.
9. **Task overclaim:** reachability is one algorithmic task. Success does not prove general intelligence or language competence.

## 7. What would count as evidence?

Pre-register a primary test metric and effect threshold before evaluating the test set.

A practical initial criterion is:
- CLN-0 improves primary-test accuracy by at least 5 percentage points over **each** baseline at the matched FLOP budget; and
- a 95% confidence interval for each paired difference is entirely above zero; and
- the result is stable across at least five seeds; and
- shortcut and generator-validity checks pass.

Use a hierarchical paired bootstrap or mixed-effects analysis that accounts for both test-example and training-seed variability. A simple example-only bootstrap does not capture seed uncertainty.

If CLN-0 wins only against one baseline, report that precisely. If it wins on the custom generator but not CLRS BFS, the conclusion is distribution-specific. If it wins on both, that is stronger evidence of transfer, but still not general intelligence.

## 8. Implementation recommendation for the available hardware

The first version should be a small PyTorch experiment, not a 300M-parameter model. Start with roughly 1–5M parameters for debugging and pilot work. Use mixed precision only after verifying numerical stability; keep evaluation metrics and loss accumulation in stable precision. Use small batches and gradient accumulation if the 4 GB GPU is constrained.

Generate graphs offline and store compact adjacency tensors, labels, node counts, source/target indices, shortest-path labels for positives, and generator metadata. Keep a deterministic seed per sample. The generator should be CPU-based; model training should use the GPU.

Do not optimize for speed before the experiment is valid. A trustworthy small experiment is more valuable than a fast, confounded one.

## 9. Selected references

1. Dehghani et al. (2019), *Universal Transformers*, ICLR. https://arxiv.org/abs/1807.03819
2. Jaegle et al. (2021), *Perceiver: General Perception with Iterative Attention*, ICML. https://proceedings.mlr.press/v139/jaegle21a.html
3. Veličković et al. (2022), *The CLRS Algorithmic Reasoning Benchmark*, ICML. https://proceedings.mlr.press/v162/velickovic22a.html
4. Sinha et al. (2020), *Evaluating Logical Generalization in Graph Neural Networks* (GraphLog). https://arxiv.org/abs/2003.06560
5. Wang et al. (2025), *Hierarchical Reasoning Model*. https://arxiv.org/abs/2506.21734
6. Jolicoeur-Martineau (2025), *Less is More: Recursive Reasoning with Tiny Networks*. https://arxiv.org/abs/2510.04871
7. Official CLRS code and documentation. https://github.com/google-deepmind/clrs

---

**Bottom line:** the strongest next step is not a larger model. It is a correct generator, a clean separation of size and path-length extrapolation, and three compute-accounted baselines.

## 10. Cycle 010 evidence status

The implementation reached a substantial testable state, but the supplied Windows log does not establish the research hypothesis. It reports 70/70 targeted K2 tests passing, a balanced and reproducible generated dataset, a 50% degree-statistics baseline on primary splits, and zero cross-split duplicate reports. It also reports within-split relabelled duplicates and no trained seeds/predictions for any model family. The statistical script therefore returns `NOT SUPPORTED` because there are zero paired seeds.

The pasted test binary predates the latest FFHQ main commit observed during review, so its results cannot be attributed to that revision. No comparative performance, OOD generalization, or architectural advantage has been measured. Cycle 010 remains the final planned cycle; no Cycle 011 is planned. See [cycle-010-evidence-review.md](cycle-010-evidence-review.md) for the evidence ledger and revision-binding details.
