# Reasoning Programme Roadmap

**Status:** G0 research and architecture specification COMPLETE. R02 implementation NOT STARTED; gated pending explicit user approval.
**Governing design:** [General reasoning architecture](GENERAL_REASONING_ARCHITECTURE.md).
**Parallel track:** GPU/framework infrastructure proceeds independently.

## R00 — Audit of prior work and implementation substrate

**Status: COMPLETE.** The audit identified reusable host framework components, prior reasoning/data limitations and unvalidated GPU integration. It did not establish a positive or negative result for general reasoning. See [audit synthesis](AUDIT_SYNTHESIS.md).

## G0 — General architecture and research protocol

**Status: COMPLETE as research design; no implementation authorized.**

Deliverables:
1. [General reasoning architecture](GENERAL_REASONING_ARCHITECTURE.md)
2. [Literature and architecture review](RESEARCH_REVIEW_GENERAL_REASONING.md)
3. [Shared controller specification](SHARED_CONTROLLER_SPEC.md)
4. [Multi-domain curriculum](MULTI_DOMAIN_CURRICULUM.md)
5. [Architecture experiment matrix](ARCHITECTURE_EXPERIMENT_MATRIX.md)
6. [Data and evaluation protocol](DATA_AND_EVALUATION.md)
7. [Revised programme plan](REVISED_PROGRAMME_PLAN.md)

G0 fixes the shared-controller/domain-adapter research decomposition, typed interface boundary, initial domain sequence, competing architecture hypotheses, training comparisons and evaluation axes. It deliberately does not select a neural architecture winner.

## R01 — Linear-equation sequential-control microbenchmark

**Status: APPROVED as a narrow benchmark only.**

R01 defines exact typed states, primitive actions, trace semantics, independent verification and structural test splits for equation balancing. It tests state/action/trace plumbing and a narrow sequential symbolic-control task.

It is not the programme's reasoning objective. R01 success does not establish broad reasoning, cross-domain transfer or general intelligence. R01 failure alone does not falsify the shared-controller hypothesis.

## R02 — Bounded R01 foundation implementation

**Status: NOT STARTED. NOT AUTHORIZED.**

The original R02 task has not been given to Sarvam. It remains a historical specification and must not be executed unchanged. A revised draft is available in [R02_REVISED_TASK_DRAFT.md](R02_REVISED_TASK_DRAFT.md).

The revised scope is limited to:
- reusable typed task/state/action/trace protocol primitives;
- an isolated R01 equation adapter;
- exact transitions, independent oracle/verifier, trace replay;
- reproducible generation/manifests and deterministic baselines;
- corruption, leakage and serialization tests.

No neural model, optimizer, training, second domain or GPU claim is authorized by R02. Implementation begins only after explicit user approval.

## G1 — Validate shared interfaces on R01

After R02 approval, implement the bounded R01 microbenchmark. Keep equation-specific state/action semantics inside the adapter; do not turn them into a universal ontology.

**Exit gate:** reproducible data, independently verified traces, corruption/leakage tests, frozen manifests and deterministic baselines. This is infrastructure evidence, not broad reasoning evidence.

## G2 — Add structurally different domains

Recommended order:
1. bounded propositional logic / CSP or SAT;
2. graph planning with explicit preconditions/effects and recovery;
3. algorithm/program-state reasoning.

Each domain requires native typed representation, generator/environment, independent verifier, frozen OOD splits, tests and transparent baselines.

## G3 — Shared vs specialist controller

Compare one shared controller, domain-specific policies, joint/staged training, zero-shot and few-shot transfer, simple heuristics and deterministic solver controls. Measure positive and negative transfer per domain.

## G4 — Compositional, long-horizon and recovery evaluation

Freeze unseen operator combinations, structures, dependency depths and recovery scenarios. Test renaming, permutation, distractors and changed constraints. Report every axis separately.

## G5 — Conditional capability expansion

Only add stack/agenda memory, search, adaptive compute, world models, language grounding or larger models when failure analysis justifies them. Every addition requires a hypothesis, matched ablation and resource accounting.

## Ownership

- ChatGPT: research synthesis, architecture, task contracts, experimental design, review and research repository maintenance.
- Sarvam: implementation and experiments only from explicit, current, approved task instructions.
- User: GPU/framework infrastructure and major direction approval.

A draft is not authorization. A scheduled task may execute approved work but may not invent or expand implementation scope.

## Stop/revise criteria

Stop if adapters solve the core task; a trivial heuristic matches the learned policy; random splits are called compositional generalization; shared training hides domain regressions; trace imitation is called independent reasoning; verifier coupling masks errors; search dominates but is not counted; or scale-up is proposed before data integrity and training fit are established.
