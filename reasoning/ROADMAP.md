# Reasoning Programme Roadmap

**Status (2027-01-01):** R01 Minimal Pilot run complete; acceptance review open and correctness repair pending. R2-00 implementation evidence closeout is complete and reviewed. R2-01 implementation exists, but its action schema is saturated: random-legal, heuristic and learned policies all score 100%. **Current authorized R2 task: R2-01B**, to establish a non-saturated action-selection benchmark before R2-02.

## R01 — Minimal linear-equation pilot

**Run status: COMPLETE. Acceptance review: OPEN.**

The amended run reports 16 integration tests passed; reference/handwritten policies at 500/500; and all six learned runs at 0/500. Teacher-forced accuracy is about 0.629 train / 0.619 validation. The train teacher metric covers the first 2,000 of 38,321 pairs; train rollout covers the first 500 of 5,000 equations.

The audit found scale-action legality mismatches in executor and verifier, opaque-ID-dependent canonical targets, ID-ordered candidate-pair features, a non-independent handwritten baseline, unclear metric denominators and an absent committed JSON artifact. See [R01_REPORT_AUDIT.md](R01_REPORT_AUDIT.md).

**Authorized corrective task — pending implementation:** follow [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md). Only after correctness and evidence gates pass, run the 100-state teacher-set fit diagnostic and then consider the gated [R01 model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md). Do not start another full R01 training run before those gates.

## R2 — Mathematical and logical reasoning

- [Strategic programme](R2_MATH_LOGIC_PROGRAMME.md)
- [R2-00 technical specification](R2_00_SPECIFICATION.md)
- [Authorized R2-01 implementation task](R2_01_SARVAM_IMPLEMENTATION_TASK.md)

### R2-00 — infrastructure and smoke benchmark

The implementation branch contains typed exact-rational equation transformations, propositional logic semantics/proof states, deterministic datasets, independent checkers, leakage/invariance tests, deterministic baselines and a small learned 22-parameter math candidate scorer.

The latest supplied host output reports 16/16 R2-00 integration tests passing; balanced entailment labels (150/150 train and 50/50 in validation, structural, depth and adversarial splits); zero reported duplicate IDs, semantic cross-split overlaps/duplicates, structural-holdout overlaps, visible-root leaks and visible-trace leaks; learned math policy at 300/300 train and 100/100 on each of four math holdouts; reference and independent rule-based math policies at 100% on every math split; proof reference/rule-based at 100/100 and random legal at 0/100.

These are bounded smoke-manifest results, not proof of general reasoning. The R2-00 implementation report, full 16-test output, regenerated JSON and implementation plan are committed; the uploaded JSON was checked byte-for-byte against the committed JSON. R2-00 implementation evidence closeout is complete at commit `59dffc0`. See [R2_00_RESULTS_REVIEW_2027-01-01.md](R2_00_RESULTS_REVIEW_2027-01-01.md).

### R2 milestones

| Milestone | Goal | Gate |
|---|---|---|
| R2-00 | Typed math/logic infrastructure, datasets, independent verification and smoke baselines | Gates A–E in R2_00_SPECIFICATION.md; current report/results/test evidence reconciled |
| R2-01 | Exact rational expression-tree foundation and first learned scorer (implemented; saturated evaluation) | Semantics/checker/dataset evidence present; learned action-selection claim not accepted |
| R2-01B | Corrective non-saturated expression action-selection benchmark | Valid non-progressing actions, finite-budget discrimination, set-valued target learning; learned beats random on sealed tests |
| R2-02 | Logical foundation | Propositional and bounded predicate deductions valid on held-out structures; blocked until R2-01B review |
| R2-03 | Shared reasoning core | Reproducible comparison with specialist baselines |
| R2-04 | Long-horizon memory and recovery | Measured depth scaling and recovery |
| R2-05 | Joint math/logic training | Measure positive and negative transfer |
| R2-06 | Generalization benchmark | Sealed structural, compositional and adversarial tests |
| R2-07 | Capacity scaling | Controlled size/compute comparison |

### Current authorized task: R2-01B

R2-00 closeout is complete at implementation commit `59dffc0` and has been reviewed. R2-01 implementation is also present, with report, plan, tests and JSON. Its key finding is that every legal action is a valid reduction, so random-legal, heuristic and learned policies all achieve 100% completion. This makes the rollout score non-discriminative; R2-01 is not accepted as evidence of learned action selection.

Sarvam must read and execute [R2_01B_SARVAM_IMPLEMENTATION_TASK.md](R2_01B_SARVAM_IMPLEMENTATION_TASK.md). Preserve the exact evaluator and historical R2-01 artifacts. Add a bounded valid-but-non-progressing action, define a finite-budget objective and set-valued progress targets, then demonstrate that random legal play is materially worse and the learned policy beats it across seeds on sealed evaluation data. If the environment remains saturated, stop and report failure rather than inflating results.

**Do not start R2-02 until R2-01B passes its correctness and discriminability gates and receives research review.**
## Future programme principles

- Keep R01 repair and R2 work separate.
- Do not infer reasoning from parameter count or training accuracy.
- Score final answers, intermediate validity, proof completeness, depth and recovery separately.
- Compare domain specialists against shared models and disclose negative transfer.
- Audit verifier leakage and all external tool use.
- Preserve superseded historical records; do not revive archived R01/R02 drafts.
