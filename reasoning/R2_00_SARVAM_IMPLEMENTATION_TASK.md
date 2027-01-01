# R2-00 — Sarvam Implementation Task

**Date:** 2027-01-01  
**Status:** Authorized implementation task  
**Owner:** Sarvam (implementation)  
**Research/spec owner:** ChatGPT  
**Target repository:** https://github.com/alphamax7/ffhq-diffusion-rs  
**Authoritative specification:** https://github.com/unknown-xenon-star/ai_research/blob/main/reasoning/R2_00_SPECIFICATION.md

## Mission

Implement the smallest complete, auditable R2-00 vertical slice: exact-rational one-variable linear equation transformations and propositional logic, with typed representations, deterministic datasets, independent verification, invariance/leakage tests, and reproducible baselines.

This is an infrastructure and benchmark milestone. Do not claim that a general reasoning model has been built. Do not begin large-scale training.

## Operating rules

1. Read the entire authoritative specification before editing.
2. Inspect the existing repository architecture first. Reuse sound components, but do not distort unrelated FFHQ/diffusion code to force integration. Place R2 in a clearly isolated module/crate/directory.
3. Make implementation decisions only for the open choices listed in the spec. Record each choice and rationale in the report.
4. Do not weaken semantics, verifier independence, information boundaries, or acceptance gates to make tests pass.
5. Do not use hidden answers, future traces, teacher actions, or evaluator labels as model inputs or candidate-generation features.
6. Keep reference generation, policy, executor, verifier, and evaluator as separate components.
7. No dependency on a network service at runtime. Pin dependencies and record toolchain versions.
8. Keep the implementation minimal. No predicate logic, natural-language parsing, calculus, geometry, I3-style growth, DAgger, or large transformer.
9. Commit work in coherent increments and push to the target repository. Do not overwrite unrelated user work.
10. If a gate cannot be satisfied, stop at that gate, preserve evidence, and report the blocker. Do not silently proceed.

## Phase 0 — Repository reconnaissance and implementation plan

- Inspect workspace structure, language/toolchain, existing tests, dependencies, CI, and GPU support.
- Identify a clean isolated location for R2-00.
- Write a short R2_00_IMPLEMENTATION_PLAN.md before substantial coding.
- Record exact choices for:
  - integer/rational implementation (prefer arbitrary precision unless a measured reason prevents it);
  - serialization format and schema versioning;
  - proof calculus and assumption-scope representation;
  - deterministic PRNG and draw order;
  - initial generator sizes/difficulty ranges;
  - hardware/resource ceiling.
- Do not change the authoritative specification. If a material change is necessary, document a proposed amendment and wait for approval.

**Gate 0:** plan and repository impact are clear; no unrelated subsystem is modified.

## Phase 1 — Typed representations and exact semantics (Gate A)

### Mathematics
- Implement normalized exact rationals: denominator positive, gcd-reduced, zero as 0/1, denominator zero rejected.
- Implement exact arithmetic and typed linear-equation state.
- Support one variable and rational coefficients.
- Implement typed actions: combine like terms, move term, scale both sides, stop.
- Enforce the actual scaling condition: the selected nonzero variable term must be the only variable term in the entire equation; constants may remain on either side.
- Explicitly classify unique solution, no solution, and infinitely many solutions, even if the first generated pilot focuses on unique-solution cases.
- Preserve initial equation for final exact substitution and equivalence checks.

### Propositional logic
- Implement typed formula AST: Atom, Not, And, Or, Implies, Iff (and truth constants if useful).
- Implement well-defined serialization, parsing/validation, atom collection, and semantics.
- Define a small proof calculus precisely. Minimum: conjunction introduction/elimination and implication elimination. Add assumption scopes only if implemented correctly.
- Keep semantic entailment separate from bounded proof-construction success.

### Tests
- Rational normalization, arithmetic, malformed inputs, serialization round trips.
- Equation edge cases, including constants on either side and degenerate equations.
- Formula semantics and AST round trips.
- State/action schema validation.

**Gate A:** all schema and semantic tests pass; exact arithmetic is used in correctness paths.

## Phase 2 — Executors and genuinely independent checkers (Gate B)

- Implement deterministic executors for every supported math and logic action.
- Implement separate math and logic checkers. Checkers may share low-level types but must not call the reference solver, teacher policy, generator answer routine, or cached target labels to decide correctness.
- For math, independently recompute each successor and verify semantic equivalence; check final answers by exact substitution into the original equation and uniqueness where required.
- For entailment, use exhaustive truth-table semantics for the bounded atom range.
- For proof traces, independently validate each inference and assumption scope.
- Add adversarial invalid-action/invalid-trace tests: malformed IDs, wrong signs, invalid denominators, altered successor states, unavailable premises, invalid discharge, invalid intermediate step.
- Add an independence audit describing shared code and the isolated correctness path.

