# R2-10 — Integrated Compositional Reasoning Evaluation

**Status:** Pre-authorized batch task; execute after R2-09  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-10`, based on the completed `r2-09` branch

## Objective
Evaluate the strongest compact R2 model or model family on an integrated suite requiring selection and combination of mathematical derivation, logic, planning, working memory, verification/repair, causal reasoning and algorithmic procedures. This is an evaluation and integration milestone, not an invitation to build a large new architecture.

## Benchmark design
Construct deterministic, independently checkable tasks that combine two or more established capabilities. Examples include:
- retain facts from an event sequence, derive a mathematical consequence and verify it;
- plan a sequence whose preconditions depend on a prior logical proof;
- diagnose and repair a faulty derivation before using its result in a downstream plan;
- answer a causal intervention query and execute a follow-up algorithm based on the result.

Every task must have explicit semantics, a finite bound, a deterministic generator and a separate exact checker. Include single-domain controls so failures can be attributed. Avoid requiring natural-language understanding; use typed structured inputs unless language is itself the explicitly tested variable.

## Leakage and evaluation controls
Freeze task generators, splits, metrics and baseline definitions before final model evaluation. Hold out compositions of familiar operations, longer dependency chains, larger structures and paired cases with different correct decisions. Randomize identifiers and serialization order. No oracle answers, future states, hidden task templates or test metadata at inference.

## Models and baselines
Evaluate the best R2-09 shared model and relevant specialists without silently changing their architecture after seeing test results. Include simple domain heuristics and exact reference solvers as baselines/reference ceilings. If a new integrated model is trained, report it separately and account for all parameters and training data.

## Metrics
Primary: complete-task success with every intermediate action/step accepted by the independent checker. Secondary: final answer correctness, trace validity, success by capability combination, depth/size extrapolation, recovery success, runtime, memory and parameter count. Report raw counts, per-category results, three-seed variation where training is involved, and failure examples.

## Required evidence
Commit frozen benchmark specification, generators, independent checkers, evaluation code, model artifacts or exact reproducible training commands, tests, report, machine-readable JSON, test output and commit hash on branch `r2-10`. Include a clear comparison with earlier R2 milestones and a limitations section.

## Completion
R2-10 is complete when the integrated evaluation is reproducible, independently checked and reports successes and failures without benchmark tuning. It does not establish general intelligence; it establishes only measured performance on the defined suite.

## Scope
Do not automatically create R2-11. Do not add a large dependency or architecture solely to improve the headline score. Finish the integrated evaluation and stop for programme-level review.
