# Reasoning Research Programme

**Status (2027-01-01):** R01 Minimal Pilot execution is complete; acceptance remains open. R2-00 has a fresh supplied host run with 16/16 tests passing and the R2-00A/R2-00B results generated. The implementation report and committed evidence artifacts still require reconciliation with that run. **Current authorized R2 task: R2-01**, whose first phase is to close out the R2-00 evidence before adding new work.
**Implementation substrate:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs) (repository name only; it does not imply an FFHQ dataset).

## R2 — Mathematical and logical reasoning

- [Strategic programme](R2_MATH_LOGIC_PROGRAMME.md)
- [R2-00 technical specification](R2_00_SPECIFICATION.md)
- [R2-01 Sarvam implementation task](R2_01_SARVAM_IMPLEMENTATION_TASK.md)
- [Programme roadmap](ROADMAP.md)

R2 aims for strong, measurable mathematical and logical problem-solving: multi-step derivations, valid proof traces, compositional generalization, working memory, error detection and recovery.

### R2-00 — infrastructure and first benchmark

The R2-00 implementation provides exact-rational one-variable linear equation transformations; propositional logic formulae, truth-table entailment and a bounded proof calculus; deterministic datasets and leakage audits; independent checkers and invariance tests; reference, independent rule-based, random-legal and a small 22-parameter learned typed-action baseline.

The supplied results JSON records balanced entailment labels, zero reported leakage/overlap counts, and 100% learned-policy completion on all five bounded math splits (700 tasks total). The learned scorer has 22 parameters and is not a general reasoning model. A detailed, provenance-labelled review is recorded in [R2_00_RESULTS_REVIEW_2027-01-01.md](R2_00_RESULTS_REVIEW_2027-01-01.md). The separately supplied host output reports **16/16 tests passing**; that count is not contained in the JSON. These are bounded-manifest results, not evidence of general mathematical reasoning. The implementation repository's report, test output and JSON still require reconciliation against current source and run provenance before R2-00 is formally closed.

### R2-01 — authorized mathematical foundation task

[R2_01_SARVAM_IMPLEMENTATION_TASK.md](R2_01_SARVAM_IMPLEMENTATION_TASK.md) is the current implementation instruction. Phase 0 requires the R2-00 evidence reconciliation and commit. The new bounded task then adds exact rational expression-tree evaluation with typed local reductions, an independent checker, structural/compositional/depth holdouts, and a small tree-aware learned candidate scorer.

R2-01 is not a general mathematics model. It does not authorize logic-policy training, joint math/logic training, large-scale training or model scaling. No broader capability claim is authorized.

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
