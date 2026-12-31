# F09 — Reusable Training Engine

## Objective
Replace duplicated training-loop mechanics with reusable components while retaining task-specific steps.

## Required
- Trainer configuration and step/epoch abstractions.
- Train/eval mode transitions.
- Forward, loss, backward, clip, optimizer step, zero-grad ordering.
- Validation without gradient recording.
- Metrics aggregation with correct sample/token weighting.
- Logging, progress, callbacks/hooks and early stopping only where useful.
- Deterministic seed handling and reproducibility metadata.
- Resume-safe step/epoch counters.
- Clear failure behavior for NaN/Inf and out-of-memory errors.
- Profiling hooks that do not distort normal timing.

## Design
Separate generic engine from task-specific batch preparation, model forward and metric computation. No global mutable training configuration. Keep device synchronization out of hot paths unless required.

## Tests
Tiny deterministic overfit task; validation isolation; weighted metric aggregation; callback order; resume continuity; non-finite detection; gradient accumulation if supported.

## Migration
Legacy binaries remain operational until migrated and compared.

## Acceptance
A minimal model can train through the reusable engine; existing trainer behavior remains available. Commit and report.
