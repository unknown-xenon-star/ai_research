# Reasoning Research Programme

**Status (2027-01-01):** R01 Minimal Pilot execution is complete; acceptance remains open. A bounded correctness-repair task is authorized and pending implementation/evidence: [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md). Sarvam execution has not yet been verified.
**Purpose:** Develop and test reusable reasoning capabilities across mathematical, logical, algorithmic and planning tasks.
**Implementation substrate:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs) (repository name only; it does not imply an FFHQ dataset).

## Objective

Test whether a shared learned controller, operating through domain-specific typed adapters, can represent problems, select and execute useful operations, maintain state, detect/correct errors and transfer procedures to unseen structures and compositions. This remains a research hypothesis, not an established capability.

## Current experiment — R01 Minimal Pilot

**Run status: COMPLETE. Acceptance review: OPEN.**

- [Frozen specification](R01_MINIMAL_PILOT.md)
- [Completed task record](R01_MINIMAL_PILOT_TASK.md)
- [Pre-run research review](R01_PILOT_RESEARCH_REVIEW.md)
- [Current implementation/results report](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)
- [Report audit](R01_REPORT_AUDIT.md)
- [Authorized correctness-repair task](R01_REPAIR_TASK.md)
- [Gated learned-model improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md)

The second amended run used 5,000 train, 500 validation and 500 test equations with four test presentations per equation. The current report records:
- 16 integration tests passed (reported; not independently rerun here).
- Reference and handwritten policies: 500/500.
- Random legal policy: 0/500 equations (51/2,000 presentations).
- Ordered MLP: 0/500 for each of three seeds.
- Set encoder: 0/500 for each of three seeds.
- Teacher-forced accuracy: about 0.629 train / 0.619 validation. Train accuracy is computed on the first 2,000 of 38,321 teacher pairs.
- Every learned run fails all 2,000 test presentations through an invalid combine.

The reference and handwritten policies are the same function, not independent strategies. The run does not demonstrate learned sequential reasoning.

## Audit findings

The report audit found:
1. Scale legality does not match the written action contract; the independent verifier duplicates the mismatch.
2. The canonical teacher tie-break can depend on opaque IDs.
3. Candidate pair feature order follows IDs, so state pooling alone does not prove full policy equivariance.
4. The train teacher-accuracy and train-rollout metrics use subsets whose denominators should be explicit.
5. The claimed `r01_results.json` artifact is absent from the current implementation Git tree.

See [R01_REPORT_AUDIT.md](R01_REPORT_AUDIT.md) for source-level details.

## Authorized corrective task — pending implementation

The separate [R01 correctness-repair task](R01_REPAIR_TASK.md) authorizes only the narrow fixes and validation gates listed there. First correct executor/verifier legality and opaque-ID/term-order invariance; then fix baseline disclosure and reporting artifacts. Run the 100-state teacher-set fit diagnostic only after those correctness and evidence gates pass. After that prerequisite, use the [R01 model-improvement plan](R01_MODEL_IMPROVEMENT_PLAN.md) for controlled loss and cardinality-aware pooling experiments; candidate-conditioned scoring is conditional on the ablation results. No on-policy retraining, benchmark enlargement or second domain is authorized.

## Strategic research background

The general reasoning architecture, literature review, shared-controller specification, multi-domain curriculum, architecture experiment matrix, data/evaluation protocol, architecture proposal, revised programme plan and roadmap are strategic designs, not active implementation tasks.

See [ARCHIVE.md](ARCHIVE.md) for superseded pre-pilot R01/R02 designs.

## Workstream ownership

| Workstream | Owner | Scope |
|---|---|---|
| GPU/framework infrastructure | User + implementation agent | device ownership, dispatch, parity, memory, performance |
| Reasoning research | ChatGPT research lead | hypotheses, architecture, data, training/evaluation design, review and research docs |
| Implementation | Sarvam | only explicit, current, approved tasks |

**Core principle:** deterministic tools may execute selected primitives and independently verify outcomes; they must not silently solve the benchmark on the model's behalf.
