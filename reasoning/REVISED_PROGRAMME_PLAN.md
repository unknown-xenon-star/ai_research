# Revised Reasoning Programme Plan

**Status:** Strategic plan retained; R01 Minimal Pilot completed 2027-01-01; no new implementation task active.
**Governing direction:** [GENERAL_REASONING_ARCHITECTURE.md](GENERAL_REASONING_ARCHITECTURE.md)
**Completed pilot evidence:** [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)

## 1. Objective

Develop and test a learned system that acquires reusable problem-solving procedures across mathematical, logical, algorithmic and planning tasks.

> Can a shared learned controller, operating through domain-specific typed adapters, acquire procedures that generalize across unseen structures, longer horizons, new compositions and distinct task families?

This remains a falsifiable hypothesis, not an established capability.

## 2. Governing research decisions

1. Shared controller plus domain adapters is an experimental decomposition to test, not an assumed winner.
2. Domain-native structures remain native; no universal flattened representation is mandated.
3. The controller selects actions; adapters execute selected primitives only.
4. Independent verification and complete trace accounting are mandatory.
5. R01 is a narrow equation-transformation pilot, not the programme objective.
6. Candidate later domains are bounded CSP/SAT and graph planning.
7. Architecture remains open: feed-forward, recurrent, attention, graph/set encoders, memory and search are competitors.
8. No large model, fixed parameter target, GPU dependency or training authorization is implied.
9. Broad claims require per-domain structural, compositional, horizon, recovery and transfer evidence.

## 3. Completed research design (G0)

The general architecture, literature review, shared-controller specification, multi-domain curriculum, experiment matrix, data/evaluation protocol and architecture proposal are complete as research designs. They are not evidence that a shared controller exists or works.

## 4. Completed R01 Minimal Pilot

The first implementation/run is complete. It used a frozen 5,000/500/500 dataset, an independent verifier, deterministic baselines, an ordered MLP and a set encoder.

- 14 integration tests passed.
- Reference solver and handwritten baseline each solved 500/500 test equations.
- All six learned-policy seed runs solved 0/500 test equations.
- Teacher-forced accuracy and closed-loop success diverged sharply.

The handwritten baseline saturates this benchmark. The experiment is an infrastructure/competence check, not evidence of learned sequential reasoning. It does not falsify the wider shared-controller hypothesis.

## 5. Proposed follow-up — not authorized

The only immediate proposal is to score trained policies on states visited by their own rollouts using teacher-forced targets, then compare with reference-trajectory accuracy. This can distinguish visited-state distribution shift from a state-encoding/action-scoring problem.

A separate narrow task and explicit approval are required before Sarvam executes it. Do not alter the frozen R01 benchmark or add domains/architectures first.

## 6. Future research sequence

These are strategic possibilities, not active implementation instructions:
- **CSP/SAT:** bounded assignment semantics, independent witness/certificate checks and transparent DPLL/heuristic baselines.
- **Graph planning:** deterministic transitions, preconditions/effects, recovery and independent goal verification; compare BFS/Dijkstra/A* controls.
- **Shared versus specialist comparison:** joint training, zero-shot/few-shot transfer and target specialists, with per-domain positive/negative transfer.
- **Compositional/long-horizon evaluation:** unseen operator combinations, dependency depth, renaming, distractors and recovery.
- **Conditional expansion:** memory, search, world models, adaptive compute/halting and language grounding only when failure analysis motivates them.

## 7. Responsibilities

| Role | Responsibility |
|---|---|
| ChatGPT | Research synthesis, architecture, task contracts, experimental design, review and research repository maintenance |
| Sarvam | Implementation/experiments only from an explicit current approved task |
| User | GPU/framework infrastructure and major direction approval |

A draft is not authorization. Each task must record starting commit, commands, tests, evidence, limitations and commit SHA.

## 8. Progress and stop conditions

A plan is not an implementation; a schema is not a capability; a deterministic solver is not a learned reasoning result; passing tests is not OOD evidence.

Pause if policy-visible data leaks oracle labels/future actions; adapters make strategic choices; verifier shares critical logic with executor/generator; trivial heuristics saturate an OOD task; shared-model averages hide domain regressions; search dominates but is presented as learned reasoning; or scale-up precedes data integrity and training-fit evidence.

## 9. Current status

- Strategic direction and literature review: complete as research design.
- Shared protocol, multi-domain curriculum and experiment matrix: proposals/contracts.
- R01 Minimal Pilot: complete; report in implementation repository.
- Own-rollout-state diagnostic: proposed only, not authorized or scheduled.
- CSP/SAT and graph planning: future candidates, not active tasks.
- General reasoning capability: not established.
- GPU/framework infrastructure: independent workstream.
- Historical MicroMind/K2 and F00–F17 work: archived; do not restart.
