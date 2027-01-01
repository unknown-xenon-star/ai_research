# R01 Learned-Model Improvement Plan

**Status:** AUTHORIZED AFTER R01 CORRECTNESS GATE — design and experiment protocol  
**Date:** 2027-01-01  
**Model under study:** R01 candidate-action policies in `alphamax7/ffhq-diffusion-rs`  
**Prerequisite:** All acceptance gates in [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md) must pass first.  
**Current result:** The amended run reports 0/500 test equations solved by every learned seed and teacher-forced accuracy around 0.629/0.619. These are historical reported values, not a new run.

## 1. Goal

Improve the learned R01 policy's ability to select valid, semantically correct equation transformations, especially on the held-out structural case with three terms in each side/kind bucket.

Do not increase model size first. The immediate objective is to determine whether the current policy can learn its teacher at all, then repair the objective and representation with small, attributable experiments.

This is a narrow R01 model-improvement programme, not evidence of general intelligence or permission to expand the benchmark.

## 2. Additional source-level findings

These findings come from inspection of the current implementation source; they are hypotheses about the observed learning failure until tested.

### 2.1 Set pooling discards group cardinality

In `src/r01/policy.rs`, the set encoder groups terms into left-variable, left-constant, right-variable and right-constant pools. Each pool is the sum of term embeddings divided by the group count (a mean). The count is used as a divisor but is not itself supplied to the scorer.

Consequently, repeating an identical term does not change that group's mean embedding. The encoder can therefore lose multiplicity information required for equation transformations.

This matters directly to the split design: train/validation use 1–2 terms per bucket, while test uses exactly 3 terms per bucket. The model needs to know how many terms exist in each group, not only their average embedding.

The ordered view has six slots per side and can represent the test size, but its order is ID-derived and it is not permutation invariant.

### 2.2 The current probability loss can have weak gradients at the wrong answer

In `src/r01/policy.rs`, training uses:

`q = sum(softmax(logits)[acceptable candidates])`  
`L = 1 - q`

For a candidate logit (z_j), this objective's gradient magnitude is proportional to the acceptable probability mass (q) when (q) is small. If the model assigns almost no probability to the target set, the signal can become very small precisely when a strong correction is needed.

The report records a similar loss around 0.389 across all six runs and nearly identical teacher accuracy. This does not prove the loss caused the collapse, but it makes the objective a high-priority controlled test.

Use a numerically stable multi-positive negative log-likelihood instead:

`L = logsumexp(all logits) - logsumexp(acceptable logits)`

This maximizes the total probability assigned to the acceptable target set while preserving multiple equivalent teacher actions. Implement the required autograd primitive(s) with gradient and numerical-stability tests; do not use an unstable naive `log(softmax)` calculation.

### 2.3 Candidate ranking needs usable context

The scorer gives each candidate a feature row and combines it with a pooled state context. The reference policy sometimes selects a pair based on its rank among other same-kind pairs. Test whether mean-only context contains enough information to compare candidates. If it does not, add candidate-conditioned access to the term set rather than adding width blindly.

The already-audited pair argument order must be made symmetric during the correctness repair. This plan assumes that fix is in place.

## 3. Improvement sequence

### Gate 0 — Correctness first

Complete and independently verify every item in [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md):
- exact action legality and verifier conformance;
- ID-independent teacher targets;
- symmetric combine candidate features;
- complete policy permutation/ID equivariance tests;
- truthful baseline disclosure;
- explicit metric denominators and committed results.

Do not change the model architecture while this gate is failing.

### Gate 1 — 100-state memorization diagnostic

Use one fixed, recorded subset of 100 unique training teacher states after the correctness repair.

For the corrected existing set encoder and ordered MLP, record:
- number of examples and unique states;
- target-set sizes and any duplicate/conflicting states;
- full training loss curve;
- teacher-set accuracy;
- gradient norms and non-finite gradient counts;
- seed and all hyperparameters.

A model that cannot fit a tiny fixed teacher set has an optimization, target, feature-identifiability or implementation problem. Do not respond by scaling the full model.

Add a finite-difference gradient check for representative parameters and a finite-logit stress test for the new loss. Verify the loss decreases on a deliberately tiny separable synthetic candidate-ranking problem.

### Gate 2 — Minimal objective/representation ablation

After Gate 1 and the loss implementation tests, keep the dataset, target masks, candidate enumeration, parameter budget and training budget fixed as far as possible. Compare these changes separately:

