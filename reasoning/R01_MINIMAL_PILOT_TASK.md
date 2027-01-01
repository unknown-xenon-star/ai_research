# R01 Minimal Pilot — Implementation and First Run Task

**Status:** ACTIVE PILOT TASK — authorized by the project owner on 2027-01-01.
**Implementer:** Sarvam
**Research specification:** [R01_MINIMAL_PILOT.md](R01_MINIMAL_PILOT.md)
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs

## Objective

Implement and run the smallest credible experiment that tests sequential equation transformation and structural generalization. Do not revive the old full R01/R02 scope.

## Required work

1. Inspect the current implementation repository and record its starting commit.
2. Inspect existing reasoning/rational/oracle/split/leakage code before writing anything. Reuse correct components; do not duplicate them blindly.
3. Implement the pilot exactly as specified in R01_MINIMAL_PILOT.md:
   - exact rational arithmetic and typed equation state/actions;
   - deterministic generator and frozen train/validation/test manifests;
   - split disjointness audit;
   - production transition executor;
   - independently implemented oracle and trace verifier;
   - reference solver and handwritten balancing policy;
   - random legal baseline;
   - small MLP and permutation-aware set policy;
   - trace replay, corruption tests and machine-readable results.
4. Keep the implementation small. Do not build a general framework or add abstractions that the pilot does not need.
5. Run CPU tests and the first training/evaluation run. GPU is optional and must not block the experiment.
6. Report all 3 seeds. If compute is constrained, complete at least one end-to-end seed and clearly mark the remaining seeds pending; do not fabricate or extrapolate results.
7. If the handwritten policy solves nearly all test cases, report that honestly. Do not add harder data after seeing results.

## Hard constraints

- No extra benchmark splits, second domain, search, Transformer, recurrent model, large model, or expanded curriculum.
- No oracle aggregates, root, teacher future actions or solution-path labels in model-visible observations.
- The independent verifier must not call the production executor.
- Invalid actions remain visible as failures in rollout metrics.
- Four presentation variants per test equation count as one equation for the primary metric; all four must succeed.
- Keep all generation and evaluation seeds fixed and recorded.
- Do not change the pilot specification silently. If an ambiguity blocks implementation, choose the simplest conservative interpretation and document it in the report; ask only if correctness cannot be preserved.

## Acceptance

The first run is accepted as a pilot result only if:
- tests cover the required valid and corrupted transitions;
- manifests reproduce and split identities are disjoint;
- every reference trace independently verifies and fits the 24-action budget;
- all baselines are evaluated on the same frozen test set;
- learned-policy training fit, validation and test results are reported separately;
- results include per-seed metrics, exact commands, commit SHA, limitations and known failures.

A failing experiment is still a valid outcome if the pipeline and evidence are sound. Do not hide failures or weaken acceptance criteria.

## Final report format

Create `R01_MINIMAL_PILOT_REPORT.md` with:
1. starting and final commit;
2. implementation summary;
3. commands run;
4. test results;
5. dataset sizes, rejection rates and manifest digests;
6. baseline and learned-policy results per seed;
7. error breakdown;
8. whether the handwritten baseline saturates the task;
9. limitations and next single recommendation.

Commit implementation and report to the implementation repository. Then report the exact commit and a concise result summary. Do not modify the research specification unless a separately committed amendment is necessary and explained.
