# R01 Minimal Pilot — Report Audit

**Audit date:** 2027-01-01  
**Reviewed report:** [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)  
**Report blob:** `00154c42a945ac27f972df9b11fdb696e0d1eaa0`  
**Status:** Source-level evidence audit. Implementation authorization is tracked separately in [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md); model-improvement experiments are gated by [R01_MODEL_IMPROVEMENT_PLAN.md](R01_MODEL_IMPROVEMENT_PLAN.md).

## 1. Current report result

This is the amended second run. The first-run values (14 tests and 0.98–0.99 teacher accuracy) are superseded.

The current report records: 16 integration tests passed; reference and handwritten policies 500/500; random legal 0/500 equations (51/2,000 presentations); ordered MLP 0/500 for each of three seeds; set encoder 0/500 for each of three seeds; teacher-forced accuracy about 0.629 train / 0.619 validation; and 0/2,000 test presentations solved by every learned run.

These are report-recorded results. The Windows test command was not independently rerun during this audit.

## 2. Confirmed specification defect: scaling legality

The frozen spec permits scaling only when the selected term is the sole variable term and is on the left. Constants may remain on either side; no other variable may remain on either side.

The production `is_legal` in `src/r01/equation.rs` instead requires `state.left.len() == 1` and checks only that this left term is a nonzero variable. It:
- incorrectly rejects `2x + 3 = 7`, where the selected term is the only variable term;
- incorrectly accepts scaling in `2x = x + 3`, where another variable remains on the right.

The independent verifier in `src/r01/solver.rs` repeats the same precondition error. It is separately coded, but does not independently enforce this part of the written contract.

Counterexample: start with `2x = x + 3`; scale the left term first, then move the right-side variable to the left, combine, scale and stop at `x = 3`. The executor and verifier accept the first scale, and final substitution succeeds, although that first action violates the specified precondition. Existing tests do not cover the case. One hand-case test also rejects scaling `2x + 3 = 7`, contrary to the stated precondition.

**Consequence:** the current 16-test result does not establish full action-contract conformance or that every verifier-accepted trace obeys the task specification.

## 3. Confirmed hidden-ID dependence in canonical teacher targets

In `src/r01/solver.rs`, `first_same_kind_pair` compares sorted coefficient pairs, then breaks equal coefficient-pair ties by numeric IDs.

When a left side contains a variable pair and a constant pair with the same coefficient pair (for example, both are `(-2, -1)`), the two actions have different semantic effects. The lower-ID pair wins. Reassigning opaque IDs can change the canonical action while leaving the mathematical equation unchanged.

`src/r01/run.rs` accepts only candidates whose successor has the same ID-free signature as the reference successor. Combining the variable pair and combining the constant pair gives different signatures, so these cross-kind alternatives are not accepted as equivalent. Because IDs are not model inputs, the teacher target can depend on hidden information.

The report's assertion that equal coefficient pairs are semantically equivalent is true only when the terms also have the same kind.

## 4. End-to-end permutation/ID invariance is not established

The candidate generator sorts combine arguments by ID. `candidate_features` then puts the first and second referenced terms into separate feature slots in that ID order. Reassigning IDs can therefore swap the pair feature slots, despite combine being commutative.

The set encoder's state pooling is order-invariant, but the complete policy also consumes candidate rows. The existing invariance test checks `state_set`, not candidate-row invariance or policy logits/actions. The reported permutation-consistency metric compares only action-type sequences, not semantic action choices.

**Consequence:** the report establishes invariance of the pooled state representation, not full policy equivariance to ID reassignment and term permutation.

## 5. Baseline independence

`handwritten_policy(state)` directly returns `reference_next(state)`. These are the same action-selection function, not two independently implemented strategies. The result still demonstrates that one deterministic balancing strategy solves this dataset, but the table should not be read as two independent baseline confirmations.

## 6. Reporting/evidence gaps

