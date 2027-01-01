# Reasoning Research Programme

**Status:** G0 strategic research and architecture specification COMPLETE. R02 implementation is NOT started and remains gated pending explicit user approval. No neural implementation or training is authorized.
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

## Immediate implementation gate

- [Original R02 task](R02_IMPLEMENTATION_TASK.md) is historical and must not be executed unchanged.
- [Revised R02 task draft](R02_REVISED_TASK_DRAFT.md) scopes R01 as a bounded interface/verification microbenchmark.
- Sarvam must wait for explicit approval before implementation.
- Neural model implementation/training remains out of scope for R02.
- GPU/framework work proceeds independently and is not a prerequisite for CPU-side contracts or tests.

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
