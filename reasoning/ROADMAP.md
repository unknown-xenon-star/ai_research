# Reasoning Programme Roadmap

**Status:** Proposed. No implementation task is active.
**Parallel track:** GPU/framework work is owned separately and may proceed independently.

## R00 — Repository audit and synthesis

**Status:** COMPLETE (document review).

Inputs: implementation repository revision `8e0d5045cda176b5c3b45a132ac4c995b265c8ff` and the supplied `R00_framework_audit.md`.

Outputs:
- reusable framework components and constraints;
- evidence review of previous reasoning experiments;
- data and supervision gaps;
- this research programme's initial design direction.

No code, training or dataset modification occurred in R00.

## R01 — Freeze the first reasoning task contract

**Status:** DESIGN COMPLETE; awaiting explicit research-lead approval. No implementation is active.

Decide one narrow task family that:
- requires multiple dependent steps;
- has a compact typed state;
- has exact transition semantics;
- supports an independent verifier;
- permits controlled structural/compositional OOD splits;
- can be solved by a transparent deterministic reference algorithm.

Deliverables:
1. task definition and input/output schema;
2. typed state/action/trace contract;
3. generator and independent verifier design;
4. train/validation/test split axes;
5. baseline and shortcut tests;
6. resource envelope and implementation boundary.

**Design deliverables:** [task contract](R01_TASK_CONTRACT_DRAFT.md), [design review](R01_DESIGN_REVIEW.md), and [benchmark specification](R01_BENCHMARK_SPEC.md).

**Exit gate:** research lead accepts the task representation, exact generator/split specification, action budget, verifier separation, baselines, metrics and compute limits. R02 cannot start before this approval.

## R02 — Build data and verification foundations

**Status:** BLOCKED until R01 is explicitly approved.

Implement only the approved R01 task contract:
- deterministic generator;
- frozen split manifests and dataset digest;
- independent verifier;
- trace replay and corruption tests;
- deterministic solver and heuristic baselines.

**Exit gate:** all generated traces verify; corrupted traces are rejected; leakage checks pass; baseline results are reproducible.

## R03 — Establish learnable neural baselines

Implement a minimal state encoder and action policy. Start with a feed-forward policy; add recurrence only as a controlled comparison. Train on verified traces and terminal correctness.

**Exit gate:** training-distribution fit is demonstrated; action/transition/goal metrics are available; no OOD claims yet.

## R04 — Test reasoning mechanisms

Ablate and compare:
- action-only versus action + state/goal supervision;
- feed-forward versus recurrent controller;
- memory off versus on, if long-range dependencies justify it;
- teacher-forced versus mixed on-policy rollouts;
- executor/verifier assistance and leakage controls.

**Exit gate:** all comparisons are compute-accounted, multi-seed and evaluated on frozen structural/compositional OOD sets.

## R05 — Expand task and domain coverage

Add a second task family only after R04 yields interpretable evidence. Reuse the generic typed contracts where they fit; do not force domains into a poor universal abstraction.

**Exit gate:** cross-task transfer is tested with clear in-domain, compositional and domain-transfer splits.

## R06 — Scale and improve efficiency

Increase model size, training data, context, recurrence or compute only when a measured bottleneck warrants it. Compare quality against inference FLOPs, latency and peak memory. Integrate GPU execution after parity and resource accounting are verified.

**Exit gate:** scaling produces a reproducible improvement on frozen OOD metrics, not only training fit.

## Ownership and work rules

- ChatGPT: research synthesis, architecture and task contracts, experimental design, review and research-document maintenance.
- Sarvam: implementation and experiment execution only from explicit task instructions.
- User: hardware/GPU work, execution decisions and approval of major direction changes.

Every implementation task must identify one deliverable, exact files/scope, acceptance tests, forbidden scope, required evidence and retry behaviour. No broad "make it intelligent" implementation task.

## Stop/revise criteria

Stop and revise the task or representation if:
- a trivial baseline solves the test;
- a symbolic solver is doing the benchmark's core reasoning for the neural model;
- trace targets are ambiguous and penalize valid alternatives;
- the model cannot fit training data;
- leakage or generator shortcuts are detected;
- evaluation is too small or unstable to support the claim.

Do not respond to a failed experiment by automatically increasing model size or dataset volume. Diagnose representation, supervision, optimization, data and evaluation separately.
