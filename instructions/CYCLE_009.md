# Cycle 009 — freeze the experiment protocol and audit readiness

**Target:** `alphamax7/ffhq-diffusion-rs`, branch `main`  
**Research repository base:** `unknown-xenon-star/ai_research` at `b4dc48bc446b41ef1ebf16f54a43ae112aaf5911`  
**Expected implementation base:** FFHQ `e44e818` (Cycle 008 implementation plus cost-test assertion fixes; confirm the full SHA and current branch head before editing).  
**Research status:** Cycle 008 cost implementation is reported complete, but the latest `e44e818` user-run Rust verification is still required.  
**Gate:** No pilot, multi-seed training, OOD evaluation, or final-test evaluation in Cycle 009.

## Objective

Prepare a reproducible, pre-registered experiment without running the experiment. Audit the existing K2 generator, oracle, splits, model configurations, compute-matching assumptions, and training/evaluation interfaces. Produce a versioned machine-readable manifest and a human-readable protocol/report template. Resolve ambiguities before any pilot is authorized.

Sarvam may edit the entire FFHQ repository when justified. Do not constrain changes to named files. Preserve unrelated functionality where practical, explain broad changes, add regression tests, and do not weaken or delete tests to obtain a pass.

## 0. Establish the exact starting state

Before editing:

1. Fetch and record the full FFHQ `main` HEAD SHA. Confirm it is the expected `e44e818` descendant of Cycle 008 commit `2d25896b91e6f21c212b659f401a738f299b895d`.
2. Read `LOOP.md` and confirm the processed research state is Cycle 008 (`b4dc48b`).
3. Do not rewrite history, force-push, or modify the research repository.
4. If FFHQ has advanced beyond the expected state, inspect the intervening commits and report the new base before proceeding.

The user must run the release-mode tests on Windows. Sarvam's Python/NumPy simulations or parse checks are not substitutes for Rust test output.

## 1. Verify Cycle 008 cost implementation assumptions

Review the actual forward paths in `src/k2/model.rs` and cost implementation in `src/k2/cost.rs`.

Record the following selected candidate as the current **nominal matched-compute candidate**, not yet as a final experimental choice:

| Model | Configuration | Parameters | Dense-equivalent MACs/example |
|---|---|---:|---:|
| CLN-0 | d=16, K=8, heads=2, cycles=14, ff=32, enc_hops=2 | 6,593 | 755,216 |
| Looped Transformer | d=16, heads=2, cycles=7, ff=32, enc_hops=2 | 3,329 | 755,216 |
| Deep Transformer | d=16, heads=2, layers=7, ff=32, enc_hops=2 | 16,257 | 755,216 |

Search result reported: 1,094 feasible triples within 2%; selected worst relative deviation 0.0000%. Convention: 1 MAC = 2 nominal FLOPs, giving 1,510,432 nominal FLOPs/example.

Important interpretation:
- Call this **matched dense-equivalent matrix-product MACs** or **matched nominal matrix-product compute**.
- Do not call it matched total inference FLOPs, exact executed FLOPs, equal hardware cost, or equal latency.
- The graph-dependent encoder mode accounts for graph-dependent flag projection and adjacency aggregation, but does not make all model work graph-dependent. The matrix-product counter omits operations including (as documented in Cycle 008) bias/residual additions, LayerNorm, SiLU, softmax, masking, masked-mean readout, and memory movement. The implementation's zero-input skip behavior may also affect executed work beyond the graph-dependent encoder terms.
- Report dense-equivalent and graph-dependent encoder figures separately. Do not mix adjacency accumulation additions into MACs.
- Keep parameter counts, training compute, inference MACs, latency, throughput, and peak memory as separate metrics.

Check that the implementation, CLI output, JSON report, tests, and documentation agree. Correct only demonstrated inconsistencies. Add no new cost claims unsupported by source tracing.

## 2. Audit graph generation and BFS labels

Inspect the actual generator and tests. Add deterministic audit tooling/tests where needed; do not silently change the frozen data recipe.

For positive examples, verify:
- source and target are valid and distinct;
- BFS says reachable;
- the stored shortest-path length equals the requested bucket;
- planted paths are not shortened by distractor edges;
- graph has no self-loops or duplicate edges unless explicitly allowed by the current specification.

For negative examples, verify:
- directed in-degree and out-degree sequences match the paired positive when degree-preserving rewiring is claimed;
- BFS confirms the target is unreachable after rewiring;
- rejected rewires and retry exhaustion are recorded rather than silently converted into negatives;
- pair IDs and positive/negative relationships are preserved for auditing.

