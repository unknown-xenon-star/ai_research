# F07 — Optimizers and Learning-Rate Schedulers

## Objective
Provide reusable optimizer state and schedule APIs.

## Required
- Optimizer interface over named trainable parameters and gradients.
- AdamW first, with explicit beta/epsilon/weight-decay semantics.
- Gradient zeroing and accumulation semantics.
- Global-norm clipping with numerically safe reduction.
- LR scheduler interface: constant, linear warmup, cosine decay.
- Optimizer state keyed by stable parameter names/shapes.
- Device-resident update path where supported; no accidental per-parameter sync.
- Detect missing/non-finite gradients and report policy explicitly.

## Tests
Small analytic AdamW update; CPU reference; clipping; accumulation; schedule boundaries; resume state; deterministic update; mismatched optimizer state rejection.

## Constraints
Preserve existing trainer optimizers until migration parity. Do not silently alter legacy hyperparameters or training behavior.

## Acceptance
Reusable optimizer/scheduler can train a tiny model and reproduce a legacy update within tolerance. Commit and report.