1. **Train teacher accuracy:** `src/bin/r01_pilot.rs` measures it on `train_pairs[..2000]`, although there are 38,321 train pairs. The report does not label the 0.629 result as a first-2,000-prefix metric.
2. **Train rollout:** the binary evaluates only `ds.train.equations[..500]`, not all 5,000. The report's 0/500 should say this is the first 500.
3. **Missing JSON:** `r01_results.json` is claimed as the machine-readable record, but it is absent from the current implementation-repository Git tree. The JSON writer also omits the full raw/kept net-`A` histograms printed by the CLI.
4. **Aggregate audit:** the report gives zero-net counts and distinct aggregate counts, but not the full raw and accepted net-`A` histogram values.
5. **Test evidence:** 16 passes are reported with a command, but no captured stdout or CI run is linked. Treat this as reported, not independently reproduced.

## 7. Additional model-source findings (follow-up review)

A follow-up inspection of `src/r01/policy.rs` and `src/r01/features.rs` found further risks. These are source-level observations and testable hypotheses, not established causes of the reported collapse.

### 7.1 Set encoder omits group cardinality

The set encoder computes one mean embedding for each of the four side/kind groups. The group count is used only to divide the sum; it is not passed to the scorer. Repeating an identical term therefore leaves that group's mean unchanged. This loses multiplicity information, despite the split deliberately shifting from one/two terms per bucket in train/validation to three per bucket in test. The ordered representation can show slot presence but is sensitive to term/ID order.

### 7.2 The probability surrogate can weaken the learning signal

The current loss is `1 - q`, where `q` is the total softmax probability assigned to acceptable candidates. For this objective, gradients shrink with `q` as `q` approaches zero. Thus a model that initially assigns almost no probability to the teacher target can receive a very weak correction. This does not prove the loss caused the observed plateau, but a stable multi-positive negative log-likelihood, `logsumexp(all logits) - logsumexp(acceptable logits)`, is a concrete controlled comparison. Its implementation requires numerically stable autograd support and gradient tests.

### 7.3 Candidate ranking may need candidate-conditioned set context

The scorer combines each candidate row with a global pooled state vector. The canonical teacher sometimes selects one pair by ranking it against other same-kind pairs. Test whether the current mean-only context carries enough information for that comparison. If not, add a compact candidate-conditioned set interaction rather than simply increasing hidden width.

The detailed, gated experiment sequence is in [R01_MODEL_IMPROVEMENT_PLAN.md](R01_MODEL_IMPROVEMENT_PLAN.md). It may begin only after the corrective task's acceptance gates and 100-state fit prerequisite.

## 8. Root cause and next decision

The report's state-encoding explanation remains a hypothesis. The evidence does not isolate whether the learned failure is due to hidden-ID-dependent labels, candidate feature order, pooled-count loss, optimization/framework-gradient behavior or insufficient fitting.

The proposed 100-state overfit check is useful only after the target labels and candidate interface are made ID-invariant.

Recommended order: follow the currently authorized [R01 corrective task](R01_REPAIR_TASK.md), then the conditional [R01 model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md). The original experiment's root cause remains undetermined;
1. Correct scaling legality independently in executor and verifier; add tests for constants on the left and a second variable on the right.
2. Make teacher-target tie-breaking independent of opaque IDs when semantic effects differ; make pair features symmetric; test complete candidate features and policy actions under ID relabeling and term permutation.
3. Clarify subset denominators, preserve the result JSON/full aggregate histograms, capture test output, and either implement a distinct handwritten baseline or describe the duplicated policy as one baseline.
4. Then perform the small teacher-set overfit check before considering off-trajectory evaluation or on-policy training.

**Authorization update (2027-01-01):** The bounded corrective task [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md) is authorized and pending implementation/evidence. The separate [model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md) is authorized only after correctness acceptance and the 100-state fit prerequisite. The run remains complete as an experiment; full action-contract and model-input invariance acceptance remain open.
