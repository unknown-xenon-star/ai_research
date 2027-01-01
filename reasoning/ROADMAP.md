# Reasoning Programme Roadmap

**Status (2027-01-01):** G0 research design complete; R01 Minimal Pilot complete; no follow-up implementation task active.
**Governing direction:** [General reasoning architecture](GENERAL_REASONING_ARCHITECTURE.md).
**Evidence:** [R01 Minimal Pilot report](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md).
**Parallel track:** GPU/framework infrastructure proceeds independently.

## R00 — Prior-work and substrate audit

**Status: COMPLETE.** The audit recorded prior reasoning/data limitations and implementation-substrate questions. It did not establish a positive or negative result for general reasoning. See [audit synthesis](AUDIT_SYNTHESIS.md).

## G0 — General architecture and research protocol

**Status: COMPLETE as research design.** Deliverables include the general reasoning architecture, literature review, shared-controller contract, multi-domain curriculum, architecture experiment matrix, data/evaluation protocol and revised programme plan. These are strategic research artifacts, not implementation authorization. No architecture winner has been established.

## R01 — Minimal linear-equation pilot

**Status: COMPLETE — implementation, tests and first evaluation reported.**

The frozen pilot used exact typed states/actions, independent verification, frozen train/validation/test splits, deterministic and handwritten baselines, and two small learned policies.

Main findings:
- The reference solver and handwritten balancing policy each solved 500/500 test equations.
- The ordered MLP and set encoder each solved 0/500 for every one of three seeds.
- High teacher-forced accuracy did not yield closed-loop success.
- The integration suite reported 14 passed, 0 failed.

Interpretation: a completed bounded experiment with valid infrastructure evidence, but no demonstrated learned sequential competence. Since the handwritten policy saturates the test, do not enlarge the benchmark after the fact or claim broad reasoning. See the linked report for full metrics and limitations.

## Proposed diagnostic — pending a separate task

The report's single next recommendation is to score each trained policy on states visited by its own rollouts using teacher-forced targets, and compare that with accuracy on reference-trace states.

This would test whether the rollout gap is explained by visited-state distribution shift or by state encoding/action scoring. It is a proposal only; no Sarvam execution is authorized by this roadmap.

## Future programme phases — proposals, not active tasks

### G1 — Diagnose single-domain sequential control

Only after the diagnostic is specified and authorized: understand failure modes without changing the frozen pilot or retroactively modifying its score.

### G2 — Add structurally different domains

Candidate order:
1. bounded propositional logic / CSP or SAT;
2. graph planning with explicit preconditions/effects and recovery;
3. algorithm/program-state reasoning.

Each domain needs native typed representations, a generator/environment, independent verifier, frozen OOD splits, tests and transparent baselines. No domain is currently authorized.

### G3 — Shared versus specialist controllers

With at least two valid domains, compare shared joint training, domain specialists, staged training, zero-shot/few-shot transfer, simple heuristics and deterministic solver controls. Measure positive and negative transfer per domain.

### G4 — Compositional, long-horizon and recovery evaluation

Freeze unseen operator combinations, structures, dependency depths and recovery scenarios. Test renaming, permutation, distractors and changed constraints; report each axis separately.

### G5 — Conditional capability expansion

Only add memory, search, adaptive compute, world models, language grounding or larger models when failure analysis justifies them. Each addition requires a hypothesis, matched ablation and resource accounting.

## Ownership and execution rule

- ChatGPT: research synthesis, architecture, task contracts, experimental design, review and research repository maintenance.
- Sarvam: implementation and experiments only from explicit, current, approved task instructions.
- User: GPU/framework infrastructure and major direction approval.

A draft is not authorization. A scheduled task may execute approved work but may not invent or expand implementation scope. Historical R01/R02 drafts are not current tasks; see [ARCHIVE.md](ARCHIVE.md).

## Stop/revise criteria

Stop if adapters solve the core task; a trivial heuristic matches the learned policy; random splits are called compositional generalization; shared training hides domain regressions; trace imitation is called independent reasoning; verifier coupling masks errors; search dominates but is not counted; or scale-up is proposed before data integrity and training fit are established.
