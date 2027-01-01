# R2-04 — Constructive Logic and Proof Traces

**Status:** Pre-authorized batch task; execute after R2-03  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-04`, based on the completed `r2-03` branch

## Objective
Test whether a compact learned model can construct valid proof traces for bounded propositional-logic goals, not merely classify formulas as true or false.

## Environment
Use a precisely specified propositional language and a small sound proof system (for example, natural deduction or a fixed sequent calculus). Tasks contain premises and a target proposition. Include proofs requiring at least several dependent inference steps, branching subgoals, temporary assumptions with discharge, and distractor inferences. Include valid but non-shortest proofs and unprovable targets.

## Oracle and checker
Implement a proof checker that validates each inference and assumption scope independently of the model. Implement a bounded proof search oracle for solvable training/evaluation references. The checker must not share the oracle's search strategy. Distinguish proved, not proved within bound, and logically invalid; never label bounded search failure as proof of unprovability unless the task construction guarantees it.

## Learned system
Represent current premises, open goals, available context and legal inference candidates. Predict a legal next inference or proof completion. No oracle search trace, future proof state, hidden proof template or generator metadata at inference. Roll out without oracle intervention. Train with set-valued targets when multiple inferences are valid.

## Evaluation
Use formula-composition, proof-depth, premise-count and connective-combination holdouts. Include paired instances where similar local formula patterns demand different inference choices. Randomize variable names, premise order and candidate order. Compare random legal inference, fixed rule preference, a local goal-matching heuristic, bounded proof search and the learned model.

Report proof completion, checker-accepted trace rate, invalid-step rate, proof length, per-split counts and three-seed variation. Keep proof validity separate from proof optimality.

## Required evidence
Deliver implementation, independent checker, bounded oracle, deterministic datasets, tests, reproducible command, report, JSON metrics, test output and commit hash on branch `r2-04`. Test inference soundness, scope/discharge, replay, unsolvable/bounded cases, leakage and permutation invariance. Run focused and R2 regression tests.

## Completion and scope
A valid proof trace is the primary correctness criterion; do not claim broad theorem proving. Do not begin R2-05 within this task. Complete once and stop for review.