For all examples, verify:
- labels agree with an independent/recomputed BFS result;
- adjacency and masks are valid;
- active-node counts, edge counts, source/target degrees, reachability, path-length bucket, generation seed, and generator version can be recovered;
- generation is deterministic for a fixed seed and configuration.

Do not assume the implementation satisfies these requirements merely because a function or test has a descriptive name. Trace and test actual behavior.

## 3. Audit split integrity and shortcut risk

Verify the current split definitions and actual generated examples against the established protocol:

**Graph-size generalization**
- Train: 8–16 active nodes; positive path lengths 2, 4, 6, 8 where feasible.
- Validation: 17–23 active nodes; positive path lengths 2, 4, 6, 8.
- Test: 24–32 active nodes; positive path lengths 2, 4, 6, 8.

**Path-length extrapolation**
- Exactly 16 active nodes.
- Train path lengths 2, 4, 6, 8.
- Validation path length 10.
- Test path lengths 12, 14.

**Combined stress**
- Keep separate from both primary slices; use the already documented stress definition. Do not merge its score into primary graph-size accuracy.

Audit:
- reachable/unreachable balance and path-length balance per split;
- sample counts and per-bucket counts;
- duplicate graphs, duplicate queries, and relabelled duplicates across splits;
- paired positive/negative variants crossing splits;
- seed overlap and whether the split generator is deterministic;
- node-slot permutation handling;
- graph-size and degree/statistic distributions that could reveal labels;
- whether train/validation/test examples are regenerated or frozen.

Run a degree/statistics-only shortcut baseline (node count, edge count/density, source out-degree, target in-degree, and global degree summaries) if the existing environment supports it. If it is not currently implemented, implement a deterministic lightweight audit or document a precise reproducible command. Report the result and uncertainty; do not assert “near chance” without measured output. Include adversarial holdout coverage for cycles, distractor branches, high-degree endpoints, and degree-matched graphs with differing reachability, or mark each missing item as a blocker.

Do not move examples between splits to improve results after observing labels or model performance.

## 4. Freeze model and compute configuration

Create a machine-readable manifest (JSON or TOML) that records:
- schema version and cycle number;
- FFHQ base commit SHA;
- generator/data schema version;
- model family and exact config for each of the three candidates above;
- parameter counts and the exact cost mode/convention;
- 2% matching tolerance and selected search result metadata;
- split definitions and sample-manifest identifiers or hashes;
- seed policy;
- training/evaluation protocol fields from Section 5;
- primary/secondary metrics and success criterion;
- explicit unresolved items and gate status.

Do not invent dataset hashes, sample counts, or seed values. If unavailable, use an explicit `null`/TODO status and identify the command or generation step needed to fill it. The manifest must distinguish **proposed/frozen** values from **measured** values.

Use the exact selected configs above as the default candidate set unless source audit reveals a concrete invalidity. If a candidate is invalid, do not silently substitute another; report the evidence and propose a replacement for review.

## 5. Pre-register training and evaluation protocol

Inspect current training code and CLI capabilities. Produce a protocol that is executable or clearly marks each unimplemented field. It must specify:

### Training
- at least five independent training seeds per architecture;
- identical training examples, validation examples, and data order policy across model families for each paired seed where feasible;
- initialization-seed policy and data-order/augmentation RNG policy, with independent streams documented;
- optimizer, learning rate, weight decay, betas/epsilon, batch size, gradient clipping, training steps/epochs, evaluation interval, and scheduler/warmup policy;
- checkpoint-selection rule using validation only;
- deterministic handling of ties, non-finite loss, failed runs, and early stopping;
- whether training budgets are matched by steps, examples seen, or training compute. Report all relevant quantities; do not imply that equal inference MACs imply equal training cost;
- all three model families receive the same graph information and labels.

Do not select optimizer or schedule values by running an unregistered pilot in this cycle. Derive proposed values from existing code and documented implementation behavior, and label any unvalidated choice as provisional. If a critical training field cannot be specified from the current implementation, report it as a blocker rather than guessing.

