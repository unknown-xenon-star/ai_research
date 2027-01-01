# R2-01 Research Review and R2-01B Corrective Task

**Date:** 2027-01-01  
**Implementation repository:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs), branch `r2-00`  
**Reviewed implementation head:** `890130acc12100e2130810a344f3ce514a5cf068`  
**R2-00 closeout commit:** `59dffc0`  
**Evidence:** `R2_01_REPORT.md`, `R2_01_IMPLEMENTATION_PLAN.md`, `R2_01_TEST_OUTPUT.txt`, `r2_01_results.json`; and the R2-00 artifacts on the same branch.

## 1. R2-00 closeout — verified

The implementation report identifies R2-00 Phase 0 closeout at commit `59dffc0`. The branch contains:
- `R2_00_REPORT.md`
- `R2_00_TEST_OUTPUT.txt`
- `r2_00_results.json`
- `R2_00_IMPLEMENTATION_PLAN.md`

The report and captured output record 16/16 tests passing. The uploaded `r2_00_results(1).json` was compared byte-for-byte with the committed `r2_00_results.json`; they match exactly (7,132 bytes). The captured output and report contain the same manifest digests, including the entailment adversarial digest.

**Decision:** R2-00 implementation evidence closeout is complete. This review accepts the recorded bounded evidence with its stated provenance and limitations; it is not a fresh source-level audit or an independent rerun.

## 2. R2-01 implementation — what is present

The implementation branch has advanced beyond R2-00. Its current head is `890130acc12100e2130810a344f3ce514a5cf068`, whose commit message records the R2-01 implementation. The branch contains the R2-01 report, plan, test output and machine-readable results.

The report records:
- Exact rational expression AST: constants, negation, addition, subtraction, multiplication and division.
- Opaque node handles; local reductions; explicit rejection of division by zero.
- Independent checker and corruption tests.
- Deterministic train/validation/structural/compositional/depth/adversarial splits: 10,000 train and 1,000 in each of five evaluation splits.
- Zero reported leakage counters.
- A width-12 tree encoder with 3,108 parameters, trained with three seeds.
- 15/15 tests passing in the captured Linux sandbox run.

The learned model's teacher-forced validation agreement with one reference ordering is 85.5%, 86.0% and 85.5% for seeds 1–3. The report also records that an untrained probe scores 73.5%. These are imitation metrics, not proof of reasoning.

## 3. Critical finding — the R2-01 action schema is saturated

The R2-01 report's §8 identifies a decisive flaw:

- `ReduceNode` is legal only when its immediate children are constants, and every such reduction is valid and preserves the expression value.
- `Stop` is legal only when the root is a constant.
- Therefore every legal candidate is a valid target.
- The set-valued objective is identically zero: `-log(sum(target probabilities)) = -log(1) = 0`.
- Reference, heuristic, random-legal and learned policies all solve 100% of all six splits.

Consequently, the 100% rollout score is a property of the action schema, not evidence that the learned model selected good actions. The policy benchmark cannot discriminate between a trained model and random legal play. The report is correct to disclose this; the result must not be presented as a successful learned-reasoning demonstration.

The implementation also reports 85–86% teacher-forced agreement with one arbitrary reference order. Because multiple reduction orders are equally valid, this is not an accuracy measure for mathematical correctness.

## 4. Gate assessment

| Area | Review decision |
|---|---|
| Exact expression semantics | Pass on the reported tests/evidence |
| Executor and independent checker | Pass on the reported tests/evidence |
| Opaque IDs and information boundary | Pass on the reported tests/evidence |
| Deterministic dataset and leakage audit | Pass on the reported tests/evidence |
| Meaningful learned action selection | **Not demonstrated** — benchmark saturation makes the rollout metric non-discriminative |

**Overall R2-01 status: implementation complete; research acceptance BLOCKED on the learning/evaluation objective.** This is not an implementation failure of the exact evaluator or checker. It is a benchmark-design failure relative to the programme's goal of measuring learned action selection.

## 5. Corrective direction

Preserve the exact expression evaluator and its independent checker as the semantic foundation. Add a carefully bounded class of *valid but non-progressing or costly* actions so that legal actions are not all equally good under a declared finite-budget objective.

A minimal candidate is a reversible commutative-child swap on `Add` and `Mul` nodes. It preserves exact value but does not reduce the number of remaining operators; repeated swaps can consume the action budget. Keep `ReduceNode` as a progress action. Define the target set as all actions that make strict progress toward the declared goal, not one arbitrary left-to-right teacher action. `Stop` remains valid only at a constant root.

This is a bounded repair proposal, not a claim that commutative swaps alone create deep reasoning. The implementation task must first validate that the resulting benchmark is actually discriminative. If the random-legal baseline remains near-perfect, revise the action design rather than tuning the test distribution to manufacture a gap.

## 6. Required R2-01B acceptance criteria

R2-01B must:
1. Preserve exact rational semantics and independent trace checking.
2. Add at least one explicitly specified, semantics-preserving action that can waste budget without advancing the goal.
3. Define the goal, progress measure, action budget and set-valued target mathematically before training.
4. Ensure target sets include all equally good progress actions and exclude non-progress actions; do not impose one arbitrary reduction order.
5. Include adversarial tests for repeated no-op cycles, stale IDs, invalid rewrites, premature stop, post-stop actions, corrupted transitions and budget exhaustion.
6. Keep candidate order and opaque IDs from encoding the target.
7. Use deterministic, versioned, leak-audited splits and at least three training seeds.
8. Report success, valid-transition rate, target-set action accuracy, budget exhaustion, wasted actions, trace length, and verifier acceptance separately.
9. Compare reference, independent heuristic, random-legal and learned policies on identical splits and budgets.
10. Demonstrate a real policy-selection problem before claiming learning progress. As an initial gate, random-legal must be materially below the reference/heuristic on at least one sealed evaluation split; learned must outperform random-legal on that split across seeds, with the effect reproduced on a separate confirmatory seed or split. Do not use 100% completion alone as evidence.
11. Keep R2-01's saturated results and historical report intact; document the corrective experiment separately.
12. Stop and report a design failure if no discriminative task is obtained. Do not proceed to R2-02 or scale the model to hide the benchmark defect.

## 7. Status and next action

- R2-00: implementation evidence closeout complete and reviewed.
- R2-01: implementation complete; core semantics/checker/dataset evidence accepted provisionally; learned-action-selection claim not accepted because the action space is saturated.
- R2-01B: corrective task authorized by this review as the next bounded experiment.
- R2-02: remains blocked until R2-01B establishes a non-saturated, independently verifiable policy-selection benchmark and receives review.

See [R2_01B_SARVAM_IMPLEMENTATION_TASK.md](R2_01B_SARVAM_IMPLEMENTATION_TASK.md) for the executable task contract.
