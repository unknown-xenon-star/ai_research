# R02 Implementation Task — Linear Equation Data and Verification Foundations

> **ARCHIVED — SUPERSEDED; DO NOT EXECUTE.** This document is preserved for provenance only. The oversized R01/R02 design package was replaced by the completed R01 Minimal Pilot. Use the current reasoning index and archive register; do not schedule this document.
> Current status and report: https://github.com/unknown-xenon-star/ai_research/blob/main/reasoning/README.md and https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md


**Status:** PAUSED — do not execute this version. It is superseded pending strategic redesign.
**Owner:** Sarvam (implementation and evidence collection).
**Research owner:** ChatGPT (design review and acceptance).
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs
**Research source of truth:** `reasoning/R01_TASK_CONTRACT_DRAFT.md` and `reasoning/R01_BENCHMARK_SPEC.md` in this repository.
**Scope:** Historical proposed scope only. Before execution, revise this task so R01 is a bounded microbenchmark validating reusable interfaces within a multi-domain reasoning programme. No neural model or training is authorized.

## 1. Objective (requires revision before execution)

The original objective was to implement an equation-balancing foundation. That is too narrow to serve unchanged as the programme's first foundation. A revised task must distinguish reusable typed task/state/action/trace/verifier interfaces from R01-specific equation semantics. The equation benchmark remains a microbenchmark, not the target architecture. Do not start this task until a revised version is committed and explicitly approved.

Do not begin neural policy implementation. Do not wait for GPU infrastructure.

## 2. Mandatory preflight

Before coding, read the complete R01 contract, design review and benchmark specification. Write a short `R02_PREFLIGHT.md` recording:
- the exact contract revision/commit used;
- resolved numeric limits and split definitions;
- any ambiguity or contradiction found;
- planned modules and tests.

If any semantic contradiction remains, stop and report it; do not silently choose an interpretation. In particular, ensure the benchmark specification's global rational limits agree with its split-specific coefficient distributions: primary support numerator magnitude 1–5 and denominator 1–3; magnitude slice numerator magnitude 6–9; denominator slice denominator 4–7; global maximum input denominator 7. Values are reduced before storage. Intermediate serialized numerator and denominator absolute values must not exceed 10,000. Root absolute value <=20 and reduced root denominator <=12.

## 3. Allowed scope

Create or modify only the R01 implementation modules, tests and documentation needed for these deliverables. Prefer a dedicated module namespace such as `reasoning/r01/` or the repository's existing equivalent after inspecting its structure.

### A. Exact typed representation
Implement:
- reduced signed rational with positive denominator;
- typed variable/constant term with opaque ID;
- equation state as left/right term collections;
- typed actions: `CombinePair`, `MoveTerm`, `ScaleBothSidesByReciprocal`, `Stop`;
- canonical goal check, including empty right side for x=0.

Reject malformed values, duplicate live IDs, zero-valued stored terms, invalid action references and arithmetic overflow/bound violations. IDs must be handles only and must not encode semantic values.

### B. Transition executor
Implement exactly the primitive effects and preconditions in the R01 contract. Each action changes only the specified terms. No hidden side aggregation, solver, search, simplification or automatic action selection.

The scale action requires exactly one variable term in the entire equation, on the left, with nonzero coefficient. It scales all coefficients by that term's exact reciprocal.

### C. Independent oracle and verifier
Implement the oracle independently from the transition executor. It must calculate the four original aggregates, solve x=B/A exactly, reject A=0 and verify the root by direct substitution.

Implement a separately coded trace verifier. It must:
- replay each action with independently implemented transition rules (do not call the production executor);
- verify pre/post state digests;
- verify each step preserves equation equivalence;
- enforce action budget;
- require a valid Stop at a canonical terminal state;
- compare the terminal solution with the independent original-equation oracle.

A verifier that simply trusts executor output or recorded booleans is unacceptable.

### D. Deterministic trace and reference solver
Implement one deterministic canonical reference solver using only the public primitive actions. It may select a fixed valid combine/move/scale order, but may not use hidden bulk operations.

Add a separate hand-written balancing policy if its behaviour is meaningfully distinct from the reference trace generator. Keep solver/policy code out of model-visible state and action inputs.

Generate at least one valid trace per accepted sample. Add additional trace variants by changing pair-combination order and valid transfer order where practical. Do not claim that one trace is the only valid answer.

### E. Dataset generator and frozen splits
Implement independent term sampling from the frozen split-specific distributions. Never sample a root and construct an equation around it. Calculate the root only after sampling, using the independent oracle.

Generate the specified splits and sizes:
- train 100,000;
- validation 5,000;
- primary structural test 10,000;
- magnitude test 2,000;
- denominator test 2,000;
- sign-structure test 2,000;
- semantic-decomposition transfer test 2,000;
- diagnostic boundary-count slice separately, not included in the primary score.

Train/validation counts: 1–2 variable and 1–2 constant terms per side. Primary test counts: 3–5 variable and 3–5 constant terms per side. Include asymmetric configurations. Keep secondary split definitions exactly as specified.

