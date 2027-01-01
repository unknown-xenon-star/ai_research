# R2-09 — Cross-Domain Transfer and Shared Representations

**Status:** Pre-authorized batch task; execute after R2-08  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-09`, based on the completed `r2-08` branch

## Objective
Test whether representations or reasoning procedures learned in one formal domain transfer to another, and identify when a shared model helps or causes negative transfer.

## Environment
Select at least three previously established formal domains from R2 (for example, symbolic planning, algebraic derivation, constructive logic, causal models or algorithmic traces). Define a common typed interface for state, goal/query, legal operation and result, while retaining domain-specific semantics. Do not erase type information to force superficial token sharing.

## Experimental conditions
Compare:
1. specialist model trained and tested within each domain;
2. one shared model trained jointly on all training domains;
3. shared model with domain-specific output heads or adapters, if small enough;
4. transfer condition: pretrain on one or more source domains, then evaluate/fine-tune on a held-out target domain.

Keep parameter budgets and training data accounting explicit. Include zero-shot and limited-data transfer where meaningful. Prevent target test examples or oracle traces from entering training.

## Evaluation
Use within-domain held-out splits and cross-domain transfer splits. Report each domain separately, macro-average, parameter count, training examples, data efficiency and negative-transfer difference against specialists. Include three fixed seeds. Use exact domain checkers for all generated traces/results.

## Required evidence
Commit shared interface, models, training/evaluation scripts, tests, reproducible commands, report, JSON, test output and commit hash on branch `r2-09`. Test domain isolation, typed-action validity, split leakage, equal-budget accounting and checker acceptance. Run focused and R2 regression tests.

## Completion and scope
A shared model is not automatically better; negative transfer is a valid result. Do not claim general transfer from a few synthetic domains. Do not begin R2-10 inside this task. Finish once and stop.
