# R2-08 — Algorithmic Reasoning and Generalization

**Status:** Pre-authorized batch task; execute after R2-07  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-08`, based on the completed `r2-07` branch

## Objective
Measure whether the model can infer and execute small algorithms on inputs larger and structurally different from training, rather than memorize input-output examples.

## Environment
Choose a small set of deterministic algorithmic tasks with explicit operational semantics, such as graph reachability, shortest-path construction, sequence transformation and constraint propagation. Each task must require a trace of intermediate operations or state transitions. Include cases where local greedy choices fail and where input size exceeds training sizes. Avoid mixing tasks whose semantics are ambiguous.

## Oracle and checker
Implement independent exact reference algorithms and a trace checker. The checker validates every operation and final output. Reference implementations may generate training traces but must not be used during model inference or to rescue failed rollouts.

## Learned system
Use one shared compact policy over typed state/action representations, with task identity represented explicitly and without leaking answers. The model must generate legal next operations and stop correctly. Evaluate full rollouts on held-out sizes and structures.

## Splits and baselines
Use size extrapolation, graph/topology holdouts, sequence-pattern holdouts and composition holdouts. Compare random legal, task-specific greedy heuristics, a non-learned exact algorithm and learned policy. Report per-task results separately and a macro-average only as a secondary metric.

Report operation validity, final correctness, complete rollout success, runtime, model parameters and memory. Use at least three fixed seeds. Include scaling curves over input size and clearly identify where the model fails.

## Required evidence
Commit task environments, independent algorithms/checkers, model, tests, reproducible commands, report, JSON, test output and commit hash on branch `r2-08`. Test trace replay, boundary cases, size split integrity, serialization invariance and no oracle inference. Run focused and R2 regression tests.

## Completion and scope
Do not claim algorithmic generality beyond measured tasks and sizes. Do not begin R2-09 inside this task. Finish once and stop.
