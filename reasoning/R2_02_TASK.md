# R2-02 — Multi-Step Goal-Directed Planning

**Status:** Implementation task for Sarvam  
**Date:** 2027-01-01  
**Predecessor:** R2-01C  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-02`, based on the completed `r2-01c` branch  
**Research repository:** `unknown-xenon-star/ai_research`

## 1. Objective

R2-01C tested whether a compact learned policy could choose useful actions under state-dependent costs. R2-02 advances one capability: **multi-step goal-directed planning**.

Build a small symbolic environment in which an action can look locally useful but lead to a dead end or a longer route. The model must select actions based on how they contribute to reaching a goal over multiple steps.

This is a bounded experiment, not a claim of general intelligence. Keep the implementation small and reuse the existing R2 infrastructure wherever sensible.

## 2. Environment

Implement a deterministic, finite planning environment with:

- A small set of interchangeable objects.
- Boolean predicates describing relations and object states.
- Actions with explicit preconditions and effects.
- A fully specified initial state and goal state.
- A finite maximum plan length.
- Actions that can be irreversible or whose effects require later actions to undo.
- Instances guaranteed to have at least one valid plan within the configured bound.

Use a compact domain such as moving objects between locations with limited capacity and prerequisite constraints. The domain must support genuine action dependencies: some goals require an ordered sequence of at least three actions, and a locally plausible action must sometimes be the wrong choice.

Do not make the task solvable by a fixed action-kind ordering, object-ID ordering, or a single greedy rule.

## 3. Exact semantics and oracle

- Represent states canonically and deterministically.
- Define action preconditions and effects exactly.
- Reject illegal actions.
- Define goal satisfaction exactly.
- Implement an independent breadth-first-search (BFS) oracle that returns shortest plan length and the set of optimal first actions.
- The oracle must not call the learned policy or share its decision logic.
- Verify every reported plan by replaying it through the environment transition function.
- Detect unsolvable states and prevent them from silently entering the solvable evaluation sets.

The BFS oracle is an evaluation/training teacher, not part of the learned model at inference.

## 4. Learned policy

Implement a compact neural policy using the existing R2 encoder where practical.

Input must describe the current symbolic state, goal, and legal candidate actions. The policy must score legal actions and select one action at each step. It must not receive:

- BFS distances or oracle action labels as input.
- The optimal plan or future states.
- Hidden generator metadata, split labels, or object identities that encode the answer.

Train on oracle-derived optimal first-action sets. Use a set-valued objective so that multiple equally optimal actions are accepted.

At inference, repeatedly apply the policy until the goal is reached, no legal action is available, or the plan-length bound is exceeded. Do not use BFS or oracle information to rescue a failed learned rollout.

## 5. Dataset and evaluation

Create deterministic train, validation, and held-out test splits. Include these distinct generalization tests:

1. **Compositional holdout:** unseen combinations of otherwise familiar predicates/actions.
2. **Depth holdout:** longer shortest plans than those used in training.
3. **Object-count holdout:** more objects than those used in training, within a practical bounded limit.
4. **State-pair challenge:** construct pairs where the same available action types occur, but the correct first action differs because the goal or state differs.

Prevent exact instance leakage across splits. Randomize object names/IDs and candidate-action order during evaluation; predictions must be invariant to these arbitrary permutations after mapping actions back to their canonical meaning.

## 6. Baselines

Evaluate the learned policy against:

- Random legal action.
- Fixed action-kind preference.
- A simple goal-distance/greedy heuristic that does not run search.
- BFS oracle (optimal reference, not a learned baseline).

Report both first-action accuracy against the optimal-action set and complete-rollout success rate. Also report average successful plan length and the gap from BFS optimal plan length.

The main result is **held-out complete-rollout success**, not training accuracy. Report each split separately and include counts, not only percentages. Use at least three fixed training seeds for the learned policy.

## 7. Required implementation and evidence

Deliver one complete implementation on branch `r2-02` in `alphamax7/ffhq-diffusion-rs`.

Include:

- Environment, transition rules, generator, oracle, model, and evaluation code.
- Automated tests for action legality, transition correctness, goal checks, BFS optimality on small hand-checkable cases, plan replay, split separation, and permutation invariance.
- A reproducible command to run the experiment.
- A Markdown report with task definition, model size, dataset sizes, baseline results, per-split results, seed variation, limitations, and exact commands.
- Machine-readable JSON containing the same core metrics.
- Test output and commit hash in the report.

Run the focused R2-02 tests and the existing R2 regression tests. Keep validation proportionate: do not create a separate audit programme or additional follow-on task. Fix clear implementation errors, run the experiment, and deliver the report.

## 8. Completion criteria

R2-02 is complete when:

1. The environment and independent BFS oracle are implemented and tested.
2. The learned policy completes multi-step rollouts without oracle assistance.
3. All required baselines and held-out splits are evaluated.
4. Results are reproducible from documented commands.
5. The report honestly states where the model succeeds and fails.

A weak learned result is still a valid experimental result. Do not tune the benchmark or hide difficult splits to manufacture success. If the learned policy does not beat simple baselines on held-out rollout success, report that plainly.

## 9. Scope limits

- Do not begin R2-03.
- Do not expand this into a general-purpose planning framework.
- Do not add unrelated model architectures or large dependencies.
- Do not spend time pursuing perfect scores after the required experiment is complete.
- Prefer a small, interpretable implementation over a broad feature set.

**Deliver the finished code, tests, report, JSON results, and commit. Then stop for review.**