### Evaluation
- Primary metric: binary accuracy on the graph-size test slice (24–32 active nodes; path lengths seen during training).
- Secondary metrics: reachable accuracy, unreachable accuracy, per-size bucket, per-path bucket, path-length extrapolation, combined stress, adversarial holdout, and accuracy-versus-compute.
- Keep CLRS-30 separate; it is not part of this cycle.
- Freeze thresholds, tie-breaking, aggregation, and checkpoint-selection rules before final test access.
- Evaluate all seeds on the same frozen examples.
- Preserve per-seed and per-example predictions so paired analysis can be reproduced.

### Statistical decision rule
Retain the provisional criterion already in the research protocol:
- at least +5 percentage points mean paired accuracy for CLN-0 over each neural baseline;
- 95% interval for each paired difference entirely above zero;
- at least five independent seeds;
- generator/oracle, leakage, and shortcut checks pass.

Specify a hierarchical/clustered bootstrap or mixed-effects method that accounts for both seed and example variation. State the resampling unit and interval method. Do not treat all seed-example predictions as independent. Report raw per-seed scores and intervals even if the criterion fails.

## 6. Required artifacts

Create or update appropriate files in FFHQ (paths are suggestions, not restrictions):

1. Versioned machine-readable experiment manifest.
2. Human-readable frozen protocol explaining all choices and unresolved blockers.
3. Dataset audit command/report schema with per-split counts, class/path buckets, graph statistics, duplicate/leakage checks, and seed provenance.
4. Training-run report template capturing exact command, commit, config, seed, environment, train/validation curves, selected checkpoint, compute, and failures.
5. Evaluation report template with per-seed/per-slice metrics, paired differences, uncertainty, and raw prediction artifact references.
6. `LOOP.md` update recording Cycle 009 processed only after the work is committed, with the exact research instruction SHA. Preserve the existing state format and unrelated history.

Keep generated large datasets and checkpoints out of Git unless the repository's existing policy explicitly tracks them. Commit compact manifests, scripts, summaries, and hashes.

## 7. Tests and dry-run validation

Add deterministic tests for any audit/manifest functionality. At minimum:
- manifest parses and validates required keys/types;
- each model config matches the intended architecture and cost metadata;
- no config is silently altered during serialization/deserialization;
- split definitions and bucket boundaries match the protocol;
- audit detects an intentionally duplicated graph/query and a paired-variant split leak;
- audit catches an incorrect positive path-length label and an unreachable negative mislabeled as reachable (or vice versa);
- deterministic generation/audit summaries reproduce for the same seed;
- incomplete manifest fields remain explicitly incomplete, not defaulted to fabricated values.

Run only essential checks:
- relevant K2 data/model/cost tests;
- new manifest/audit tests;
- a deterministic small dataset audit/dry run;
- a CLI help/manifest validation check if applicable.

Do not run training, model fitting, pilot experiments, OOD tests, or final test evaluation.

## Acceptance criteria

Cycle 009 is ready for review only when:

1. The exact FFHQ base and research instruction SHA are recorded.
2. Cycle 008 cost semantics and selected candidate are represented accurately, without a total-FLOP equivalence claim.
3. Generator/oracle behavior is traced and audited with reproducible evidence.
4. Split definitions, balance, leakage, duplicates, and seed provenance are reported; unresolved gaps are explicitly marked.
5. A machine-readable manifest records the candidate configurations and all protocol fields without fabricated values.
6. Training/evaluation/statistical rules are explicit and test-set access is prohibited.
7. Audit tooling and deterministic tests pass in the reported environment.
8. Required artifacts and exact reproduction commands are committed.
9. Sarvam reports what could not be run because the sandbox lacks Rust/GPU support; the user-run Windows Rust output remains the authoritative implementation test evidence.

**This cycle does not authorize the pilot.** Cycle 010 must be a separate review/authorization step after the user supplies raw Rust test output for the exact FFHQ commit and Cycle 009 artifacts have been inspected. No model training or OOD/test evaluation before that approval.

## Commands and report

Sarvam must provide exact commands for the audit, manifest validation, and relevant tests, plus:
- full implementation commit SHA and parent;
- files changed;
- exact FFHQ base SHA;
- cost formula/convention cross-check;
- dataset audit summary and artifact paths;
- split/sample counts and balance;
- duplicate/leakage/shortcut findings;
- manifest and protocol paths;
- unresolved blockers;
- tests actually executed and their environment;
- commands the user must run on Windows;
- explicit statement that no training/pilot/OOD/test evaluation was run.

The user should paste raw Windows output into `instructions/FFHQ_TEST_REPORT_TEMPLATE.md` or the new report template, including the exact FFHQ commit checked out.