**A. Objective**
- Current `1 - p(acceptable)` as a historical/control implementation.
- Stable multi-positive negative log-likelihood over the acceptable candidate set.

**B. Cardinality-aware invariant pooling**
- Preserve the current per-side/per-kind shared term encoder.
- Add count information for each of the four groups.
- Compare mean-only against mean + sum + explicit count.
- Keep group order fixed and term permutation invariant.

The sum and count are public properties of the current state, not oracle labels or hidden generator variables. Do not add roots, aggregate equation coefficients, future actions, trace position or target-derived features.

Run the small fixed teacher-set diagnostic first. If it passes, run a modest full-train/validation comparison with identical seeds and report held-out test only after model choices are frozen.

### Gate 3 — Candidate-conditioned ranking, only if needed

If the corrected objective and cardinality-aware pooling still fail to learn which candidate is preferred among competing legal actions, add a small candidate-conditioned set interaction.

Preferred minimal design:
1. Encode each term with a shared typed term encoder.
2. Build a symmetric combine-pair representation from both term embeddings (for example, sum, absolute difference and elementwise product); never order pair arguments by opaque ID.
3. Let each candidate representation query the current term set or compact per-group summaries.
4. Score each candidate using the candidate representation plus the candidate-conditioned context.

Keep this small. A shallow attention/set interaction or compact DeepSets-style scorer is sufficient for the first test. Do not jump to a large Transformer, language model, external search system or substantially larger network.

Do not hard-mask invalid candidate actions in this pilot: invalid proposals must remain observable in closed-loop traces and rollout metrics under the frozen protocol. Candidate enumeration and any legality-derived supervision must use only the current public state and action preconditions; never use oracle success or future-trace information.

### Gate 4 — Controlled evaluation

Only after the model passes the teacher-fit diagnostic:
- train on the frozen 5,000-equation training split;
- use the full teacher-pair set or clearly declared, reproducible sampling;
- use three independent seeds for each selected model variant;
- select settings using validation only;
- evaluate the frozen test split once after choices are frozen;
- report teacher-forced and closed-loop results separately;
- require all four test presentations to succeed for an equation to count as solved;
- compare semantic action choices and successor states under all required ID/order presentations, not merely action-type sequences.

Report per seed: train/validation teacher loss and accuracy, test equation and presentation counts, solved counts, invalid actions by kind, premature stops, budget-outs, mean steps, and permutation/ID consistency.

## 4. Experimental controls

- Keep the amended R01 generator, split manifests, seed and action budget unchanged.
- Keep the deterministic reference solver as a correctness/trace-length control, not as a learned-model target oracle at rollout time.
- Keep the random-legal policy as a weak baseline.
- Disclose the handwritten policy as an alias unless it has been made independently implemented and tested.
- Preserve the old six-run results separately; do not overwrite or relabel them as corrected results.
- Compare ablations with the same teacher pairs, seeds, and compute budget.
- Do not tune against the test split.
- Track parameter counts so any improvement is not silently due to a much larger network.

## 5. Interpretation rules

| Observation | Interpretation / next action |
|---|---|
| Cannot fit 100 corrected teacher states | Debug target masks, feature identifiability, autograd gradients and optimizer before broader training. |
| Fits 100 states, but train split poorly | Investigate optimization, sampling, capacity and gradient stability. |
| Fits train but fails validation | Generalization/structural representation issue; inspect count and set-context ablations. |
| Fits validation but fails the three-per-bucket test | Structural extrapolation remains unsolved; inspect cardinality and candidate-conditioned context. |
| Teacher accuracy improves but rollouts still fail | Sequential error compounding or off-trajectory state handling; analyze first divergence and invalid-action type. |
| Rollouts solve but vary across presentations | Policy equivariance is not established; fix semantic action selection before claiming success. |

A successful 100-state fit is only a diagnostic that the model can fit a small corrected target set. It is not benchmark success or general reasoning evidence.

## 6. Deliverables

After the prerequisite repair gate:
1. A short model-diagnostic report with fixed subset, loss, gradients and fit curve.
2. Tests for multi-positive loss correctness, finite gradients and count/permutation behavior.
3. Separate objective and pooling ablation results.
4. Candidate-conditioned architecture only if the previous ablations justify it.
5. Updated implementation report, machine-readable metrics and research interpretation.

**Current execution state:** The correctness-repair task is authorized and pending. Model-improvement experiments are authorized only after its acceptance gates and the 100-state diagnostic prerequisite. No model changes or new results are claimed by this plan.
