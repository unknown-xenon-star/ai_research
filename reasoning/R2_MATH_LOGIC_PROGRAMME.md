# R2 — Mathematical and Logical Reasoning Programme

**Status:** STRATEGIC DESIGN — research specification; implementation not yet authorized  
**Date:** 2027-01-01  
**Implementation repository:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs)  
**Relationship to R01:** R01 remains a separate minimal equation-transformation pilot. R2 is a new, broader research programme; R01's small architecture and task limits do not constrain R2.

## 1. Objective

Develop a neural reasoning system with strong, measurable mathematical and logical problem-solving ability. Prioritize correctness, multi-step depth, compositional generalization, proof validity, and recovery from mistakes over conversational fluency.

R2 must be evaluated on whether it can solve problems whose structures, compositions, lengths, and proof dependencies are held out from training—not merely reproduce familiar solution templates.

The central hypothesis is that some reusable reasoning procedures can be learned in a shared neural core, while mathematics and logic retain domain-appropriate representations, operators, and verifiers. This is a hypothesis to test, not an assumed fact.

## 2. Capability targets

### Mathematics
Build capability progressively across:
- Exact arithmetic, fractions, ratios, signed numbers, powers and roots.
- Algebraic expression parsing, simplification, equations, inequalities and systems.
- Functions, composition, inverses, sequences, series and elementary discrete mathematics.
- Number theory, combinatorics and probability.
- Geometry through explicit objects, relations and constraints.
- Multi-step derivations and proof construction.

### Logic
Build capability progressively across:
- Propositional syntax, truth-functional semantics and entailment.
- Predicate logic, quantifiers, variable binding and substitution.
- Natural deduction and sequent-style proof steps.
- Contradiction, contraposition, equivalence and proof by cases.
- Constraint satisfaction, satisfiability and bounded search.
- Relational and compositional reasoning over graphs and structured facts.

### Cross-cutting capabilities
- Maintain explicit intermediate state over long solutions.
- Select operations based on preconditions and expected progress.
- Detect invalid steps and contradictions.
- Backtrack, revise a plan and recover from a wrong branch.
- Explain a result through a trace that can be independently checked.
- Generalize under renaming, permutation, distractors and unseen combinations.

## 3. Proposed system architecture

Use a hybrid neural reasoning system, not a next-token-only language model.

### 3.1 Typed input representations
Provide structured encoders for:
- Mathematical expressions and equations as typed syntax trees / expression graphs.
- Logical formulae as typed syntax trees with explicit scope and binding.
- Problem text through a language encoder that maps into structured task representations; do not make free-form text the only internal representation.

Canonicalization may remove irrelevant syntactic variation, but must preserve semantic distinctions and variable binding.

### 3.2 Shared reasoning core
Investigate a shared controller with:
- A Transformer-style interaction backbone for relational context.
- Recurrent or iterative refinement steps for multi-step computation.
- Explicit working memory for goals, assumptions, intermediate results and dependencies.
- A controller that selects typed operations and decides when to verify, continue, backtrack or stop.

Do not assume all components are necessary. Compare ablations against simpler baselines and retain only components with measurable benefit.

### 3.3 Domain-specific adapters
Separate typed mathematical and logical adapters:
- Math adapter: expression operations, equation transformations, arithmetic procedures and proof objects.
- Logic adapter: inference rules, substitutions, unification where applicable, proof-state transitions and constraint operations.

Adapters may share embeddings or controller layers where evidence supports sharing, but must not force both domains into one lossy universal ontology.

### 3.4 Verification and search
Use independent deterministic tools to check:
- Arithmetic and algebraic equivalence.
- Preconditions and postconditions of transformations.
- Logical entailment and proof-rule validity.
- Final answers and proof traces.

Verification must not silently solve the benchmark for the model. Search may be introduced as an explicit, budgeted capability and must be compared with no-search controls. Record neural decisions, tool calls, search nodes, compute and verifier outcomes separately.

## 4. Scale strategy

R2 is not required to remain tiny. However, parameter count is a controlled experimental variable, not a proxy for reasoning.

Proposed capacity ladder (targets, not fixed commitments):
| Tier | Approximate trainable parameters | Purpose |
|---|---:|---|
| R2-S | 10–30M | Validate data pipeline, representations and training loop |
| R2-M | 50–100M | Main reasoning-capacity experiment |
| R2-L | 200–500M | Scaling study after stable medium-scale results |

Select the first executable size from measured GPU memory, sequence/state length, optimizer-state memory and throughput. Record actual parameter count, active parameters, precision, batch size, context/step budget and peak memory. Do not silently shrink the architecture or claim a tier that was not built.

Use parameter-matched comparisons where feasible. Compare compute and data budgets as well as parameter counts. Scaling is justified only when it improves held-out reasoning metrics.

## 5. Training programme

Use a curriculum with explicit task generators and independently checked targets.

### Stage A — Foundations
- Exact arithmetic and expression evaluation.
- Local symbolic transformations with explicit preconditions.
- Propositional truth tables and elementary entailment.
- Short proof traces and state-transition prediction.

