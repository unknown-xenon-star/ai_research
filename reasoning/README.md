# Reasoning Research Programme

**Status:** Strategic architecture is retained, but the next experiment is now the bounded [R01 Minimal Pilot](R01_MINIMAL_PILOT.md). The larger R01/R02 design package is parked; do not execute its old task drafts.
**Purpose:** Develop and test reusable reasoning capabilities across mathematical, logical, algorithmic and planning tasks.
**Implementation substrate:** alphamax7/ffhq-diffusion-rs (repository name only; it does not imply an FFHQ dataset).
**Research record:** This directory. Historical MicroMind/K2 work is not the new programme's scope.

## Objective

Test whether a shared learned controller, operating through domain-specific typed adapters, can represent problems, select and execute useful operations, maintain state, detect/correct errors and transfer procedures to unseen structures and compositions.

Success requires independently verified solutions on frozen tests, transparent baselines, reproducibility and accounting for all model/environment/verifier/search work.

## Current research status

G0 research deliverables are complete:
- [General reasoning architecture](GENERAL_REASONING_ARCHITECTURE.md) — governing direction.
- [Research review](RESEARCH_REVIEW_GENERAL_REASONING.md) — literature, competing architectures and training approaches.
- [Shared controller specification](SHARED_CONTROLLER_SPEC.md) — typed task/state/action/trace/feedback/adapter contracts.
- [Multi-domain curriculum](MULTI_DOMAIN_CURRICULUM.md) — algebra, CSP/SAT, graph planning, algorithms, composition and later language grounding.
- [Architecture experiment matrix](ARCHITECTURE_EXPERIMENT_MATRIX.md) — hypotheses, ablations, baselines, OOD axes and statistics.
- [Revised programme plan](REVISED_PROGRAMME_PLAN.md) — phases, ownership and gates.
- [Architecture proposal](ARCHITECTURE_PROPOSAL.md)
- [Data and evaluation protocol](DATA_AND_EVALUATION.md)
- [Roadmap](ROADMAP.md)

R01 remains a narrow algebraic sequential-control/interface benchmark, not the programme objective. The original R02 task was not given to Sarvam and has not been implemented. A revised R02 draft is prepared separately; it is not an execution authorization.

## Immediate next step

Implement the [R01 Minimal Pilot task](R01_MINIMAL_PILOT_TASK.md) using the [pilot specification](R01_MINIMAL_PILOT.md). The focused [pilot research review](R01_PILOT_RESEARCH_REVIEW.md) records the literature basis, limitations and interpretation rules: a small equation-transformation benchmark with 5,000 train, 500 validation and 500 test equations, an independent verifier, a handwritten baseline and two small learned policies. This pilot is the experiment to test first. The previous full R01/R02 specifications are parked and must not be mixed into this run. No second domain or broad framework expansion.

## Workstream ownership

| Workstream | Owner | Scope |
|---|---|---|
| GPU/framework infrastructure | User + implementation agent | device ownership, dispatch, parity, memory, performance |
| Reasoning research | ChatGPT research lead | architecture, hypotheses, data, training/evaluation, review and research docs |
| Implementation | Sarvam | only explicit, current, approved task |

## Non-goals

- No fixed parameter target or immediate large model.
- No assumed winner among feed-forward, recurrence, attention, memory, search or neural-symbolic designs.
- No dataset inference from repository naming.
- No migration of historical U-Net, LLM or K2 experiments.
- No broad reasoning or intelligence claims from R01.

**Core principle:** deterministic tools may execute selected primitives and independently verify outcomes; they must not silently solve the benchmark on the model's behalf.
