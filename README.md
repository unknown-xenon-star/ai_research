# Research workspace

This repository is the research record and instruction index for work implemented in [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs).

## Current status — 1 January 2027

The **R01 Minimal Pilot is complete**. Its frozen specification, completed task record and pre-run research review are indexed in [reasoning/](reasoning/README.md). The authoritative implementation/results report is:

- [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)

Key outcome: the independent verification and integration tests passed (14 tests); the deterministic reference and handwritten policy solved 500/500 test equations; the ordered MLP and set encoder each solved 0/500 across all three seeds. The benchmark is therefore a useful infrastructure check but is too easy for the handwritten policy to discriminate learned reasoning. The learned rollout failure needs diagnosis; it is not evidence that general neural reasoning is impossible.

**No follow-up implementation task is currently active.** The report recommends one diagnostic: measure teacher-forced action accuracy on states visited by each policy's own rollouts. That diagnostic has not been turned into an execution task.

## Research direction

The long-term research hypothesis is that a shared learned controller, using domain-specific typed adapters, may acquire reusable procedures across mathematical, logical, algorithmic and planning tasks. This remains a hypothesis. The completed R01 pilot does not establish broad reasoning, transfer across domains or general intelligence.

The architecture and research background are in [reasoning/README.md](reasoning/README.md). The larger pre-pilot R01 benchmark and R02 task drafts are retained only as superseded history; do not execute them.

**Repository naming:** ffhq-diffusion-rs is the implementation repository's name. It does not imply that the FFHQ image dataset is used. Dataset choices must be based on inspected data, provenance and task relevance.

## Workstream ownership

- GPU/framework infrastructure proceeds independently.
- Research defines hypotheses, representations, datasets, evaluation and acceptance criteria.
- Sarvam implements only an explicit, current, approved task.

## Historical records

- [MicroMind/K2 history](findings.md), [procedure](procedure.md), [proof](proof/), [Cycle 001–010 instructions](instructions/), and [Cycle 010 evidence review](cycle-010-evidence-review.md) are historical records. Cycle 010 was the final planned cycle; no confirmatory model training established an architectural advantage. Do not restart it.
- [Framework refactor history](framework/README.md) preserves F00–F17. That sequence is exhausted; do not create F18 or restart F00.
