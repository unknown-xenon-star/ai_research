# F14 — General Mathematical and Logical Reasoning Architecture

## Objective
Design and implement a modular multi-domain reasoning model using the new framework. Treat architecture choices as hypotheses, not facts.

## Required comparison
Implement a small baseline first, then evaluate a hybrid candidate combining:
- token/structured input encoders;
- attention for contextual integration;
- recurrent latent-state refinement for iterative computation;
- optional external/internal working memory with explicit read/write semantics;
- adaptive compute or halting only after fixed-compute baselines exist;
- task/domain heads or a shared decoder with clearly defined interfaces.

Do not assume that recurrent loops, larger models, chain-of-thought text, or memory automatically improve reasoning. Test each component with ablations and matched compute.

## Tasks
Support answer prediction and structured outputs. For math, use exact answer normalization and optional executable verification. For logic, use validity/consistency tasks with generated proofs/counterexamples where available. Keep graph reachability as a benchmark, not the sole objective.

## Model scale
Start with hardware-feasible configurations, measure actual memory/step time, and scale progressively. Do not prescribe an unsupported parameter target. Provide config presets and resource estimator.

## Acceptance
A small end-to-end model trains on verified tasks, produces reproducible checkpoints and has domain-specific metrics. Report ablations and limitations. No claim of general intelligence.
