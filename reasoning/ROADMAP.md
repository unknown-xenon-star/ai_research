# Reasoning Programme Roadmap

**Status (2027-01-01):** R01 Minimal Pilot run complete; acceptance review open and correctness repair authorized. R2 mathematical/logical reasoning programme defined as strategic research design only. GPU/framework infrastructure proceeds independently.

## R01 — Minimal linear-equation pilot

**Run status: COMPLETE. Acceptance review: OPEN.**

The amended run reports 16 integration tests passed; reference/handwritten policies at 500/500; and all six learned runs at 0/500. Teacher-forced accuracy is about 0.629 train / 0.619 validation. The train teacher metric covers the first 2,000 of 38,321 pairs; train rollout covers the first 500 of 5,000 equations.

The audit found scale-action legality mismatches in executor and verifier, opaque-ID-dependent canonical targets, ID-ordered candidate-pair features, a non-independent handwritten baseline, unclear metric denominators and an absent committed JSON artifact. See [R01_REPORT_AUDIT.md](R01_REPORT_AUDIT.md).

**Authorized corrective task — pending implementation:** follow [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md). Only after correctness and evidence gates pass, run the 100-state teacher-set fit diagnostic and then consider the gated [R01 model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md). Do not start another full R01 training run before those gates.

## R2 — Mathematical and logical reasoning

**Status: STRATEGIC DESIGN COMPLETE; IMPLEMENTATION NOT AUTHORIZED.**

Full specification: [R2_MATH_LOGIC_PROGRAMME.md](R2_MATH_LOGIC_PROGRAMME.md).

Objective: develop strong mathematical and logical problem-solving capability, emphasizing multi-step reasoning, valid proof traces, compositional generalization, working memory, error detection and recovery.

Proposed architecture:
- Typed mathematical expression/equation representations and typed logical formula/proof-state representations.
- A shared neural reasoning controller as a testable hypothesis, not an assumption.
- Domain-specific math and logic adapters.
- Transformer-style relational interaction, iterative/recurrent refinement and explicit working memory, each subject to ablation.
- Independent verifiers and optional budgeted search, with tool use separately measured.

Proposed scale ladder: 10–30M, 50–100M and 200–500M parameters. Actual starting scale must follow measured GPU memory and throughput. No R2 model or measured parameter count exists.

### R2 milestones

| Milestone | Goal | Gate |
|---|---|---|
| R2-00 | Typed task schemas, generators, splits, independent checkers | State/action contracts and checkers validated |
| R2-01 | Mathematical foundation | Exact arithmetic and short algebraic traces generalize to held-out templates |
| R2-02 | Logical foundation | Propositional and bounded predicate deductions valid on held-out structures |
| R2-03 | Shared reasoning core | Reproducible comparison with specialist baselines |
| R2-04 | Long-horizon memory and recovery | Measured depth scaling and recovery |
| R2-05 | Joint math/logic training | Measure positive and negative transfer |
| R2-06 | Generalization benchmark | Sealed structural, compositional and adversarial tests |
| R2-07 | Capacity scaling | Controlled size/compute comparison |

### First R2 implementation slice

When separately authorized, begin with R2-00 plus a narrow vertical slice: typed math and propositional-logic states, independent validators, structural data splits, and a typed-action baseline. Do not begin with the full curriculum or a large model. A research specification is not implementation authorization.

## Future programme principles

- Keep R01 repair and R2 design separate.
- Do not infer reasoning from parameter count or training accuracy.
- Score final answers, intermediate validity, proof completeness, depth and recovery separately.
- Compare domain specialists against shared models and disclose negative transfer.
- Audit verifier leakage and all external tool use.
- Sarvam implements only a separate explicit, current, approved task; the user controls major infrastructure and direction decisions.
- Preserve superseded historical records; do not revive archived R01/R02 drafts.
