# R01 Minimal Pilot — Implementation and First Run Task

**Status:** COMPLETE — original implementation and evaluation recorded on 2027-01-01. Do not schedule or rerun this original task as an active instruction. A separate authorized corrective task is tracked in [R01_REPAIR_TASK.md](R01_REPAIR_TASK.md); it does not change this historical completion record.
**Implementer:** Sarvam (completed)
**Specification:** [R01_MINIMAL_PILOT.md](R01_MINIMAL_PILOT.md)
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs
**Authoritative report:** [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md)

## Completion record

The implementation and amended second run are complete as an experiment; full acceptance review remains open. The implementation report records the implementation commit, dataset audits, verifier tests, baseline results and six learned-policy runs. The current second-run report records 16 integration tests passed; see [R01_REPORT_AUDIT.md](R01_REPORT_AUDIT.md) for uncovered contract issues. The learned policies had zero closed-loop successes. The reference and handwritten baselines each solved 500 test equations, but source inspection confirms the handwritten policy aliases the reference next-action function.

This task record is retained for traceability. It is not an instruction to repeat the experiment.

## Original objective

Implement and run only the small equation-transformation pilot. Do not revive the oversized R01/R02 scope.

## Required work

1. Inspect the implementation repository and record its starting commit.
2. Inspect existing reasoning/rational/oracle/split/leakage code before writing. Reuse correct components; do not duplicate blindly.
3. Implement the pilot specification exactly:
   - bounded exact rational arithmetic and typed equation state/actions;
   - deterministic generator, frozen manifests and aggregate-identity split audit;
   - raw and post-rejection distribution report;
   - production transition executor;
   - independently implemented oracle and trace verifier;
   - canonical reference solver and handwritten balancing policy;
   - random legal-action baseline;
   - small fixed-serialization MLP and permutation-equivariant set policy;
   - candidate-action scoring interface shared by both learned models;
   - trace replay, corruption tests and machine-readable results.
4. Keep the implementation small. No general framework beyond what these deliverables require.
5. Run CPU tests and first training/evaluation. GPU is optional and must not block the experiment.
6. Run at least 3 independent training seeds. If compute prevents this, complete one end-to-end seed and clearly mark the rest pending; never fabricate or extrapolate.
7. If the handwritten policy saturates the test set, report it honestly. Do not add harder data after seeing results.

## Hard constraints

- No extra domains, extra benchmark splits, search, Transformer, recurrent model, large model or expanded curriculum.
- No root, aggregate sums, oracle values, trace position, future actions or hidden generator variables in policy-visible input.
- Candidate actions are enumerated mechanically from the current state and public action schema; candidate construction must not use oracle knowledge or determine whether an action leads to success.
- IDs are pointers only, never numeric model features.
- MLP and set model score the same typed candidate-action interface.
- The independent verifier must not call the production executor.
- Invalid proposals remain in traces and rollout metrics.
- Four presentations of each test equation count as one equation for the primary metric; all four must succeed.
- Use one deterministic canonical reference trace for teacher forcing; do not treat every locally legal action as a successful target.
- Keep all seeds, PRNG details, manifests and commands recorded.
- Do not silently change the specification. If an implementation blocker remains, document the narrowest conservative resolution and stop only if correctness cannot be preserved.

## Acceptance

The pilot report must establish:
1. generator and manifests reproduce;
2. train/validation/test aggregate identities are disjoint;
3. raw and post-rejection distributions and rejection rates are reported;
4. oracle and independent verifier pass hand cases and required corruption tests;
5. every reference trace verifies independently and fits the 24-action budget;
6. all baselines use the same frozen data;
7. learned-policy train/validation/test results and teacher-action accuracy are separate;
8. results include per-seed metrics, commands, starting/final commit, limitations and failures.

A failed model result is acceptable if the pipeline and evidence are sound. Do not weaken criteria to manufacture success.

## Final report

Create R01_MINIMAL_PILOT_REPORT.md in the implementation repository with:
- starting and final commit;
- implementation summary and reused modules;
- exact commands and test results;
- dataset sizes, PRNG/seed, rejection rates, histograms and manifest digests;
- reference/handwritten/random baseline results;
- learned-policy teacher-action accuracy and rollout results per seed;
- permutation consistency and invalid-action breakdown;
- whether the handwritten baseline saturates the task;
- limitations and one next recommendation.

Commit implementation and report to the implementation repository. Report the exact commit and concise results. Do not modify the research specification without a separately committed amendment and explanation.
