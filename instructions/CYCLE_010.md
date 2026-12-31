# Cycle 010 — final experiment, evidence review, and research closeout

<badge>FINAL CYCLE — no Cycle 011 is planned</badge>

**Target implementation:** `alphamax7/ffhq-diffusion-rs`, branch `main`  
**Research repository base:** `befa48e3f7f60220884efb408ec0db333ca2801c` (Cycle 009 instruction commit)  
**Expected FFHQ starting point:** Cycle 009 implementation commit `c1605315d7caf9f013843d0bc3f725e9b9c5af33`; verify the current full `main` SHA before editing.  
**Purpose:** resolve remaining audit/protocol blockers, run the pre-registered comparison if and only if readiness gates pass, and publish a final evidence-based conclusion.  
**Finality:** This is the last planned implementation/research cycle. Do not create or request Cycle 011. If a required gate cannot be satisfied, close the project as **inconclusive / not demonstrated**, documenting the blocker rather than silently extending the project or lowering standards.

## Objective

Complete the K2 research investigation of whether CLN-0 has an OOD directed-reachability advantage over a Looped Transformer and a non-recurrent Deep Transformer at matched **dense-equivalent matrix-product MACs**.

The final deliverable is a reproducible research record: verified code revision, frozen data and protocol, audit evidence, per-seed training/evaluation outputs, statistical analysis, limitations, and a conclusion that matches the evidence.

Sarvam is authorized to edit the entire FFHQ repository where justified. Preserve unrelated functionality where practical. Do not weaken/delete tests, alter labels to improve scores, tune on test data, or change the registered protocol after observing comparative results.

## 0. Establish state and verify prior evidence

1. Fetch the full current FFHQ `main` SHA and inspect commits after `c1605315d7caf9f013843d0bc3f725e9b9c5af33`. Record exact base and parent relationships.
2. Read `LOOP.md`; verify Cycle 009 was processed and that the stored research SHA matches the Cycle 009 instruction commit `befa48e3f7f60220884efb408ec0db333ca2801c`. Correct the state only if evidence establishes a mismatch.
3. Review the Cycle 009 artifacts and raw Windows test report. The reported 58/58 targeted tests are provisional until tied to an exact checked-out FFHQ SHA and raw user-run output.
4. Verify that the full-suite BPE failure (vocabulary 272 vs expected 300) is still the known unrelated failure. Do not modify BPE in this cycle unless a demonstrated K2 dependency requires it; document it separately.
5. Never claim Rust/GPU execution by Sarvam if the environment lacks those capabilities. User-run Windows Rust output is authoritative for Rust test evidence.

## 1. Resolve Cycle 009 audit blockers before training

### 1.1 Exact duplicate/isomorphism candidates

Cycle 009 reported three training-split relabelled-duplicate candidates based on 1-WL fingerprint collisions. A 1-WL collision is not proof of graph isomorphism.

- Implement or use an exact directed, source/target-colour-preserving graph-isomorphism check.
- Determine whether each candidate is an actual duplicate query under node relabelling.
- Distinguish exact duplicates, 1-WL false positives, and same graph/different query cases.
- Preserve an audit artifact with candidate IDs, exact verdicts, and method/version.
- Do not remove or move examples after inspecting model results. If true duplicates exist within training, report their frequency and decide the handling rule before any training. Cross-split leakage is a hard blocker.

### 1.2 Dataset provenance and integrity

Persist a deterministic audit report for every split:
- actual sample counts and reachable/unreachable counts;
- path-length and active-node bucket counts;
- edge counts/density and source/target degree summaries;
- generator version, split seed, per-split generation seed, and dataset hashes;
- BFS label/path-distance consistency;
- duplicate graph/query and paired positive-negative leakage checks;
- deterministic regeneration result;
- audit command, commit SHA, schema version, and environment.

Fill manifest values only from measured artifacts. Do not invent null fields. If a value cannot be recovered, mark it unresolved and explain why.

### 1.3 Adversarial holdouts

Create deterministic, frozen evaluation slices for:
- directed cycles and cycle distractors;
- distractor branches that do not change the correct reachability label;
- high-degree source/target endpoints;
- degree-matched reachable/unreachable pairs.

Document construction and BFS verification. Keep these separate from the primary test slice. If valid holdouts cannot be generated without changing the registered task, record the missing coverage and restrict the final claim accordingly.

### 1.4 Shortcut baseline

Verify the Cycle 009 degree/statistics-only baseline. Record features, classifier, fitting split, evaluation split, seed, and uncertainty. The reported 50% scores must be tied to the actual command and report. Do not treat a single point estimate as proof that shortcuts are absent.

**Readiness gate A:** no cross-split duplicate or paired-variant leakage; BFS and path-length labels correct; deterministic data and provenance available; shortcut/adversarial coverage either measured or explicitly bounded. If any integrity failure remains, stop before model training and close as inconclusive.

## 2. Freeze and validate the final model comparison

Use the Cycle 008 selected candidates unless a concrete source-level defect invalidates one. Do not retune them based on test results.

