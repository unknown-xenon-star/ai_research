# R2-01B — Non-Saturated Expression Action Selection

**Status:** AUTHORIZED bounded corrective implementation task  
**Date:** 2027-01-01  
**Target implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Research source:** [R2-01 Research Review and Corrective Task](R2_01_REVIEW_AND_REDESIGN.md)  
**Parent implementation:** R2-01, current reported head `890130acc12100e2130810a344f3ce514a5cf068`

## Objective

Repair the R2-01 *evaluation objective*, not its exact arithmetic foundation. R2-01 demonstrated that all legal actions are valid and every policy therefore scores 100%. Add a bounded action-selection problem where legal actions can differ in progress toward a goal under a fixed action budget.

Do not claim that the existing 100% R2-01 rollout results demonstrate learning. Preserve the old implementation, results and report as historical evidence.

## Phase 0 — inspect and preserve

1. Read the full R2-01 report, plan, source, tests and JSON.
2. Confirm the existing saturation finding: every current legal candidate belongs to the valid target set and all policies complete every split.
3. Keep the exact rational evaluator, AST, opaque IDs and independent checker intact.
4. Create an isolated extension/module or versioned task schema. Do not silently change the semantics of the old R2-01 task or its historical artifacts.

## Phase 1 — specify the non-saturated task before coding

Use the following minimal proposal unless a stronger bounded design is justified in a short design note:

- Retain `ReduceNode(id)`: legal when the selected operator has immediate rational-constant children and the operation is defined. It reduces that node exactly and decreases the number of remaining operator nodes by one.
- Add `SwapCommutativeChildren(id)`: legal only for an `Add` or `Mul` node with two children. It swaps the children, preserves exact value, and does not decrease the number of remaining operator nodes.
- Retain `Stop`: legal only when the root is a rational constant.
- A swap is a valid semantic transition, but it is non-progressing for the declared goal. Repeated swaps may consume the finite action budget.
- Define the goal as reaching a constant root followed by `Stop`.
- Define the progress measure as the number of remaining operator nodes. A progress action strictly decreases it; a swap leaves it unchanged.
- Define the set-valued target at a nonterminal state as **all legal actions that strictly decrease the progress measure**. At a terminal constant-root state, the target is `Stop`. Never force one arbitrary left-to-right reduction order.

The action budget must be finite and fixed per example. Choose it using only train/validation design data; freeze it before sealed evaluation. The budget must allow a valid reference policy to solve every generated example, while making repeated no-op swaps capable of causing random-legal budget exhaustion.

Before implementation, write down:
- the exact state transition semantics;
- legality of each action;
- the progress measure and terminal condition;
- the set-valued target definition;
- the budget policy;
- why the new task is not saturated;
- a small hand-worked example showing a valid but non-progressing swap and a progress-making reduction.

If this proposal does not yield a meaningful policy-selection problem, do not implement a cosmetic variant. Propose a stronger bounded action design and explain why it creates a genuine difference in goal-reaching outcomes.

## Phase 2 — independent correctness

- Extend the checker independently; it must not call the executor, candidate enumerator, reference policy or progress-target routine.
- Check exact semantic preservation of swaps and reductions.
- Reject wrong node kinds, stale/unknown IDs, malformed state, altered siblings/ancestors, corrupted values, premature stop, action after stop, division by zero and budget overrun.
- Verify that swaps preserve the exact evaluated rational value and do not change the progress measure.
- Verify that reductions change only the selected subtree and strictly reduce the operator count.
- Verify that the checker accepts both valid reduction orders and valid swaps.

## Phase 3 — dataset and leakage

- Deterministic, versioned generator with recorded seed and draw order.
- Retain train, validation, structural, compositional, depth and adversarial splits.
- Include expressions with multiple simultaneously reducible nodes and commutative nodes that admit swaps.
- Include enough swap opportunities that random-legal play can waste budget, without creating malformed or undefined expressions.
- Deduplicate canonical semantic and structural fingerprints across splits; report all overlap counts and shape/operator/depth histograms.
- Keep answer, trace, generator metadata and target labels out of the public state.
- Candidate order must not encode target membership.
- Do not tune the sealed test set after observing policy performance.

## Phase 4 — policies and training

Compare:
1. deterministic reference policy that selects a progress action;
2. independently implemented heuristic with a different reduction priority;
3. random legal policy;
4. learned tree-aware candidate scorer.

The learned model must train on the set-valued target, not one arbitrary reference action. Use a loss that assigns probability mass to the full target set:
`L(s) = -log(sum_{a in T(s)} p(a|s))`.

Because the target set excludes swaps and includes all progress-making reductions, this loss must be nonzero before the model learns to distinguish progress actions from no-op swaps. Add a test that demonstrates a nonzero loss/gradient on a state containing both target and non-target legal candidates.

Run at least three seeds. Report model parameters, bytes, training time, inference time, peak memory and all seed-level metrics.

## Phase 5 — evaluation and acceptance gates

Report per split and per seed:
- complete goal success;
- independently verified trace success;
- valid-transition rate;
- target-set action accuracy;
- target probability mass / set-valued loss;
- number and fraction of non-progressing actions;
- action count and budget exhaustion;
- invalid actions and rejected traces;
- depth/operator/composition-specific performance;
- model parameters/bytes, train/eval time and peak memory.

**Discriminability gate:** Before evaluating the learned model as a success, show that the random-legal baseline is materially worse than the reference and independent heuristic on at least one sealed evaluation split under the same frozen budget. Then show that the learned policy beats random legal on that split across all three seeds. Confirm the effect on a separate seed or sealed split. If the random baseline still solves essentially everything, the environment remains saturated and the task fails.

**Correctness gates:** exact semantics, independent checker, invariance, information boundary, deterministic dataset and corruption rejection must all pass.

**No inflation:** do not call the model a general reasoner. Do not infer mathematical intelligence from parameter count or a perfect score on this bounded task.

## Deliverables

- Isolated versioned implementation for the new action schema.
- Independent checker and corruption tests.
- Deterministic generator, manifests, digests and leakage audit.
- Reference, independent heuristic, random-legal and learned policies.
- Set-valued objective and nonzero-gradient demonstration.
- `R2_01B_IMPLEMENTATION_PLAN.md`
- `R2_01B_REPORT.md`
- `r2_01b_results.json`
- `R2_01B_TEST_OUTPUT.txt`
- Captured commands, environment and provenance.
- Commit and push all deliverables to the implementation repository.

## Explicit exclusions

This task does not authorize R2-02, logic-policy training, joint math/logic training, symbolic polynomial expansion, large Transformers or model scaling. Do not modify or overwrite the historical R2-01 report/results. Do not begin R2-02 until R2-01B has passed its discriminability and correctness gates and received research review.

## Final report requirement

If the discriminability gate fails, report **FAILED — task remains saturated**, explain why, and stop. Do not report the 100% completion scores as learning success and do not proceed to R2-02.