### Stage B — Compositional procedures
- Multi-operation algebra and equation solving.
- Quantifier scope, substitution and multi-step deduction.
- Mixed problem families requiring selection and composition of procedures.
- Variable renaming and structural permutation augmentation.

### Stage C — Long-horizon reasoning
- Longer derivations with intermediate goals.
- Proof dependency tracking and explicit working memory.
- Distractors, irrelevant facts and delayed dependencies.
- Backtracking and recovery after injected or self-generated mistakes.

### Stage D — Joint mathematical/logical learning
- Mathematical proof tasks with explicit logical subgoals.
- Logic problems involving arithmetic or finite mathematical structures.
- Shared-controller versus separate-specialist comparisons.
- Measure positive and negative transfer; do not assume joint training is beneficial.

Training data should combine procedural synthetic generation, curated textbook-style problems where licensing permits, formal proof traces, and adversarially generated counterexamples. Split by generator families, structural templates, composition patterns and depth—not only random example rows. Deduplicate normalized problem structures across splits.

## 6. Evaluation protocol

Maintain separate train, validation and sealed test generators. Report per-domain and aggregate metrics; never let a strong arithmetic score conceal weak proof performance.

### Core metrics
- Exact final-answer accuracy.
- Proof/trace validity and completeness.
- Step validity and first-invalid-step rate.
- Solved rate by reasoning depth and operator count.
- Generalization to unseen compositions and longer horizons.
- Robustness to renaming, permutation, distractors and equivalent formulations.
- Recovery rate after a controlled error.
- Calibration / abstention when a problem is outside supported scope.
- Compute: tokens or state steps, wall time, memory, verifier calls and search nodes.

### Required baselines
- Deterministic domain solvers as upper-bound/correctness controls where available.
- Simple learned baselines.
- Math-only and logic-only specialists.
- Shared-core joint model.
- Ablations without recurrent refinement, explicit memory, verification feedback and search.

### Evidence standard
A claim of mathematical or logical reasoning improvement requires gains on held-out structural and compositional tests, valid intermediate traces, and replication across seeds. Training accuracy or final-answer accuracy alone is insufficient. Report failures and confidence intervals where sample sizes permit.

## 7. Milestones and gates

| Milestone | Deliverable | Acceptance gate |
|---|---|---|
| R2-00 | Formal task ontology, generators, split protocol and architecture specification | Every task has explicit state, action/answer contract and independent checker |
| R2-01 | Math foundation baseline | Reliable exact arithmetic and short algebraic traces on held-out templates |
| R2-02 | Logic foundation baseline | Valid propositional and bounded predicate deductions on held-out structures |
| R2-03 | Shared reasoning core prototype | Reproducible comparison against domain specialists |
| R2-04 | Long-horizon memory and recovery | Measured depth scaling and recovery, not just short-task accuracy |
| R2-05 | Joint math/logic training | Positive transfer or clear evidence that sharing is not beneficial |
| R2-06 | Generalization benchmark | Sealed compositional, structural and adversarial evaluation |
| R2-07 | Capacity scaling | Controlled S/M/L comparison under documented compute budgets |

## 8. First implementation target

Do not begin with the entire curriculum or a large model. The first R2 implementation task should be R2-00 plus a small vertical slice:
1. Define typed math and propositional-logic state schemas.
2. Implement independent validators for a small set of operations/inference rules.
3. Build deterministic generators with structural train/validation/test splits.
4. Establish a baseline model that predicts typed actions over explicit candidate sets.
5. Measure trace validity, depth generalization and permutation/renaming invariance.
6. Record resource use and parameter count.

This vertical slice validates the infrastructure without pretending to establish broad reasoning capability. Expand only after the checks are reproducible.

## 9. Relationship to R01 and execution policy

- R01 correctness repair and its acceptance gates remain a separate workstream.
- R2 may be designed in parallel, but no R2 implementation, training run, dataset expansion or GPU allocation is authorized by this document alone.
- Sarvam must receive a separate explicit implementation task before making R2 code changes.
- Preserve R01 results as historical evidence; do not merge R01 metrics into R2 claims.
- The implementation repository name does not imply use of the FFHQ image dataset.

## 10. Key research risks

1. **Shortcut learning:** templates or generator artifacts may be memorized. Use structural splits and adversarial counterexamples.
2. **Verifier leakage:** tools may solve tasks rather than check them. Separate execution from checking and audit tool interfaces.
3. **Invalid traces:** correct final answers can hide unsound intermediate steps. Score proof/trace validity independently.
4. **Representation bottlenecks:** a single universal representation may erase domain-specific structure. Compare typed adapters.
5. **Long-horizon degradation:** local accuracy may not survive long rollouts. Measure first divergence and depth curves.
6. **Negative transfer:** joint training may hurt one domain. Maintain specialist controls.
7. **Compute-limited conclusions:** report actual hardware, memory and budgets; do not confuse a resource ceiling with a capability ceiling.

**Current status:** R2 is a strategic research design only. No R2 model exists yet, no parameter count has been measured, and no R2 capability result is claimed.