| Model | Frozen configuration | Parameters | Dense-equivalent MACs/example |
|---|---|---:|---:|
| CLN-0 | d=16, K=8, heads=2, cycles=14, ff=32, enc_hops=2 | 6,593 | 755,216 |
| Looped Transformer | d=16, heads=2, cycles=7, ff=32, enc_hops=2 | 3,329 | 755,216 |
| Deep Transformer | d=16, heads=2, layers=7, ff=32, enc_hops=2 | 16,257 | 755,216 |

The reported search found 1,094 feasible triples within 2%, with this selected triple at 0.0000% nominal deviation. Convention: 1 MAC = 2 nominal FLOPs, or 1,510,432 nominal FLOPs/example.

Use only these terms:
- **matched dense-equivalent matrix-product MACs**
- **matched nominal matrix-product compute**

Do not claim matched total inference FLOPs, equal executed operations, equal latency, equal throughput, or equal hardware cost. Disclose omitted operations and zero-input skip behavior. Report parameter count, inference MACs, training compute, wall-clock, throughput, and memory separately where measurable.

Verify all three models receive identical graph inputs, labels, masks, and data splits. Verify the selected configurations serialize/deserialize without change and the cost report reproduces the stated values.

## 3. Finalize training protocol before opening test data

Create a versioned, immutable final manifest and protocol snapshot before training. Hash the manifest and dataset artifacts. Record all changes from Cycle 009 with reasons. After this point, no changes to model configs, splits, metrics, thresholds, seeds, or checkpoint rules based on comparative outcomes.

### Training design

- At least five independent training seeds per model family. Prefer the same predeclared seed list across architectures for paired comparison.
- Use identical training and validation examples and paired data-order seeds across families wherever feasible.
- Separate and document initialization RNG, data-order RNG, and any augmentation RNG.
- Use the existing optimizer/training settings only if their exact values and semantics are confirmed in source. Record optimizer, LR, weight decay, betas, epsilon, batch size, gradient clipping, steps, evaluation interval, scheduler, and warmup. Do not fill unknown values by guess.
- Training budget must be explicit. Report examples seen, optimizer steps, estimated training MACs if supportable, wall-clock, and hardware. Equal inference MACs do not imply equal training cost.
- Save checkpoints and training/validation curves. Select each run's checkpoint by the predeclared validation metric; deterministic tie-break: earliest step among equal validation scores. Test data must not participate in selection.
- Record non-finite runs, crashes, and failed seeds; do not silently replace them. A replacement seed is allowed only under a predeclared failure rule and must be reported.
- Preserve best and final checkpoint metadata and per-run command lines.

If the current training implementation cannot perform validation-based checkpoint selection or cannot preserve reproducible per-seed runs, implement and test that functionality before training. Do not use final-step weights as a substitute unless that is explicitly justified and frozen before training.

### Evaluation and prediction artifacts

For every seed and every frozen split, persist:
- per-example ID, label, logit/probability, predicted class, and checkpoint ID;
- per-seed accuracy, reachable accuracy, unreachable accuracy, confusion matrix;
- graph-size and path-length bucket metrics;
- path extrapolation, combined stress, and adversarial holdout metrics;
- compute and runtime metadata.

Primary endpoint: binary accuracy on the graph-size test slice (24–32 active nodes; path lengths represented in training). Secondary endpoints: reachable/unreachable accuracy, per-size bucket, per-path bucket, path-length extrapolation, combined stress, adversarial holdouts, and accuracy versus compute.

Keep CLRS-30 separate and do not use it to tune this experiment. Report it only if a separately specified evaluation is actually performed.

### Test-set access order

1. Complete audit and protocol freeze.
2. Train using training data; use validation only for checkpoint selection.
3. Record/hash checkpoints and validation selection results.
4. Only then run the frozen primary test and secondary OOD slices once per selected checkpoint.
5. Do not inspect test results and then alter the model, data, or protocol. Any implementation bug discovered after test access must be disclosed; affected confirmatory results become exploratory and cannot be used to claim preregistered success.

**Readiness gate B:** manifest/protocol immutable and hashed; all critical training fields specified; checkpoint selection validated; test access guard verified; prediction artifact pipeline tested on synthetic/dry-run data without reading the real test set.

## 4. Statistical analysis and decision rule

Retain the predeclared provisional success criterion:
- CLN-0 exceeds **each** neural baseline by at least 5 percentage points in mean paired primary accuracy;
- the 95% interval for each paired difference is entirely above zero;
- at least five valid independent seeds per architecture;
- data integrity, leakage, and shortcut gates pass.

Use a two-way clustered/hierarchical bootstrap to account for seed and example variation:
- preserve paired architecture predictions on the same seed/example blocks;
- resample training seeds as clusters and examples as clusters (or use a clearly specified hierarchical bootstrap with seed resampling followed by example resampling within the selected evaluation slice);
- compute the paired accuracy difference for each bootstrap replicate;
- report percentile 95% intervals, number of replicates, RNG seed, and implementation;
- do not treat the seed × example cells as independent observations.

