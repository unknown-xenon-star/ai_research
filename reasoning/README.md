# Reasoning Research Programme

**Status (2027-01-01):** R01 Minimal Pilot execution is complete; acceptance remains open. R2 is in milestone R2-00 specification/design; implementation has not been authorized.
**Implementation substrate:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs) (repository name only; it does not imply an FFHQ dataset).

## R2 — Mathematical and logical reasoning

- [Strategic programme](R2_MATH_LOGIC_PROGRAMME.md)
- [R2-00 technical specification](R2_00_SPECIFICATION.md)
- [Programme roadmap](ROADMAP.md)

R2 aims for strong, measurable mathematical and logical problem-solving: multi-step derivations, valid proof traces, compositional generalization, working memory, error detection and recovery.

R2-00 specifies the first narrow vertical slice:
- Exact-rational linear equations with typed mathematical state/action representations.
- Propositional logic formulae and proof-state representations.
- Deterministic generators with structural/compositional splits.
- Independent validators that do not call reference solvers or teacher policies.
- Leakage and invariance tests.
- Reference, rule-based, random-legal and small learned baselines.

**R2-00 is a specification milestone, not implementation authorization.** No R2 model exists and no R2 capability result is claimed. A separate explicit implementation task is required before code or training work.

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
- No draft authorizes implementation. Sarvam requires a separate explicit, current task.

See [ROADMAP.md](ROADMAP.md) for milestones and [ARCHIVE.md](ARCHIVE.md) for superseded designs.
