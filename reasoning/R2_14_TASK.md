# R2-14 — Continual Learning and Catastrophic-Forgetting Evaluation

**Status:** Pre-authorized sequential task; execute after R2-13  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-14`, based on the completed `r2-13` branch

## Objective
Measure whether a compact R2 model can acquire new formal reasoning domains or task families sequentially while retaining earlier capabilities under a fixed parameter and memory budget.

## Protocol
Select at least three established R2 task families with independent exact checkers. Train/evaluate in a fixed sequence, revealing one domain at a time. Compare:
1. sequential fine-tuning of one shared model;
2. joint training on all domains as an upper reference;
3. specialist models as per-domain references;
4. one lightweight retention method (for example, replay or regularization), with its storage and compute costs counted.

Keep architecture and parameter budgets explicit. The primary sequential condition must not use future-domain training data. Do not let task identity, split labels or oracle answers leak through metadata.

## Evaluation
Measure each domain before training, immediately after learning it, and after every later domain is added. Report per-domain accuracy/complete-rollout success, average retained performance, backward transfer, forward transfer where measurable, forgetting, parameter count, replay/storage cost and training compute. Include held-out compositions and at least three fixed seeds.

## Required evidence
Commit sequential data protocol, training/evaluation scripts, exact-checker integration, tests, reproducible commands, report, JSON metrics, test output and commit hash on branch `r2-14`. Tests verify domain order, no future-data access, equal-budget accounting, replay accounting and deterministic evaluation. Run focused and R2 regression tests.

## Completion and scope
A joint model beating sequential training does not demonstrate continual learning. Report forgetting and retention honestly. Do not begin R2-15 inside this task. Finish once and stop.
