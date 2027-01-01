# R2-11 — Robustness and Adversarial Generalization

**Status:** Pre-authorized sequential task; execute after R2-10  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-11`, based on the completed `r2-10` branch

## Objective
Determine whether the integrated R2 system relies on brittle serialization, superficial token patterns, benchmark regularities or distractors. Measure robustness while preserving task semantics.

## Benchmark
Use the frozen R2-10 task families and independently checked instances. For each task, create semantics-preserving perturbations:
- rename variables, objects, predicates and actions;
- reorder facts, premises, candidate actions and independent subgoals;
- insert irrelevant but well-formed facts/events/actions;
- vary equivalent expression and graph serializations;
- add plausible distractors that do not alter the correct solution;
- create minimally changed paired instances where the correct action or answer genuinely changes.

Also include controlled semantic perturbations that should change the answer, to ensure the model is not simply invariant to everything. Keep perturbation metadata hidden at inference.

## Evaluation
Freeze the original R2-10 test set as the clean reference. Report clean performance and performance under each perturbation family, plus paired sensitivity: invariant cases should preserve mapped predictions; semantic-change cases should change predictions correctly. Use exact checkers and complete-rollout metrics where applicable.

Compare the strongest R2-10 model, relevant specialists, and simple baselines. Report raw counts, per-domain results, degradation from clean performance, and three-seed variation where training is repeated. Do not retrain on test perturbations.

## Required evidence
Commit deterministic perturbation generators, tests, evaluation code, reproducible commands, Markdown report, JSON metrics, test output and commit hash on branch `r2-11`. Tests must verify semantics preservation/change, label correctness, permutation mapping, no metadata leakage and deterministic reproduction. Run focused and R2 regression tests.

## Completion and scope
The primary result is robustness under controlled transformations, not a new headline accuracy. Report brittle cases and failure examples. Do not begin R2-12 inside this task. Finish once and stop.
