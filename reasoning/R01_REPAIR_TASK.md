# R01 Minimal Pilot — Correctness Repair Task

**Status:** AUTHORIZED — pending implementation and evidence  
**Authorization date:** 2027-01-01  
**Implementer:** Sarvam  
**Research owner:** ChatGPT  
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs  
**Frozen specification:** [R01_MINIMAL_PILOT.md](R01_MINIMAL_PILOT.md)  
**Prior implementation/run record:** [R01_MINIMAL_PILOT_TASK.md](R01_MINIMAL_PILOT_TASK.md)  
**Audit basis:** [R01_REPORT_AUDIT.md](R01_REPORT_AUDIT.md)

> This is a separate corrective task. The original R01 implementation/run task remains historically complete as an experiment; its acceptance review remains open. This task does not authorize a new benchmark, new domain, architecture expansion, or full retraining.

## 1. Objective

Correct the implementation and evaluation defects identified in the source-level audit while preserving the frozen R01 task. Establish that:
1. The action executor implements the written action contract.
2. The trace verifier independently enforces that contract.
3. Teacher targets and model inputs do not depend on opaque IDs or arbitrary term ordering.
4. Baselines and evaluation denominators are accurately represented.
5. Reproducibility artifacts and test evidence are committed.

The implementation belongs in `alphamax7/ffhq-diffusion-rs`. This research repository records the task, evidence, decisions, and status; it is not the location for Rust implementation code.

## 2. Constraints

- Preserve the frozen R01 specification. Do not weaken or silently amend its action rules to match existing code.
- Keep the repair limited to R01 correctness, invariance, evaluation accounting, and reporting.
- Do not enlarge the dataset/model, add another domain, introduce search, or start on-policy training.
- Keep old run results as historical evidence. Never merge old and corrected results into one result set.
- Do not claim a fix, test, run, or artifact exists without inspecting or executing it.
- Work on a dedicated implementation branch. Do not force-push or overwrite unrelated work.
- The independent verifier must not delegate legality or replay to the production executor.
- Opaque IDs are pointers only; never use their numeric values as model-visible features or semantic tie-break information.

## 3. Phase A — Repair action semantics and independent verification

Inspect the R01 implementation, especially:
- `src/r01/equation.rs`
- `src/r01/solver.rs`
- Action execution, trace verification, and existing tests.

### A1. Correct `ScaleBothSidesByReciprocal`

The selected term must:
- be a variable term;
- be on the left;
- have a nonzero coefficient; and
- be the only variable term in the entire equation, counting both sides.

Constants may remain on either side. The existing `left.len() == 1` check is not the specification.

Required regression cases:

| Equation | Selected term | Expected legality |
|---|---|---|
| `2x + 3 = 7` | left `2x` | Legal |
| `2x = x + 3` | left `2x` | Illegal |
| `2x + 3 = 7 + 4` | left `2x` | Legal |
| `3 = 2x + 7` | right `2x` | Illegal |

Check that reciprocal scaling applies to every coefficient on both sides using exact rational arithmetic.

Implement the rule separately in the executor and verifier. The verifier must not call the executor's legality function or simply reuse its transition implementation.

### A2. Recheck all action contracts

Add or confirm tests for:
- `CombinePair`: same side and same kind, cancellation to zero, invalid IDs, invalid pair types.
- `MoveTerm`: correct side change and coefficient negation.
- `ScaleBothSidesByReciprocal`: all preconditions and exact rational behavior.
- `Stop`: only valid canonical terminal equation; reject premature or malformed termination.

Include trace replay and corrupted-trace cases. A final correct root substitution must not excuse an earlier illegal action.

## 4. Phase B — Remove opaque-ID and ordering dependence

Inspect:
- `first_same_kind_pair`;
- teacher-target generation and `acceptable_mask`;
- candidate enumeration;
- `candidate_features`;
- model scoring and permutation tests.

### B1. Make teacher targets ID-independent

A canonical teacher choice must be determined by observable semantic properties, not numeric opaque IDs.

When multiple candidate actions yield the same semantic successor, allow them as equivalent acceptable targets. When their semantic effects differ, choose deterministically from observable semantic properties (including side, term kind, coefficients, and ID-free successor state).

Do not declare actions across different term kinds equivalent merely because their coefficient pairs match.

### B2. Make pair features symmetric

`CombinePair` is commutative. Swapping its two term arguments must not swap distinct feature slots or otherwise change the semantic candidate representation. Preserve correct execution-argument mapping.

### B3. Test end-to-end invariance

