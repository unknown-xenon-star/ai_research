# Reasoning Research Programme

**Status (2027-01-01):** R01 Minimal Pilot execution is complete; its acceptance review remains open because the report audit found action-contract and ID-invariance defects. No implementation task is currently active.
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

## Next research decision — proposal only

Repair the action semantics and make targets/candidate features ID-invariant, close the reporting gaps, then perform a small teacher-set overfit check. This is a proposal, not an execution task. No on-policy retraining, architecture expansion or second domain is authorized.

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
