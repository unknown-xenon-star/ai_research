# Reasoning Research Programme

**Status (2027-01-01):** R01 Minimal Pilot execution is complete; acceptance remains open. R2-00, R2-01B and R2-01C are completed bounded experiments. **Authorized R2 batch: R2-02 through R2-14.** Execute sequentially, starting with R2-02; all current task specifications are prewritten.
**Implementation substrate:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs) (repository name only; it does not imply an FFHQ dataset).

## R2 — Mathematical and logical reasoning

- [Strategic programme](R2_MATH_LOGIC_PROGRAMME.md)
- [R2-00 technical specification](R2_00_SPECIFICATION.md)
- [R2-01 Sarvam implementation task](R2_01_SARVAM_IMPLEMENTATION_TASK.md)
- [Programme roadmap](ROADMAP.md)
- [R2-01C experiment record](R2_01C_RESULTS_RECORD.md)
- [R2-02 Sarvam implementation task](R2_02_TASK.md)
- [R2-03 task](R2_03_TASK.md)
- [R2-04 task](R2_04_TASK.md)
- [R2-05 task](R2_05_TASK.md)
- [R2-06 task](R2_06_TASK.md)
- [R2-07 task](R2_07_TASK.md)
- [R2-08 task](R2_08_TASK.md)
- [R2-09 task](R2_09_TASK.md)
- [R2-10 task](R2_10_TASK.md)
- [R2-11 task](R2_11_TASK.md)
- [R2-12 task](R2_12_TASK.md)
- [R2-13 task](R2_13_TASK.md)
- [R2-14 task](R2_14_TASK.md)

R2 aims for strong, measurable mathematical and logical problem-solving: multi-step derivations, valid proof traces, compositional generalization, working memory, error detection and recovery.

### R2-00 — infrastructure and first benchmark

The R2-00 implementation provides exact-rational one-variable linear equation transformations; propositional logic formulae, truth-table entailment and a bounded proof calculus; deterministic datasets and leakage audits; independent checkers and invariance tests; reference, independent rule-based, random-legal and a small 22-parameter learned typed-action baseline.

The supplied results JSON was compared byte-for-byte with the committed implementation JSON; the R2-00 report and captured 16-test output are also present and consistent. R2-00 implementation closeout is complete at implementation commit `59dffc0`. The 22-parameter scorer's 100% bounded-manifest results are not evidence of general mathematical reasoning. See [R2_00_RESULTS_REVIEW_2027-01-01.md](R2_00_RESULTS_REVIEW_2027-01-01.md).

### R2-01 — implementation reviewed; learning claim not accepted

R2-01 has been implemented in `ffhq-diffusion-rs`, with exact rational expression trees, an independent checker, deterministic holdouts and a 3,108-parameter tree encoder. However, every legal action is a valid reduction and random-legal play also scores 100% on every split. Its rollout metric therefore cannot demonstrate learned action selection. See [R2_01_REVIEW_AND_REDESIGN.md](R2_01_REVIEW_AND_REDESIGN.md).

R2-01B is retained as a diagnostic milestone: it exposed that a policy could achieve perfect scores through a constant reduce preference, so its results were not evidence of learned structural reasoning. R2-01C then introduced state-dependent action costs and a finite budget. Its reported results showed the learned encoder outperforming the bias-only baseline across the stated held-out splits. The task was nevertheless narrow: a bounded operator-scheduling problem, not general reasoning. See [R2-01C experiment record](R2_01C_RESULTS_RECORD.md).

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

R2-02 through R2-14 are prewritten and authorized as a sequential batch. Start with [R2-02](R2_02_TASK.md), then follow the numbered task links above in order. Each task specifies its own branch, objective, independent checker/oracle, holdouts, baselines, evidence and stop condition. Do not skip ahead or run dependent branches in parallel. See [ROADMAP.md](ROADMAP.md) for milestones and [ARCHIVE.md](ARCHIVE.md) for superseded designs.