Across term-order permutations and opaque-ID reassignment, test:
- state encoding;
- candidate feature rows;
- teacher acceptable masks;
- candidate logits/scores;
- selected semantic actions;
- ID-free successor states; and
- full rollout behavior.

Map IDs between equivalent presentations before comparing semantic actions. Testing only pooled state embeddings or action-type sequences is insufficient.

## 5. Phase C — Baselines and metric denominators

### C1. Resolve baseline duplication

The current `handwritten_policy` aliases `reference_next`. Either implement and test a genuinely separate balancing policy, or report the two names as one shared policy and remove the claim of independent baseline confirmation. Do not disguise a function alias as an independent baseline.

### C2. Make every denominator explicit

The current binary evaluates teacher accuracy on the first 2,000 of 38,321 training teacher pairs and training rollout on the first 500 of 5,000 training equations.

Either evaluate the full relevant split or label every subset precisely, documenting:
- exact sample count;
- selection method/order;
- denominator; and
- whether the metric is a prefix/subset or full-split result.

For each model and seed, distinguish teacher-forced evaluation from closed-loop rollout and report counts for:
- teacher examples and correct predictions;
- rollout equations and presentations;
- valid solves;
- invalid actions;
- budget-outs; and
- premature stops.

The four test presentations still count as one test equation for the primary metric, and all four must succeed.

## 6. Phase D — Reproducibility artifacts

Generate and commit the complete `r01_results.json` (or a clearly documented replacement) to the implementation repository.

It must contain:
- frozen configuration and PRNG seed;
- split sizes, generation attempts, rejection counts, and manifest hashes;
- raw and accepted net-variable-coefficient histograms;
- reference and random baseline results;
- handwritten baseline results, or an explicit alias declaration;
- model seeds and hyperparameters;
- teacher-forced denominators, correct counts, and accuracy;
- rollout denominators and outcome breakdowns;
- all four-presentation consistency results; and
- test command/results metadata.

Preserve full raw/accepted histogram data, not just rejection totals. Capture actual test output or link to reproducible CI evidence. A prose statement that tests passed is not sufficient evidence by itself.

## 7. Phase E — Validation gate and small fit diagnostic

Do not run the fit diagnostic until Phases A–D pass.

First run the focused regression, verifier, semantic-invariance, baseline, and reporting tests. Then run the existing R01 test suite and record exact commands and outputs.

After those gates pass, run the small 100-state teacher-set fit diagnostic for both the ordered MLP and set encoder. Record:
- exact 100-state selection and number of teacher examples;
- unique states and teacher-label ambiguity;
- seed and complete hyperparameters;
- training loss/accuracy curve;
- final training accuracy; and
- whether near-perfect teacher-set accuracy is reached.

This is diagnostic only. It is not a new benchmark result or evidence of general reasoning. Do not begin full retraining, DAgger/on-policy data collection, off-trajectory expansion, or architecture changes as part of this task.

If any correctness gate fails, document the failure and stop before the fit diagnostic.

## 8. Required deliverables

1. Corrected implementation and regression tests in `alphamax7/ffhq-diffusion-rs`.
2. End-to-end opaque-ID/term-order invariance tests.
3. Correct baseline disclosure and explicit evaluation denominators.
4. Committed complete machine-readable results and test evidence.
5. Updated `R01_MINIMAL_PILOT_REPORT.md` that separates historical second-run values from any corrected diagnostic/results.
6. Updated audit/evidence and programme status in `unknown-xenon-star/ai_research`.
7. A final handoff listing changed files, commands, actual test outcomes, commit hashes, remaining defects, and whether the fit diagnostic was reached.

## 9. Acceptance criteria

R01 acceptance remains **OPEN** until all of the following are evidenced:
- scaling legality matches the frozen contract in both executor and independent verifier;
- action contract and corrupted-trace tests pass;
- teacher targets are independent of opaque numeric IDs;
- pair candidate features are symmetric;
- complete candidate/model action behavior passes ID/term-order invariance tests;
- the handwritten baseline is genuinely independent or correctly disclosed as an alias;
- all metric denominators and subset selection are explicit;
- machine-readable results and full histogram artifacts are committed;
- test evidence is reproducible and tied to exact commits.

The 100-state fit diagnostic is the next gated experiment after correctness acceptance. Its success or failure does not by itself close the broader research question.

## 10. Handoff protocol

Do not mark this task complete from a partial patch or a report edit alone. Update this document's status only after reviewing the implementation commit, tests, result artifacts, and report consistency.

**Current state:** Authorized; implementation and validation evidence pending.
