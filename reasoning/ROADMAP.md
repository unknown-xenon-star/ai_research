# Reasoning Programme Roadmap

**Status:** Strategic redesign in progress. Existing R02 implementation task is PAUSED.
**Governing design:** [General reasoning architecture](GENERAL_REASONING_ARCHITECTURE.md).
**Parallel track:** GPU/framework infrastructure may proceed independently.

## R00 — Audit of prior work and implementation substrate

**Status:** COMPLETE.

The audit identified reusable framework components, prior reasoning/data limitations and unvalidated GPU integration. It did not establish that a particular neural architecture succeeds or fails at general reasoning. See [audit synthesis](AUDIT_SYNTHESIS.md).

## R01 — Linear-equation sequential-control microbenchmark

**Status:** APPROVED as a narrow benchmark only.

R01 defines exact typed states, primitive actions, trace semantics, independent verification and structural test splits for equation balancing. It can test whether the framework supports state/action/trace workflows and whether a learned policy can control a small sequence of operations.

**It is not the programme's reasoning objective.** R01 success does not establish broad reasoning, cross-domain transfer or general intelligence. R01 failure alone does not falsify the shared-controller hypothesis.

## R02 — Bounded R01 foundation implementation

**Status:** PAUSED — existing task must be revised before execution.

The current R02 task is a coherent implementation specification for equation balancing, but its position in the roadmap is no longer appropriate. Before Sarvam starts:
- revise its purpose to validate reusable typed state/action/trace/verifier interfaces;
- ensure domain-specific equation logic remains in an adapter rather than defining the generic substrate;
- make the implementation boundary reusable without prematurely imposing a universal ontology;
- keep all neural training and claims of broad reasoning out of R02;
- define what is intentionally R01-specific and what is genuinely reusable.

Do not execute the existing R02 task unchanged.

## G0 — General architecture and experimental protocol

**Status:** IN PROGRESS.

Deliver:
1. shared controller / domain-adapter boundary;
2. typed task, state, action, trace, feedback and verifier protocols;
3. multi-domain curriculum;
4. per-domain generators, independent verifiers and baselines;
5. OOD, compositional, long-horizon, recovery and transfer evaluation;
6. explicit competing architecture hypotheses and ablations.

**Exit gate:** the architecture and evaluation protocol are coherent enough to produce scoped implementation tasks. No model architecture is selected by assumption.

## G1 — Validate shared interfaces on R01

After revised R02 is approved, implement the bounded equation microbenchmark and reusable interface pieces. Keep the equation-specific executor, oracle and action schema isolated.

**Exit gate:** reproducible data, independently verified traces, corruption/leakage tests and deterministic baselines. This is infrastructure evidence, not broad reasoning evidence.

## G2 — Add structurally different domains

Select at least two additional families with different state structures, such as:
- propositional logic / constraint satisfaction;
- graph search / planning;
- algorithmic state transitions / program reasoning.

Each needs its own typed representation, generator or environment, independent verifier and transparent baselines. Do not count schema labels as implemented domains.

## G3 — Compare shared and domain-specific controllers

Compare:
- one shared controller trained across task families;
- domain-specific policies;
- staged and joint multi-task training;
- simple heuristics and deterministic solver controls.

Measure positive transfer, negative transfer and regressions per domain. Match data, tuning and compute budgets where possible.

## G4 — Compositional, long-horizon and recovery evaluation

Freeze unseen operator combinations, structures, dependency depths and recovery scenarios. Test entity renaming, permutation invariance, distractors and changed constraints. Report each axis separately.

## G5 — Capability expansion

Only add memory, search, adaptive compute, language grounding or larger models when measured failures justify them. Each addition requires a hypothesis, ablation, resource accounting and frozen evaluation.

## Work ownership

- ChatGPT: research synthesis, architecture, task contracts, experimental design, review and research-document maintenance.
- Sarvam: implementation and experiment execution only from explicit, current, approved task instructions.
- User: infrastructure/GPU work and approval of major direction changes.

Every implementation task must specify scope, exact deliverables, acceptance tests, forbidden work, evidence and retry behaviour.

## Stop/revise criteria

Stop and revise if:
- adapters or tools solve the core task for the controller;
- a trivial heuristic matches the learned policy;
- random splits are presented as compositional generalization;
- shared training hides serious per-domain regressions;
- trace imitation is mistaken for independent problem solving;
- verifier/generator coupling masks errors;
- larger models improve training fit but not held-out reasoning;
- results are not reproducible across seeds or frozen tests.
