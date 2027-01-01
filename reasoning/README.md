# Reasoning Research Programme

**Status (2027-01-01):** R01 Minimal Pilot execution is complete; acceptance remains open. R2-00 implementation evidence closeout is complete and reviewed. R2-01 implementation is present, but its learned-action-selection objective is saturated and research acceptance is blocked. **Current authorized R2 task: R2-01B**, a corrective non-saturated action-selection experiment.
**Implementation substrate:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs) (repository name only; it does not imply an FFHQ dataset).

## R2 — Mathematical and logical reasoning

- [Strategic programme](R2_MATH_LOGIC_PROGRAMME.md)
- [R2-00 technical specification](R2_00_SPECIFICATION.md)
- [R2-01 Sarvam implementation task](R2_01_SARVAM_IMPLEMENTATION_TASK.md)
- [Programme roadmap](ROADMAP.md)

R2 aims for strong, measurable mathematical and logical problem-solving: multi-step derivations, valid proof traces, compositional generalization, working memory, error detection and recovery.

### R2-00 — infrastructure and first benchmark

The R2-00 implementation provides exact-rational one-variable linear equation transformations; propositional logic formulae, truth-table entailment and a bounded proof calculus; deterministic datasets and leakage audits; independent checkers and invariance tests; reference, independent rule-based, random-legal and a small 22-parameter learned typed-action baseline.

The supplied results JSON was compared byte-for-byte with the committed implementation JSON; the R2-00 report and captured 16-test output are also present and consistent. R2-00 implementation closeout is complete at implementation commit `59dffc0`. The 22-parameter scorer's 100% bounded-manifest results are not evidence of general mathematical reasoning. See [R2_00_RESULTS_REVIEW_2027-01-01.md](R2_00_RESULTS_REVIEW_2027-01-01.md).

### R2-01 — implementation reviewed; learning claim not accepted

R2-01 has been implemented in `ffhq-diffusion-rs`, with exact rational expression trees, an independent checker, deterministic holdouts and a 3,108-parameter tree encoder. However, every legal action is a valid reduction and random-legal play also scores 100% on every split. Its rollout metric therefore cannot demonstrate learned action selection. See [R2_01_REVIEW_AND_REDESIGN.md](R2_01_REVIEW_AND_REDESIGN.md).

The current instruction is [R2_01B_SARVAM_IMPLEMENTATION_TASK.md](R2_01B_SARVAM_IMPLEMENTATION_TASK.md): add a bounded, independently checked non-progressing action and establish a genuinely discriminative finite-budget benchmark. R2-02 remains blocked until this repair is reviewed.

## R01 — Minimal linear-equation pilot

**Run status: COMPLETE. Acceptance review: OPEN.**

- [Frozen specification](R01_MINIMAL_PILOT.md)
- [Completed task record](R01_MINIMAL_PILOT_TASK.md)
- [Current implementation/results report](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)
- [Report audit](R01_REPORT_AUDIT.md)
- [Authorized correctness-repair task](R01_REPAIR_TASK.md)
- [Gated learned-model improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md)

The amended run reports 16 integration tests passed; reference and handwritten policies at 500/500; and all six learned runs at 0/500. These are reported results, not independently rerun here. The handwritten baseline aliases the reference function, and train metrics use subsets whose denominators must be explicit. R01 acceptance remains open pending its correctness/evidence repair.

## Programme principles

- Use typed, domain-appropriate representations; do not force a lossy universal ontology.
- Keep deterministic execution and independent verification separate from learned reasoning.
- Measure trace validity, depth, structural generalization and recovery—not only final-answer accuracy.
- Compare shared and specialist models; measure negative transfer.
- Treat model scale as an experimental variable, not evidence of intelligence.
- Every implementation phase requires a current, explicit task. Archived or superseded tasks are not executable.

See [ROADMAP.md](ROADMAP.md) for milestones and [ARCHIVE.md](ARCHIVE.md) for superseded designs.
