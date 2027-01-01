# Reasoning Research Programme

**Status (2027-01-01):** R01 Minimal Pilot execution is complete; acceptance remains open. Its bounded correctness-repair task is authorized and pending evidence. R2 is now defined as a strategic mathematical and logical reasoning programme; it is not yet an implementation task.
**Implementation substrate:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs) (repository name only; it does not imply an FFHQ dataset).

## R2 — Mathematical and logical reasoning

See the full [R2 programme specification](R2_MATH_LOGIC_PROGRAMME.md).

R2's goal is to develop strong, measurable mathematical and logical problem-solving ability, with emphasis on:
- Multi-step algebraic and mathematical reasoning.
- Propositional and predicate logic, deduction and proof construction.
- Explicit intermediate state and working memory.
- Compositional generalization to unseen structures and longer reasoning horizons.
- Detection of invalid steps, backtracking and recovery.
- Independently verifiable solutions and proof traces.

The proposed system is hybrid rather than next-token-only: typed math and logic representations, a shared neural reasoning core under test, domain-specific adapters, iterative refinement and independent verifiers. Proposed scale tiers are 10–30M, 50–100M and 200–500M parameters. These are targets for controlled experiments, not existing model sizes or commitments.

**R2 status: strategic design only.** No R2 model exists and no R2 code/training task is authorized. First implementation should be a small vertical slice covering typed state schemas, independent validators, structural data splits and baseline evaluation—not the full model or curriculum.

## R01 — Minimal linear-equation pilot

**Run status: COMPLETE. Acceptance review: OPEN.**

- [Frozen specification](R01_MINIMAL_PILOT.md)
- [Completed task record](R01_MINIMAL_PILOT_TASK.md)
- [Current implementation/results report](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)
- [Report audit](R01_REPORT_AUDIT.md)
- [Authorized correctness-repair task](R01_REPAIR_TASK.md)
- [Gated learned-model improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md)

The amended run reports 16 integration tests passed; reference and handwritten policies at 500/500; and all six learned runs at 0/500. Teacher-forced accuracy is about 0.629 train / 0.619 validation. These are reported results, not independently rerun here. The handwritten baseline aliases the reference function, and the train metrics use subsets whose denominators must be explicit.

The audit found scale-action legality mismatches, opaque-ID-dependent teacher targets, ID-ordered candidate features and missing committed result artifacts. R01 acceptance remains open. Complete the [R01 repair task](R01_REPAIR_TASK.md) before model-improvement experiments. The 100-state teacher-set diagnostic is a prerequisite to the gated [R01 model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md).

## Programme principles

- Use typed, domain-appropriate representations; do not force a lossy universal ontology.
- Keep deterministic execution and independent verification separate from learned reasoning.
- Measure trace validity, depth, structural generalization and recovery—not only final-answer accuracy.
- Compare shared and specialist models; measure negative transfer.
- Treat model scale as an experimental variable, not evidence of intelligence.
- No draft authorizes implementation. Sarvam requires a separate explicit, current task.

See [ROADMAP.md](ROADMAP.md) for milestones and [ARCHIVE.md](ARCHIVE.md) for superseded designs.
