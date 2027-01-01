# R2-01C — State-Dependent Constrained Reasoning

**Status:** Implementation task specification  
**Predecessor:** R2-01B (conditional pass; benchmark did not establish learned structural reasoning)  
**Target implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-01c`

## 1. Objective

Design the smallest reproducible experiment that tests whether a learned policy uses expression-tree structure and the current environment state to choose actions.

R2-01B is not evidence for this claim: its target definition made every legal reduction acceptable, and a constant preference for `Reduce` achieved perfect scores. R2-01C must make the correct action genuinely state-dependent so that fixed action preferences cannot solve the task.

Do not claim general reasoning or general intelligence. The result is a bounded benchmark result.

## 2. Required environment

Build a small deterministic environment with:

- Expression trees and exact rational arithmetic where applicable.
- State-dependent reduction/action costs.
- A finite resource budget.
- Explicit goal constraints.
- Legal actions whose usefulness depends on the expression structure and current state.
- At least some locally attractive actions that can consume resources or make the goal unreachable.
- A terminal success condition requiring the goal to be satisfied within budget.

The state representation must expose the information needed to plan, but must not expose target labels, optimal actions, planner traces, hidden solution IDs, or equivalent answer shortcuts.

Keep the environment as small as possible while satisfying the anti-shortcut requirements below.

## 3. Mandatory anti-shortcut gate — run before training

Do not train or report a learned model until all these checks pass:

1. Always choosing the first legal action does not solve the benchmark.
2. Always preferring one action type does not solve the benchmark.
3. Random legal action selection performs substantially worse than the reference planner.
4. Opaque IDs and candidate ordering carry no target information.
5. A constant-bias policy and a bias-only learned policy are not perfect.
6. Correct decisions vary across states, including states with similar available action types.
7. There are states where a locally attractive action is inferior or makes eventual success impossible.
8. State/tree information is necessary to distinguish at least some correct actions.

If any check fails, redesign the task and regenerate the benchmark before training. Record the failed design and the change made; do not silently tune until the benchmark passes.

## 4. Independent verification

Implement an independent checker that verifies:

- Action legality.
- State transitions.
- Resource accounting and budget limits.
- Goal satisfaction.
- Terminal success/failure.
- Complete action traces and premature termination.
- Any claimed impossibility or budget-exhaustion condition.

The checker must not call the production executor, reuse production target-generation logic, or merely replay the planner's answer. Use independently implemented transition and accounting logic.

Add negative tests with deliberately corrupted traces, illegal actions, incorrect resource totals, false goal claims, and budget violations.

## 5. Baselines and learned policies

Evaluate all of the following:

- Reference planner (upper-bound/correctness baseline).
- Independent hand-designed heuristic.
- Random legal policy.
- First-legal-action policy.
- Constant action-type preference policy.
- Bias-only learned policy (no tree/state encoder).
- Learned tree/state encoder policy.

The encoder must measurably outperform the bias-only policy on held-out evaluation. Report paired results on identical examples and seeds. If it does not, the experiment is inconclusive or fails the stated objective; do not present encoder accuracy alone as evidence.

## 6. Dataset and leakage audit

Create deterministic, versioned train, validation, and held-out splits covering:

- Training distribution.
- Validation.
- Structural holdout.
- Compositional holdout.
- Resource-budget holdout.
- Fresh independently generated evaluation sets.

Audit and report overlap for example IDs, canonical states, structural fingerprints, compositions, and any other representation that could leak labels. Randomize opaque IDs and candidate order independently of labels. Include tests that rerandomization does not change the underlying task or expose targets.

Use at least three exploratory seeds. Keep final held-out evaluation separate from all model and hyperparameter selection.

## 7. Metrics

Report, at minimum:

- End-to-end task success rate.
- Goal satisfaction rate.
- Invalid-action rate.
- Budget-exhaustion/failure rate.
- Results by split, tree depth, operator mix, and resource-budget regime.
- Reference/heuristic/random/first-action/constant-bias/bias-only/encoder comparisons.
- Paired encoder-minus-bias-only improvement.
- Parameter count and model bytes.
- Training and evaluation runtime.
- Exact configuration, seeds, dataset version, and commands.

Include uncertainty or per-seed variation; do not report only the best seed.

## 8. Required artifacts and completion criteria

First write a short design document explaining why the environment is state-dependent and why constant-action and bias-only shortcuts should fail.

Then implement the smallest viable experiment and produce these artifacts in the implementation repository:

- `R2_01C_REPORT.md`
- `r2_01c_results.json`
- Complete test output.
- Design/specification document.
- Reproducible commands and configuration.

Commit and push the work to the dedicated `r2-01c` branch. The report must identify the exact source commit used for the results.

The report must state whether the anti-shortcut gate passed, whether the encoder beats bias-only, and what the evidence does and does not establish. An honest failure or inconclusive result is acceptable; changing the benchmark after seeing held-out results without versioning and restarting evaluation is not.

## 9. Research discipline

- Do not reuse R2-01B scores as evidence for R2-01C.
- Do not tune on held-out or fresh evaluation sets.
- Do not cherry-pick seeds, splits, or metrics.
- Do not weaken the independent checker to accommodate model output.
- Version every substantive benchmark change.
- Do not begin R2-02 until R2-01C has been independently reviewed and explicitly cleared.

## 10. Final handoff

Provide the commit hash, branch, changed-file list, exact commands, test results, result JSON, and report link. Do not claim completion until the pushed artifacts are independently verifiable.
