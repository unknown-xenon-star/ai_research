# Revised Reasoning Programme Plan

**Status:** G0 research synthesis completed; implementation remains gated  
**Date:** 1 January 2027  
**Governing direction:** GENERAL_REASONING_ARCHITECTURE.md

## 1. Objective

Develop and test a learned system that acquires reusable problem-solving procedures across mathematical, logical, algorithmic and planning tasks. The target is not a collection of independent solvers or a benchmark-specific answer predictor.

Central question:

> Can a shared learned controller, operating through domain-specific typed adapters, acquire procedures that generalize across unseen structures, longer horizons, new compositions and distinct task families?

This remains a falsifiable hypothesis, not an established capability.

## 2. Research decisions

1. Shared controller plus domain adapters is the governing experimental decomposition.
2. Domain-native structures remain native; no universal flattened representation is mandated.
3. Controller selects actions and control decisions; adapters execute selected primitives only.
4. Independent verification and complete trace accounting are mandatory.
5. R01 linear equations remain a narrow interface/trajectory microbenchmark.
6. First distinct domains after R01: bounded CSP/SAT and graph planning.
7. Architecture remains open: feed-forward, recurrent, recurrent attention, native graph/set encoders, explicit memory and search are competitors.
8. Initial training baseline is verified trajectory/set-valued action supervision; outcome-only and verifier-guided variants are comparisons.
9. No large model, fixed parameter target, GPU dependency or training authorization is implied.
10. Broad claims require per-domain structural, compositional, horizon, recovery and transfer evidence.

## 3. G0 deliverables

- GENERAL_REASONING_ARCHITECTURE.md — strategic objective and governing direction.
- RESEARCH_REVIEW_GENERAL_REASONING.md — literature and architecture review.
- SHARED_CONTROLLER_SPEC.md — task/state/action/trace/feedback/adapter contracts.
- MULTI_DOMAIN_CURRICULUM.md — task families, generators, verifiers and OOD splits.
- ARCHITECTURE_EXPERIMENT_MATRIX.md — falsifiable hypotheses, comparisons and statistics.
- DATA_AND_EVALUATION.md — dataset integrity and programme-wide evaluation.
- ARCHITECTURE_PROPOSAL.md — supporting module mapping.
- ROADMAP.md — phases and gates.

## 4. Next phases

### P0 — Integration and review (ChatGPT)
Audit the G0 documents for contradictions and update the programme index. Prepare a revised R02 draft that scopes R01 as an interface/verification microbenchmark and separates reusable protocol from equation-specific semantics. Do not issue R02 without explicit user approval.

### P1 — R02 bounded R01 foundation (only after approval)
Allowed: typed task/state/action/trace structures; R01-specific rational/equation adapter; exact transition executor; independently coded oracle/verifier; reproducible generator/manifests; trace replay; deterministic baselines; corruption/leakage tests.

Forbidden: neural model, optimizer/training, universal action ontology, additional domains, architecture expansion, hidden inference search or GPU claims.

Acceptance: deterministic serialization; exact arithmetic and transition tests; independent verifier rejects corruption; split isolation and manifests verified; every reference trace passes; baseline metrics and operation counts reported; CPU reproducibility.

### P2 — CSP adapter
Implement one bounded SAT/CSP family with exact assignment semantics, independently checked SAT witnesses and bounded unsat certificates. Compare shared policy against DPLL/heuristics and a specialist policy.

### P3 — Graph planning adapter
Implement deterministic graph navigation/resource planning with action preconditions/effects, replay, changed-constraint recovery and independent goal verification. Compare BFS/Dijkstra/A* as transparent solver references.

### P4 — Shared vs specialist
As soon as two domains are valid, compare shared joint training, source-trained zero-shot transfer, few-shot adaptation, target specialists, heuristics and exact solvers. Report positive and negative transfer per domain.

### P5 — Compositional and long-horizon evaluation
Freeze unseen operator combinations, structural motifs, longer dependencies, renaming, distractors and recovery cases. Report axes separately.

### P6 — Conditional capability expansion
Only after failure analysis: stack/agenda memory, learned progress monitor, bounded search, world model, adaptive compute/halting and language grounding. Each addition requires a hypothesis, matched ablation and resource accounting.

## 5. Responsibilities

| Role | Responsibility |
|---|---|
| ChatGPT | Research synthesis, architecture, task contracts, experimental design, review and research repository maintenance |
| Sarvam | Implementation/experiments only from explicit current approved task; provide evidence and retry failed criteria |
| User | GPU/framework infrastructure and major direction approval |

A draft is not an authorization. A scheduled task may execute approved work but may not invent or expand implementation scope.

## 6. Sarvam execution contract when approved

1. Read exact task file and referenced contract versions.
2. Inspect repository state and record starting commit.
3. Implement only allowed scope.
4. Run focused tests at each milestone.
5. Check against independent oracles and corruption cases.
6. Fix failed acceptance criteria; do not weaken them.
7. Commit code and evidence.
8. Update human-readable and machine-readable status.
9. If incomplete, mark pending with exact failure and next action.
10. On next scheduled run, resume the same pending task before starting another.

## 7. Stop conditions

Pause if policy-visible data leaks oracle labels/future actions; adapters make strategic choices; verifier shares all critical logic with executor/generator; trivial heuristic solves every OOD test; shared-model averages hide domain regressions; search dominates but is presented as learned reasoning; random splits are called systematic generalization; or scale-up is proposed before data integrity and training fit are established.

## 8. Definition of progress

A milestone is complete only when its artifacts and evidence exist. A planned domain is not an implemented domain. A schema is not a capability. A deterministic solver is not a learned reasoning result. Passing tests is not OOD evidence.

Progression: exact semantics -> reproducible trajectories -> shared control -> multiple distinct domains -> transfer/composition -> targeted capability expansion. GPU work proceeds independently and does not block CPU-side research and contracts.

## 9. Status

- Strategic direction: complete.
- Literature/architecture review: complete.
- Shared protocol specification: complete as research contract.
- Multi-domain curriculum: complete as design.
- Experiment matrix: complete as preregistration framework.
- R02 implementation: gated; revised draft and explicit user approval still required.
- Neural implementation/training: not authorized.
- GPU/framework infrastructure: independent workstream.
