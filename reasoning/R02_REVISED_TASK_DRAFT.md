# R02 Revised Task Draft — R01 Interface and Verification Foundation

> **ARCHIVED — SUPERSEDED; DO NOT EXECUTE.** This document is preserved for provenance only. The oversized R01/R02 design package was replaced by the completed R01 Minimal Pilot. Use the current reasoning index and archive register; do not schedule this document.
> Current status and report: https://github.com/unknown-xenon-star/ai_research/blob/main/reasoning/README.md and https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md


**Status:** DRAFT ONLY — NOT AUTHORIZED. Do not execute until the user explicitly approves this exact revision.
**Implementation owner:** Sarvam, after approval.
**Research owner:** ChatGPT.
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs
**Research authority:** R01 task contract, benchmark specification, shared controller specification and revised programme plan.
**Purpose:** Validate a small reusable typed state/action/trace/verifier boundary through the R01 algebra adapter. R01 remains a narrow microbenchmark.

## 1. Scope boundary

Separate reusable protocol mechanics from R01-specific semantics.

Reusable substrate:
- versioned task envelope and typed domain identifier;
- typed action proposal and transition result;
- replayable trace event and deterministic serialization;
- verifier result taxonomy and resource counters;
- adapter boundary for parsing, observation, transition and verification.

R01-specific adapter:
- rational coefficients and equation term multisets;
- CombinePair, MoveTerm, ScaleBothSidesByReciprocal and Stop;
- equation canonicalization, oracle and generator distributions.

Do not create a universal symbolic language or universal action ontology. Do not generalize equation terms into the generic state representation.

## 2. Allowed deliverables

1. Protocol types and serialization with version identifiers.
2. R01 adapter implementing the approved exact equation state and actions.
3. Exact deterministic transition executor.
4. Independently coded equation oracle and trace verifier; verifier must not call the production executor.
5. Deterministic reference trace/solver using only public primitive actions.
6. Frozen R01 dataset generation and manifests as specified in R01_BENCHMARK_SPEC.md.
7. Trace recorder/replayer retaining invalid proposals and typed feedback.
8. Corruption, leakage, permutation, identity and deterministic-generation tests.
9. Deterministic baselines and machine-readable/human-readable reports.
10. R02_PREFLIGHT.md and R02_IMPLEMENTATION_REPORT.md.

## 3. Explicit exclusions

- No neural model, optimizer, training loop, learned policy or GPU kernel.
- No CSP/SAT or graph-planning implementation.
- No search or solver use at model inference.
- No hidden bulk algebra operations or automatic strategy selection.
- No broad natural-language parser, external memory, Transformer or architecture expansion.
- No modification of historical MicroMind/K2 experiments.
- No change to R01 distributions, bounds, splits, metrics or action semantics without written protocol amendment and user approval.

## 4. Preflight

Before coding:
- inspect implementation repository and record starting commit;
- read the complete R01 contract, design review and benchmark specification;
- read SHARED_CONTROLLER_SPEC.md and identify exactly which protocol types are used;
- document reusable vs R01-specific modules;
- check numeric bounds, action preconditions and split definitions;
- stop and report any semantic contradiction rather than choosing silently.

## 5. Verification requirements

- Exact rational arithmetic with reduced positive denominators and declared bounds.
- Executor implements only the selected primitive.
- Oracle calculates the original-equation solution independently and verifies by substitution.
- Trace verifier independently replays actions and rejects malformed, invalid, corrupted and premature-stop traces.
- Every accepted sample has A != 0, root within bounds and a verified reference trace within the fixed action budget.
- Split identities, sign signatures, permutations and semantic-transfer exception follow the frozen specification.
- Fixed-seed generation is deterministic; manifests include counts, rejection statistics and content digests.
- Model-visible records exclude roots, aggregates, oracle values, future actions and shortest/success-path information.
- CPU tests and operation counts are reported. No GPU claim is required.

## 6. Acceptance

R02 is complete only when:
1. protocol serialization round-trips deterministically;
2. exact rational and R01 transition tests pass;
3. oracle hand cases and substitution checks pass;
4. independent verifier rejects every required corruption class;
5. every stored trace verifies and reaches canonical goal within budget;
6. all split/leakage/permutation audits pass;
7. frozen manifests and digests reproduce;
8. deterministic baselines run reproducibly;
9. report lists each criterion PASS/FAIL with evidence, exact commands, commit and limitations;
10. no excluded work was introduced.

If a criterion fails, keep the task pending, fix the defect and rerun the focused test. Do not weaken criteria or report completion from code inspection alone.

## 7. Handoff

This document is a draft, not a task instruction. Sarvam must not schedule or begin it until the user explicitly approves. Once approved, use the exact committed revision and report the starting commit before modifying code.
