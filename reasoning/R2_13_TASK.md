# R2-13 — Resource-Bounded Reasoning and Metareasoning

**Status:** Pre-authorized sequential task; execute after R2-12  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-13`, based on the completed `r2-12` branch

## Objective
Test whether the system can allocate limited computation intelligently: choose when to continue reasoning, which subproblem to investigate, when to verify, and when to stop or abstain.

## Environment
Create deterministic tasks with explicit computational budgets. Each task offers a bounded set of reasoning operations with known costs. Some tasks are easy and solvable cheaply; others require deeper search or verification. Include misleading cheap actions, costly but decisive checks, subgoal dependencies and cases where the budget is insufficient. The correct output includes a valid solution when found or a justified budget-exhausted/abstain status.

## Reference
Implement exact solvers and a budget-accounting checker independent of the learned policy. Define costs in primitive, reproducible units (for example, node expansions or verifier calls), not wall-clock timing alone. Verify every operation and ensure no policy exceeds its budget.

## Learned policy
At each step, input the current state, goal, remaining budget and legal computation actions. Choose a reasoning action, verification action, answer or abstention. The policy must not receive oracle distance, future outcomes or hidden task difficulty. Evaluate complete episodes without oracle rescue.

## Evaluation
Hold out task compositions, dependency depth, budget ranges and cases where the best computation choice changes with remaining budget. Compare random choice, fixed operation preference, greedy immediate-progress heuristic, fixed-budget search, exact solver reference and learned policy.

Report success at matched budgets, compute consumed, solution quality, verifier use, wasted budget, over-budget rate and correct abstention. Include performance-versus-budget curves and three-seed variation. Separate solution quality from computational efficiency.

## Required evidence
Commit environment, cost model, independent solver/checker, model, tests, reproducible command, report, JSON metrics, test output and commit hash on branch `r2-13`. Tests cover budget accounting, action legality, verification, termination, hidden-label exclusion and deterministic evaluation. Run focused and R2 regression tests.

## Completion and scope
The claim is budget-aware control on the defined tasks, not universal efficient reasoning. Do not begin R2-14 inside this task. Finish once and stop.
