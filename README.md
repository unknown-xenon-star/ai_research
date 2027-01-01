# Research workspace

This repository is the research record and instruction index for work implemented in [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs).

## Current status — 1 January 2027

The **R01 Minimal Pilot run is complete as an experiment, but acceptance remains open**. A bounded correctness-repair task is now authorized; implementation and validation are pending. The current second-run report is [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md); see the [R01 report audit](reasoning/R01_REPORT_AUDIT.md).

The current report records 16 passing integration tests; 500/500 for the reference and handwritten baselines; 0/500 for each learned model/seed; and approximately 0.629 train / 0.619 validation teacher-forced accuracy. These are reported results, not independently rerun here.

The audit found a scale-action precondition mismatch shared by the executor and verifier, opaque-ID-dependent teacher-target tie-breaking, and ID-ordered candidate argument features. It also found that the claimed `r01_results.json` is absent from the Git tree and that training metrics use subsets not labelled in the report. Full environment/verifier conformance is therefore **not yet established**.

**Authorized follow-up:** [R01 correctness-repair task](reasoning/R01_REPAIR_TASK.md). After its acceptance gates and the 100-state teacher-fit diagnostic, use the [R01 model-improvement plan](reasoning/R01_MODEL_IMPROVEMENT_PLAN.md) for controlled loss, cardinality-aware pooling and (only if needed) candidate-conditioned scoring experiments. Sarvam execution is not yet verified; no fixes or new runs are claimed. Do not start on-policy training or another domain.

## Research direction

The long-term hypothesis is that a shared learned controller, using domain-specific typed adapters, may acquire reusable procedures across mathematical, logical, algorithmic and planning tasks. This remains a hypothesis; R01 does not establish broad reasoning or cross-domain transfer.

The architecture and background are in [reasoning/README.md](reasoning/README.md). Superseded R01/R02 designs remain historical; do not execute them.

**Repository naming:** ffhq-diffusion-rs is the implementation repository's name; it does not imply FFHQ dataset usage.

## Workstream ownership

- GPU/framework infrastructure proceeds independently.
- Research defines hypotheses, representations, datasets, evaluation and acceptance criteria.
- Sarvam implements only an explicit, current, approved task.

## Historical records

- [MicroMind/K2](findings.md), [procedure](procedure.md), [proof](proof/), [Cycle 001–010](instructions/), and [Cycle 010 evidence review](cycle-010-evidence-review.md) remain historical; do not restart them.
- [Framework refactor history](framework/README.md) preserves F00–F17; do not create F18 or restart F00.