Report raw per-seed metrics, mean/SD, paired differences, intervals, and all failures regardless of outcome. If the bootstrap is unstable due to only five seeds, disclose that limitation and do not overstate precision. Include a sensitivity analysis over seed-only paired differences. No post hoc metric substitution.

A positive result requires both baseline comparisons to satisfy the full criterion. Otherwise report which component failed. A statistically inconclusive result is not evidence of equivalence or proof that CLN-0 has no advantage.

## 5. Final execution stages

This is one final cycle with ordered internal gates, not multiple cycles.

**Stage 1 — integrity and audit**
- Resolve exact-isomorphism candidates.
- Complete provenance, split, label, shortcut, and adversarial audit.
- Commit audit tooling/reports and run deterministic tests.
- If Gate A fails, do not train; prepare final inconclusive closeout.

**Stage 2 — protocol and pipeline**
- Freeze manifest/protocol and hashes.
- Implement/test validation checkpoint selection, prediction export, and test-access guard if missing.
- Run only synthetic/dry-run checks before training.
- If Gate B fails, do not train; prepare final inconclusive closeout.

**Stage 3 — confirmatory training**
- Run the predeclared minimum five seeds for all three models.
- No tuning or early stopping on test data.
- Preserve complete logs, checkpoints, curves, and environment metadata.

**Stage 4 — frozen evaluation and analysis**
- Evaluate primary and secondary slices once under the frozen protocol.
- Produce raw prediction artifacts and statistical analysis.
- Check for failed seeds, non-finite outputs, or data/pipeline defects.

**Stage 5 — final research closeout**
- Update research findings, claims/proof status, procedure, model/representation notes, and final results.
- Clearly separate established implementation facts, measured experimental findings, and hypotheses not supported.
- Include exact commands and hashes to reproduce.
- Update FFHQ `LOOP.md` to mark Cycle 010 as the final processed cycle with the exact Cycle 010 instruction SHA.
- State explicitly that no Cycle 011 is planned.

## 6. Final deliverables

In FFHQ:
1. Final frozen manifest and protocol snapshot with hashes.
2. Exact graph audit and adversarial holdout reports.
3. Training report for every architecture/seed.
4. Per-example prediction files and evaluation reports.
5. Statistical analysis script and output.
6. Final reproducibility README with commit, environment, commands, and artifact locations.
7. Tests for integrity, manifest, checkpoint selection, prediction export, and access guard.
8. `LOOP.md` final state.

In `ai_research`:
1. Final findings and conclusion.
2. Updated claims-and-proof-status document.
3. Final procedure/reproduction instructions.
4. Final proof index and model/cost qualification.
5. Cycle 010 report/closeout with implementation SHA, test evidence, data hashes, result tables, limitations, and explicit terminal status.

Do not commit large checkpoints or datasets unless repository policy explicitly permits it. Store them in a durable external location and record immutable identifiers, sizes, and SHA-256 hashes. If artifact persistence is not available, report that limitation; do not claim reproducibility without the artifacts.

## Acceptance criteria

Cycle 010 is complete only when one of these two terminal outcomes is justified:

### Outcome A — completed experiment
- Gates A and B pass.
- At least five valid seeds per model are trained and evaluated.
- Test predictions and statistical analysis are preserved.
- Results are reproducible from recorded commits, manifests, data hashes, commands, and artifact references.
- Final conclusion applies the registered decision rule without post hoc changes.

### Outcome B — evidence-based inconclusive closeout
- A concrete blocker prevents valid execution or interpretation.
- The blocker is demonstrated with reproducible evidence.
- No confirmatory claim is made from incomplete or contaminated results.
- Remaining uncertainty and the exact reason the hypothesis was not tested are documented.
- The repository is marked closed/inconclusive; no follow-up cycle is silently created.

In either outcome:
- Exact FFHQ and research commit SHAs are recorded.
- User-run Windows test output is attached/referenced and tied to exact code.
- BPE's unrelated 272-vs-300 failure remains separately disclosed.
- No unsupported claim of total-FLOP equivalence is made.
- No data, test, or protocol changes are hidden.
- The final report explicitly states: **Cycle 010 is the final cycle; no Cycle 011 is planned.**

## Sarvam report requirements

Return:
- full FFHQ commit SHA and parent;
- exact Cycle 010 instruction SHA;
- files changed;
- resolved 1-WL candidates and exact-isomorphism results;
- data counts, hashes, provenance, leakage and shortcut audit;
- final frozen configs and compute convention;
- protocol and manifest hashes;
- training commands and all per-seed outcomes, or precise reason training was blocked;
- evaluation commands, prediction artifact hashes, statistical method and results, or precise reason evaluation was blocked;
- tests actually run and environment;
- exact commands for the user to run on Windows;
- final conclusion and limitations;
- explicit confirmation that this is the final cycle and no Cycle 011 is planned.

Do not claim the cycle is complete until the required user-run Rust tests and the final evidence report have been reviewed.
