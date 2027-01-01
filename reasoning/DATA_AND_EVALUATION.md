# Data, Supervision and Evaluation Protocol

**Status:** Proposed programme-wide evaluation principles. Each task family requires its own frozen contract and thresholds. See [GENERAL_REASONING_ARCHITECTURE.md](GENERAL_REASONING_ARCHITECTURE.md) for the multi-domain evaluation plan.

## 1. Dataset principles

Every task instance must be reproducible, typed, and independently checkable. A benchmark is defined by its generator version, configuration, split manifest, canonicalization rules and content digest—not merely by a script name or a random seed.

Each record should contain:
- stable problem ID and generator version;
- domain and difficulty descriptors;
- structured problem input and goal;
- initial state;
- one or more verified solution traces, when available;
- final answer;
- split ID and generation seed;
- provenance and content digest.

Do not store hidden labels or oracle-only features in model-visible inputs. Keep train/validation/test manifests immutable once the primary protocol is frozen.

## 2. Trace supervision

A trace is a sequence of typed state/action/state transitions. Each step is checked by a verifier.

Requirements:
- allow multiple valid traces or document the canonical trace-selection rule;
- include corrupted and invalid traces for verifier tests, not as positive training targets;
- record why a trace is valid, not only a boolean;
- distinguish generator output, executor output and independent verifier output;
- make trace replay deterministic;
- include cases requiring recovery from an invalid action if recovery is part of the intended capability.

A textual explanation can accompany a trace, but text similarity must not be the primary correctness metric.

## 3. Split design

Random example splits are insufficient for a claim of reasoning generalization. Use multiple explicitly named axes:

| Axis | Train/validation/test separation |
|---|---|
| Surface/template | Hold out equation/program/problem templates |
| Composition | Hold out combinations of primitives seen individually in training |
| Depth | Hold out longer dependency chains or proof lengths |
| Magnitude | Hold out numerical ranges, with overlap controls |
| Structure | Hold out expression-tree shapes, constraint patterns or graph motifs |
| Domain transfer | Only after each constituent domain has independently passed |

Do not conflate these axes. Report each separately. A test that changes only constants is numerical extrapolation, not compositional generalization.

Prevent leakage through canonicalized duplicates, alpha-renaming, graph isomorphism where applicable, near-duplicate templates and generator artifacts. Document the limits of each deduplication method.

## 4. Evaluation metrics

Minimum metrics:
- final answer exact correctness;
- per-step action accuracy (where a single reference action is appropriate);
- valid-transition rate;
- trace completion rate;
- terminal-goal satisfaction;
- average and distribution of steps;
- invalid-action rate;
- premature/late halting;
- performance by split axis and difficulty;
- inference compute, executor work, latency and peak memory.

When multiple valid traces exist, exact teacher-action accuracy is misleading. Use verifier-accepted trajectory validity and goal satisfaction, plus set-valued or equivalence-aware action metrics where possible.

Report both end-to-end results and stagewise diagnostics:
- parsing/state construction;
- action selection;
- transition execution;
- verification;
- termination.

This isolates representation failures from reasoning failures.

## 5. Baselines and controls

For each initial task, include as applicable:
1. trivial/statistical baseline;
2. deterministic reference algorithm or search solver;
3. hand-written heuristic policy;
4. small feed-forward neural policy;
5. recurrent neural policy;
6. recurrent policy with memory only if justified;
7. executor-only and policy-only controls.

The deterministic solver defines task solvability and can provide teacher traces. It is not evidence that the neural model learned the procedure.

Match model comparisons on training data, tuning budget and either inference compute or parameter count. State which is matched. Report latency separately. Do not call a dense upper bound an exact executed operation count.

## 6. Statistical protocol

- Use at least five independent training seeds for primary comparisons unless a documented compute constraint requires a staged design.
- Evaluate compared models on the same frozen test instances.
- Select architecture and hyperparameters using validation only.
- Report per-seed results, aggregate mean/dispersion and uncertainty.
- Use paired comparisons because models share test instances.
- Account for both seed variation and test-instance variation; a hierarchical paired bootstrap or suitable mixed-effects model is preferred.
- Publish all failed runs and deviations from the preregistered protocol.
- Do not use test performance to revise generators, thresholds or architecture choices.

Thresholds such as a minimum practically meaningful improvement must be selected and justified before the test is run. Report raw results and intervals regardless of threshold outcome.

## 7. Dataset expansion

The current audited reasoning data supports arithmetic and simple linear equations only. Candidate future domains include:
- expression transformation and algebra;
- number theory with bounded, exact operations;
- propositional logic and constraint satisfaction;
- sequence/program induction;
- graph and algorithmic state transitions;
- geometry only after formal representation and independent verification are specified.

Do not claim domain coverage merely because a schema enum exists. A domain is supported only when generator, independent oracle/verifier, split protocol, tests and baseline results exist.

## 8. Dataset selection and repository naming

Do not infer dataset contents from the implementation repository name. Dataset decisions must be based on actual files, licenses, provenance, integrity, task relevance and measured coverage. The R00 audit reports that no training dataset is committed and that some data is generated locally; it does not establish the contents of those local datasets.

## 9. Acceptance gates

A task family is not ready for architecture comparison until:
- generator correctness is tested against independent hand cases;
- verifier catches deliberately corrupted traces;
- splits are frozen and leakage-audited;
- deterministic solver/heuristic baselines are reported;
- the simplest neural baseline can fit the training distribution;
- metrics distinguish step validity from final correctness;
- resource and compute accounting are documented.

A model is not said to generalize because it fits training data or passes random holdout. The claim must name the exact held-out axis and distribution.


## 10. Multi-domain evaluation requirements

A programme-level claim requires more than success on one task family. Maintain separate frozen datasets/environments for mathematically, logically, algorithmically and planning-oriented tasks. A domain counts as implemented only when its task semantics, generator/environment, independent verifier, split protocol, tests and baselines exist.

For each controller report:
- per-domain in-distribution and OOD performance;
- structural, compositional and depth/horizon generalization;
- cross-domain zero-shot and few-shot transfer separately;
- recovery after invalid actions, dead ends or changed constraints;
- robustness to renaming, permutations and irrelevant distractors;
- calibration/abstention on under-specified or unsolved tasks;
- model compute, environment operations, verifier calls, latency and memory.

Compare a shared controller with domain-specific controllers and transparent heuristics. Report negative transfer and per-domain regressions; do not hide them in an aggregate score. Use paired frozen instances and multiple independent training seeds.

## 11. Separation of capability claims

Use precise claims:
- **task execution:** a system completes a specified task;
- **multi-step control:** it selects valid dependent operations over a trajectory;
- **structural generalization:** it succeeds on held-out structures within a domain;
- **compositional generalization:** it succeeds on unseen combinations of familiar operations;
- **cross-domain transfer:** a shared mechanism transfers across distinct task families;
- **open-ended reasoning:** only claim after robust language grounding, uncertainty handling and independent evaluation on genuinely unfamiliar tasks.

Passing R01 supports, at most, a narrow result about equation-balancing control and the supporting infrastructure. It cannot support the later claims.