**Gate B:** valid traces pass, invalid/corrupted traces fail, and source inspection demonstrates verifier independence. Unit-test success alone is insufficient.

## Phase 3 — Deterministic datasets and leakage controls (Gate D)

- Implement deterministic math and propositional-logic generators.
- Persist generator version, schema version, seed, PRNG, configuration, draw order, and split ID.
- Keep reference answers/traces outside model-visible input structures.
- Generate IID diagnostic, structural holdout, compositional holdout, depth holdout (where meaningful), and distractor/robustness manifests.
- Use canonical semantic fingerprints and structural fingerprints to check cross-split contamination.
- Report accepted/rejected counts, unique counts, collisions, difficulty distributions, and hashes.
- Choose dataset sizes only after checking coverage and uniqueness. Start with a modest smoke manifest; do not inflate counts without evidence.

**Gate D:** deterministic regeneration reproduces manifests/hashes; prohibited overlap is zero; hidden answer/future-trace leakage checks pass.

## Phase 4 — Invariance and information-boundary tests (Gate C)

- Test symbol and atom renaming.
- Test term/operand reordering wherever semantics declare it invariant.
- Reassign opaque IDs and reorder terms; verify action legality and semantic successor remain consistent.
- Test candidate enumeration/features/masks for permutation consistency.
- Candidate ordering must not reveal teacher action or reference trace.
- Test model-visible feature schemas to prove hidden answers, roots, future actions, and evaluator labels are absent.
- If a model is not yet implemented, complete these tests for candidate representation and typed policy interface; do not pretend policy-logit equivariance has been tested.

**Gate C:** all applicable invariance tests pass, and any unimplemented model-level checks are explicitly marked pending rather than passed.

## Phase 5 — Baselines and fixed smoke evaluation (Gate E)

Implement:
1. Deterministic reference solver/constructor, clearly labelled as oracle/reference only.
2. Independent rule-based policy; it must not alias or call the reference solver's next-action function.
3. Random legal-action policy.
4. Small learned typed-action scorer over public state and enumerated candidates, only if the earlier gates pass and a minimal implementation fits the resource ceiling.
5. Optional direct-answer baseline, reported separately from trace-generation results.

- Keep math and logic metrics separate.
- Use a fixed, committed smoke manifest.
- Report exact denominators, seeds, action/step budgets, invalid actions, failures, budget exhaustion, success, and runtime.
- Measure actual parameter count, peak memory, runtime, and hardware for any learned model.
- Do not launch broad hyperparameter sweeps or large training runs.

**Gate E:** all baselines run reproducibly on the fixed smoke manifest, with raw outputs and complete metric definitions.

## Required deliverables

In the implementation repository, commit:

1. Isolated R2-00 source implementation.
2. Unit, property, adversarial, and integration tests.
3. Versioned schema definitions and example fixtures.
4. Generator configurations and frozen smoke manifests.
5. Dataset fingerprints/hashes and leakage-audit output.
6. Verifier-independence audit.
7. Baseline raw results and machine-readable metrics.
8. R2_00_REPORT.md with:
   - commit SHA and toolchain/dependency versions;
   - architecture and recorded design choices;
   - schema/task semantics;
   - test commands and actual output;
   - dataset sizes, uniqueness, splits, hashes, and overlap counts;
   - verifier independence and false-accept/false-reject evidence;
   - baseline definitions and denominators;
   - model parameter count/resources if a learned baseline exists;
   - failures, limitations, deviations, and pending checks.
9. Update the implementation repository README with a concise pointer to R2-00 and how to run its tests.

In the research repository, do not rewrite the specification to match implementation. After implementation, provide a separate evidence-based audit/update proposal for research documentation.

## Completion criteria

R2-00 is complete only when Gates A–E pass, all deliverables are committed and pushed, and the report is reproducible from the recorded commands. If a learned baseline cannot be responsibly completed within the resource ceiling, mark that portion incomplete; do not substitute a hand-coded policy and call it learned.

## Final response format

Return:
- implementation commit SHA(s) and links;
- exact commands run and their actual results;
- gate-by-gate PASS/FAIL/BLOCKED table;
- dataset and baseline metrics with denominators;
- verifier independence evidence;
- unresolved defects and deviations;
- the single next recommended action.

Do not report planned or assumed work as completed.
