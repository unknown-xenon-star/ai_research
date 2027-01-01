# Reasoning Research Programme

**Status (2027-01-01):** The R01 Minimal Pilot is complete. No new implementation task is active. The single proposed next diagnostic is documented below but has not been authorized as an execution task.
**Purpose:** Develop and test reusable reasoning capabilities across mathematical, logical, algorithmic and planning tasks.
**Implementation substrate:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs) (repository name only; it does not imply an FFHQ dataset).

## Objective

Test whether a shared learned controller, operating through domain-specific typed adapters, can represent problems, select and execute useful operations, maintain state, detect/correct errors and transfer procedures to unseen structures and compositions.

Success requires independently verified solutions on frozen tests, transparent baselines, reproducibility and accounting for all model/environment/verifier/search work. This remains a research hypothesis, not an established capability.

## Current experiment — R01 Minimal Pilot

**Status: COMPLETE.**

- [Frozen specification](R01_MINIMAL_PILOT.md)
- [Completed implementation task](R01_MINIMAL_PILOT_TASK.md)
- [Pre-run research review and post-run pointer](R01_PILOT_RESEARCH_REVIEW.md)
- [Implementation and results report](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)

The pilot tested one-variable linear-equation transformations: 5,000 train, 500 validation and 500 test equations, with four test presentations per equation.

Results:
- Reference solver: 500/500 test equations.
- Handwritten balancing policy: 500/500.
- Random legal policy: 0/500 equations (47/2,000 individual presentations).
- Ordered MLP: 0/500 for each of three seeds.
- Set encoder: 0/500 for each of three seeds.
- Integration tests: 14 passed, 0 failed.

Teacher-forced accuracy was high for some runs (up to 98.9%) but no learned run solved a train, validation or test equation in closed-loop evaluation. The handwritten policy saturates the benchmark, so this pilot is an infrastructure/competence check rather than evidence of learned general reasoning.

## Proposed next diagnostic — not yet an execution task

Measure teacher-forced action accuracy on states visited by each trained policy's own rollouts. Compare it against accuracy on reference-solver states. This distinguishes a shift in visited-state distribution from a weakness in state encoding/action scoring. Do not expand the benchmark or add architectures before this diagnostic is understood.

**Authorization state:** proposal only. Sarvam must not start it from this README or from the completed R01 task.

## Strategic research background

These documents describe the long-term research direction; they are not active implementation tasks:

- [General reasoning architecture](GENERAL_REASONING_ARCHITECTURE.md) — governing hypothesis and decomposition.
- [General reasoning research review](RESEARCH_REVIEW_GENERAL_REASONING.md) — literature and competing architectures/training approaches.
- [Shared controller specification](SHARED_CONTROLLER_SPEC.md) — typed task/state/action/trace/feedback/adapter contracts.
- [Multi-domain curriculum](MULTI_DOMAIN_CURRICULUM.md) — proposed task families and OOD axes.
- [Architecture experiment matrix](ARCHITECTURE_EXPERIMENT_MATRIX.md) — hypotheses, ablations, baselines and statistics.
- [Data and evaluation protocol](DATA_AND_EVALUATION.md) — programme-wide data/evaluation requirements.
- [Architecture proposal](ARCHITECTURE_PROPOSAL.md) — supporting module mapping.
- [Revised programme plan](REVISED_PROGRAMME_PLAN.md) and [roadmap](ROADMAP.md) — future phases and gates.

## Historical / superseded designs

See [ARCHIVE.md](ARCHIVE.md). The oversized R01 benchmark, its old task contract/design review, and the R02 implementation drafts are preserved for provenance only. They are not current specifications or execution instructions.

## Workstream ownership

| Workstream | Owner | Scope |
|---|---|---|
| GPU/framework infrastructure | User + implementation agent | device ownership, dispatch, parity, memory, performance |
| Reasoning research | ChatGPT research lead | hypotheses, architecture, data, training/evaluation design, review and research docs |
| Implementation | Sarvam | only explicit, current, approved tasks |

## Non-goals

- No fixed parameter target or immediate large model.
- No assumed winner among feed-forward, recurrence, attention, memory, search or neural-symbolic designs.
- No dataset inference from repository naming.
- No migration of historical U-Net, LLM or K2 experiments.
- No broad reasoning or intelligence claims from R01.

**Core principle:** deterministic tools may execute selected primitives and independently verify outcomes; they must not silently solve the benchmark on the model's behalf.
