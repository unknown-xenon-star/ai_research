# Reasoning Programme Roadmap

**Status (2027-01-01):** R01 Minimal Pilot run complete; acceptance review open and correctness repair pending. R2 strategic design is complete. **Current R2 milestone: R2-00 specification drafted; implementation not yet authorized.**

## R01 — Minimal linear-equation pilot

**Run status: COMPLETE. Acceptance review: OPEN.**

The amended run reports 16 integration tests passed; reference/handwritten policies at 500/500; and all six learned runs at 0/500. Teacher-forced accuracy is about 0.629 train / 0.619 validation. The train teacher metric covers the first 2,000 of 38,321 pairs; train rollout covers the first 500 of 5,000 equations.

The audit found scale-action legality mismatches in executor and verifier, opaque-ID-dependent canonical targets, ID-ordered candidate-pair features, a non-independent handwritten baseline, unclear metric denominators and an absent committed JSON artifact. See [R01_REPORT_AUDIT.md](R01_REPORT_AUDIT.md).

**Authorized corrective task — pending implementation:** follow [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md). Only after correctness and evidence gates pass, run the 100-state teacher-set fit diagnostic and then consider the gated [R01 model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md). Do not start another full R01 training run before those gates.

## R2 — Mathematical and logical reasoning

**Status: R2-00 SPECIFICATION DRAFTED; IMPLEMENTATION NOT AUTHORIZED.**

- [Strategic programme](R2_MATH_LOGIC_PROGRAMME.md)
- [R2-00 technical specification](R2_00_SPECIFICATION.md)

R2-00 defines the initial architecture boundary, exact-rational linear-equation representation, propositional-logic AST, typed actions, deterministic generators, structural/compositional splits, leakage checks, independent verification, baselines, and acceptance gates.

### R2 milestones

| Milestone | Goal | Gate |
|---|---|---|
| R2-00 | Architecture, representations, datasets, independent verification | Gates A–E in R2_00_SPECIFICATION.md pass |
| R2-01 | Mathematical foundation | Exact arithmetic and short algebraic traces generalize to held-out templates |
| R2-02 | Logical foundation | Propositional and bounded predicate deductions valid on held-out structures |
| R2-03 | Shared reasoning core | Reproducible comparison with specialist baselines |
| R2-04 | Long-horizon memory and recovery | Measured depth scaling and recovery |
| R2-05 | Joint math/logic training | Measure positive and negative transfer |
| R2-06 | Generalization benchmark | Sealed structural, compositional and adversarial tests |
| R2-07 | Capacity scaling | Controlled size/compute comparison |

### R2-00 completion requirements

1. Freeze versioned math and logic state/action contracts.
2. Implement exact-rational linear equations and propositional formulae.
3. Implement independent transition/proof/answer checkers.
4. Build deterministic generators and structural/compositional splits.
5. Audit semantic/structural overlap and model-visible information leakage.
6. Test invariance under renaming, reordering and opaque-ID reassignment.
7. Run reference, independent rule-based, random-legal and small learned baselines.
8. Publish a reproducible report with denominators, hashes, test evidence and resource measurements.

**Do not begin full-scale training.** R2-00 is infrastructure and correctness work, not a model-capability milestone. A research specification is not implementation authorization; Sarvam requires a separate explicit task.

## Future programme principles

- Keep R01 repair and R2 work separate.
- Do not infer reasoning from parameter count or training accuracy.
- Score final answers, intermediate validity, proof completeness, depth and recovery separately.
- Compare domain specialists against shared models and disclose negative transfer.
- Audit verifier leakage and all external tool use.
- Preserve superseded historical records; do not revive archived R01/R02 drafts.
