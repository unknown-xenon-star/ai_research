# Research workspace

This repository is the research record and instruction index for work implemented in [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs).

## Current status — 1 January 2027

The **R01 Minimal Pilot run is complete as an experiment, but acceptance remains open**. A bounded correctness-repair task is authorized; implementation and validation are pending. The current second-run report is [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md); see the [R01 report audit](reasoning/R01_REPORT_AUDIT.md).

The current report records 16 passing integration tests; 500/500 for the reference and handwritten baselines; 0/500 for each learned model/seed; and approximately 0.629 train / 0.619 validation teacher-forced accuracy. These are reported results, not independently rerun here.

**Authorized R01 follow-up:** [R01 correctness-repair task](reasoning/R01_REPAIR_TASK.md). Sarvam execution is not yet verified; no fixes or new runs are claimed. R01 model-improvement experiments remain gated by correctness acceptance and the 100-state teacher-fit diagnostic. Do not start on-policy training under R01.

## R2 — Mathematical and logical reasoning

A new strategic programme is defined in [R2_MATH_LOGIC_PROGRAMME.md](reasoning/R2_MATH_LOGIC_PROGRAMME.md). Its objective is a substantially more capable mathematical and logical reasoning system, prioritizing multi-step depth, compositional generalization, valid proofs, explicit working memory and recovery from errors.

R2 proposes a hybrid neural architecture with typed mathematical and logical representations, a shared reasoning controller under test, domain-specific adapters, iterative/recurrent refinement, and independent verification. Proposed scale tiers range from 10–30M to 200–500M parameters, subject to measured hardware and controlled scaling experiments. These are design targets, not implemented model sizes.

**R2 status: active experimental programme.** R2-00, R2-01B and R2-01C are completed bounded experiments. R2-01B exposed action-selection shortcuts; R2-01C introduced state-dependent costs and budgets and reported strong learned-policy results against a bias-only baseline on its held-out splits. These results support a bounded structural decision-making claim, not broad reasoning. The current authorized task is [R2-02 — Multi-Step Goal-Directed Planning](reasoning/R2_02_TASK.md), which tests multi-step planning with exact symbolic transitions and an independent BFS oracle. Sarvam is to implement it in `alphamax7/ffhq-diffusion-rs` on branch `r2-02`. No R2-02 implementation or results are claimed yet.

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