Split isolation must use the exact four-aggregate decomposition identity, except for the explicitly documented semantic-decomposition transfer slice. Reserve sign signatures before sampling and exclude them from all other splits. Keep all variants of an identity in the same split.

Each split must have deterministic seeds, stable canonical serialization, manifest, rejection statistics, empirical post-rejection histograms and SHA-256 content digest. Freeze manifests before any neural training. Generate eight deterministic order/opaque-ID presentations per frozen test equation; variants are not independent equations.

Do not force sample acceptance by repairing rejected equations. Record rejection counts by reason. Reject A=0, root bound violations, rational safety violations and duplicates. Do not reject B=0.

### F. Leakage and corruption tests
Tests must establish:
- no root, A/B, aggregate oracle values or future teacher actions in model-visible state;
- IDs are independent of coefficient and trace position;
- permutation and ID relabeling preserve semantics;
- verifier rejects wrong-side, wrong-kind, missing-ID, repeated-ID, bad-scale, premature-stop and corrupted-state traces;
- verifier rejects a changed coefficient or post-state digest;
- masks expose only local action preconditions, never success or shortest-path information;
- primary/OOD split identities are disjoint as specified;
- semantic-transfer overlap is intentional and limited to its declared split;
- dataset generation is byte-for-byte deterministic for fixed seeds/configuration.

### G. Deterministic baselines
Implement and report:
- deterministic reference solver;
- hand-written balancing policy;
- random legal-action policy with fixed seeds.

The neural baselines, answer-only predictor and aggregate-statistics learned shortcut are not part of R02 unless an existing implementation makes a no-cost diagnostic possible. Do not train anything.

## 4. Required test cases

At minimum, hand-check:
- positive, negative and zero roots;
- positive/negative coefficients on both sides;
- cancellation to zero on either side;
- variable and constant aggregates that vanish;
- asymmetric term counts;
- rational coefficients with non-unit denominators;
- scale by a negative rational coefficient;
- action budget boundary;
- invalid and malformed transitions.

Test the reference solver over a broad deterministic generated sample and verify every generated trace with the independent verifier.

## 5. Required deliverables

In the implementation repository:
1. exact typed representation and arithmetic;
2. transition executor;
3. independent oracle and verifier;
4. deterministic generator and frozen manifests;
5. trace generator/replayer;
6. deterministic baselines;
7. focused automated tests;
8. runnable CLI commands for generation, audit, trace verification and baseline evaluation;
9. machine-readable summary JSON and human-readable report;
10. `R02_IMPLEMENTATION_REPORT.md` with commit SHA, environment, commands, test results, generation counts, rejection rates, digest verification, baseline metrics, limitations and known failures.

In the research repository:
- Sarvam should return the report and relevant manifest/audit artifacts; do not copy large generated datasets into Git unless their size and repository policy justify it. Store content digests and reproducible generation instructions.

## 6. Acceptance criteria

R02 is complete only if all are true:
1. Exact rational arithmetic passes unit/property tests and respects declared bounds.
2. Executor matches the written action contract.
3. Oracle is independently implemented and passes hand calculations plus substitution checks.
4. Verifier does not call the executor and rejects every required corruption class.
5. Every accepted generated equation has A != 0 and a root within bounds.
6. Every stored reference trace independently verifies and reaches the canonical goal within 32 actions.
7. Split identities and sign signatures satisfy the frozen isolation rules.
8. All eight test presentations preserve equation semantics and receive independent IDs/order.
9. Fixed-seed generation is reproducible and manifest digests validate.
10. Deterministic baseline results are reproducible and include action counts/failures.
11. Tests pass on CPU; no GPU claim is made.
12. No neural training or architecture work was introduced.

If a criterion fails, R02 is not complete. Report the failure and fix it; do not weaken the criterion or relabel it as a warning without approval.

## 7. Forbidden scope

- No neural network, optimizer, training loop, learned policy or GPU kernel.
- No architecture expansion, Transformer, recurrence, memory system or scaling.
- No natural-language parsing or additional task family.
- No modifications to historical MicroMind/K2 experiments.
- No use of the reference solver at model inference.
- No hidden bulk algebra operation.
- No changes to frozen distributions, split sizes, bounds or metrics without a written protocol amendment and approval.
- No unsupported claims of reasoning or intelligence.

## 8. Retry and reporting protocol

Work in small verifiable milestones. After each milestone, run only the relevant focused tests, fix failures and rerun them. Do not stop after writing code if acceptance tests fail.

If blocked:
1. preserve the failing test/output;
2. identify the exact contract clause;
3. propose the smallest correction;
4. do not change research semantics unilaterally.

At completion, report each acceptance criterion as PASS/FAIL with evidence. Include exact commands and outputs or concise logs. Commit implementation and report; provide commit SHA. Do not claim completion based only on code inspection.

## 9. Handoff

**PAUSE DIRECTIVE:** Do not begin or continue implementation from this document. If work has already started, preserve the current branch and report its exact status; do not expand scope. Await a revised R02 task. This document does not authorize R03, neural training or any multi-domain implementation.
