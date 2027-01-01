# R2-03 — Multi-Step Mathematical Derivation

**Status:** Pre-authorized batch task; execute after R2-02  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-03`, based on the completed `r2-02` branch

## Objective
Test whether a compact learned system can construct valid multi-step mathematical derivations, rather than only select actions in a planning toy. Focus on exact symbolic algebra with intermediate expressions and a target equivalence.

## Environment
Implement a bounded expression language over integers and rational numbers with variables, addition, subtraction, multiplication, division by nonzero constants, and parentheses. Generate tasks requiring multiple valid transformations to reach a specified target form or solve for a variable. Include nontrivial dependency chains, equivalent alternative derivations, distractor transformations that preserve validity but do not make progress, and cases where an apparently simplifying step blocks the required target form.

Keep expressions bounded and semantics exact. Define canonical parsing, evaluation, and equivalence checks. Exclude undefined operations and state all domain assumptions explicitly.

## Oracle and verification
Provide an independent exact-rational checker. A reference search/planner may produce shortest or bounded valid derivations for training labels, but must be separate from the learned policy. Verify every step and final result independently. Multiple valid next steps must be accepted as a set.

## Learned system
Input: current expression, target/goal, legal transformations and relevant assumptions. Output: a legal next transformation or a justified stop. No oracle distance, future expression, hidden generator label, or target answer encoding may enter inference. Evaluate complete derivation rollouts without oracle rescue.

## Splits and baselines
Use deterministic, leakage-separated splits for:
- unseen expression-tree compositions;
- greater expression depth;
- unseen variable renamings and operand permutations where mathematically valid;
- longer derivation chains;
- paired problems requiring different first transformations.

Compare random legal, fixed transformation preference, a non-search local heuristic, a symbolic reference planner, and the learned model. Report exact final correctness, every-step validity, complete derivation success, length/optimality gap where defined, and per-split counts. Use at least three fixed seeds.

## Required evidence
Commit environment, generator, checker, oracle, model, tests, reproducible command, Markdown report, machine-readable JSON, test output and commit hash. Tests must cover parser/semantics, transformation soundness, invalid operations, checker independence, derivation replay, split separation and invariance. Run focused tests and existing R2 regression tests.

## Completion
Complete when exact checking, multi-step learned rollout, baselines, held-out splits and reproducible evidence are present. A weak model result is acceptable; do not tune away hard cases.

## Scope
Do not start R2-04 inside this task. Do not add unrelated architectures or dependencies. Finish once, report honestly, and stop.
