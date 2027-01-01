# Reasoning Programme Roadmap

**Status (2027-01-01):** G0 research design complete; R01 Minimal Pilot run complete; R01 acceptance review open. A bounded R01 correctness-repair task is authorized and pending implementation/evidence.
**Evidence:** [R01 implementation report](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md) and [report audit](R01_REPORT_AUDIT.md).
**Parallel track:** GPU/framework infrastructure proceeds independently.

## R00 — Prior-work and substrate audit

**Status: COMPLETE.** The audit recorded prior reasoning/data limitations and implementation-substrate questions. It did not establish a result for general reasoning. See [audit synthesis](AUDIT_SYNTHESIS.md).

## G0 — General architecture and research protocol

**Status: COMPLETE as research design.** These artifacts are research designs, not implementation authorization. No architecture winner has been established.

## R01 — Minimal linear-equation pilot

**Run status: COMPLETE. Acceptance review: OPEN.**

The second amended run reports 16 integration tests passed; reference/handwritten policies at 500/500; and all six learned runs at 0/500. Teacher-forced accuracy is about 0.629 train / 0.619 validation. The train teacher metric covers the first 2,000 of 38,321 pairs; train rollout covers the first 500 of 5,000 equations.

The audit found the scale precondition in the executor and verifier does not match the written contract, canonical targets can depend on opaque IDs, candidate-pair features use ID order, and the claimed JSON result artifact is absent from Git. Do not treat full action-contract/verifier acceptance as established. See [R01_REPORT_AUDIT.md](R01_REPORT_AUDIT.md).

## R01 corrective task — authorized, pending implementation

Follow [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md). Correct executor and independent-verifier action legality; remove opaque-ID and term-order dependence from targets, candidate features and complete policy behavior; clarify baseline identity and metric denominators; commit complete machine-readable artifacts and reproducible test evidence. Only after these gates pass, run the 100-state teacher-set fit diagnostic. Sarvam execution is not yet verified. After correctness acceptance and the 100-state fit diagnostic, proceed to the [gated R01 model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md): objective and cardinality-aware pooling ablations first; candidate-conditioned scoring only if the evidence warrants it. No on-policy training, benchmark expansion or second domain is authorized.

## Future programme phases — proposals, not active tasks

### G1 — Establish reliable single-domain control

Only after R01's action contract, independent verifier and policy interface pass targeted conformance tests.

### G2 — Add structurally different domains

Candidate order: bounded propositional logic/CSP or SAT; graph planning with explicit preconditions/effects and recovery; algorithm/program-state reasoning. No domain is currently authorized.

### G3 — Shared versus specialist controllers

With at least two valid domains, compare shared training, specialists, transfer, heuristics and deterministic solver controls. Measure positive and negative transfer per domain.

### G4 — Compositional, long-horizon and recovery evaluation

Freeze unseen operator combinations, structures, dependency depths and recovery scenarios. Test renaming, permutation, distractors and changed constraints.

### G5 — Conditional capability expansion

Only add memory, search, adaptive compute, world models, language grounding or larger models when failure analysis justifies them.

## Ownership and execution rule

- ChatGPT: research synthesis, architecture, task contracts, experimental design, review and research repository maintenance.
- Sarvam: implementation only from explicit, current, approved task instructions.
- User: GPU/framework infrastructure and major direction approval.

A draft is not authorization. A scheduled task may not invent or expand scope. Historical R01/R02 drafts remain archived; see [ARCHIVE.md](ARCHIVE.md).
