# R2-01 — Mathematical Foundation: Exact Expression Evaluation and Learned Action Selection

**Date:** 2027-01-01  
**Status:** AUTHORIZED — bounded implementation task  
**Owner:** Sarvam (implementation, experiments and evidence)  
**Research/specification owner:** ChatGPT  
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs  
**Research repository:** https://github.com/unknown-xenon-star/ai_research  
**Prerequisite:** R2-00 closeout evidence in the implementation repository  
**Strategic source:** `reasoning/R2_MATH_LOGIC_PROGRAMME.md`  
**Programme roadmap:** `reasoning/ROADMAP.md`

---

## 0. Mission and scope

Build the first genuinely learned mathematical action-selection pilot on top of the R2-00 typed-state, candidate-action, executor and independent-verifier foundations.

R2-01 adds a new, bounded task family: **exact evaluation of structured rational arithmetic expression trees**. The model must select legal local reductions from the public expression state, execute a multi-step trace, and reach the exact rational result. The benchmark must test generalization to held-out expression templates, operator compositions and greater tree depth.

This is not a general mathematics model and is not a language model. It is a controlled experiment to determine whether a small neural policy can learn a reusable mathematical procedure rather than memorize a fixed action order or exploit generator artefacts.

**Do not expand into** polynomial algebra, equation solving beyond the existing R2-00 task, inequalities, calculus, geometry, predicate logic, natural-language parsing, search-heavy theorem proving, large Transformers, or broad model scaling. Those require later specifications.

R2-01 is complete only when:
1. R2-00's new host evidence has been reconciled into committed artifacts;
2. the expression task has exact, typed semantics and an independent checker;
3. deterministic datasets and structural/compositional/depth holdouts are frozen and audited;
4. a small learned policy is trained and evaluated against meaningful baselines;
5. all results are reproducible and reported without overstated capability claims.

## 1. Mandatory Phase 0 — close out R2-00 before extending it

The research owner supplied a fresh Windows release run with these results:

- `cargo test --release --test r2_00 -- --nocapture`: **16 passed, 0 failed**.
- `cargo run --release --bin r2_00 -- r2_00_results.json`: completed.
- Entailment balance: train 150/150; validation 50/50; structural 50/50; depth 50/50; adversarial 50/50.
- Leakage audit: duplicate IDs 0; semantic cross-split overlap 0; semantic duplicates 0; structural-holdout overlap 0; visible-root leaks 0; visible-trace leaks 0.
- Math learned policy: 22 parameters / 176 bytes; 30 epochs; loss 1.5466 to 0.1226; 300/300 train and 100/100 on each of structural, compositional, depth and adversarial math splits.
- Math reference and independent rule-based baselines: 100% on every math split.
- Entailment truth-table baseline: 100% on every split; random and majority-class baselines are approximately 50%.
- Proof reference and rule-based baselines: 100/100; random legal: 0/100.

The exact run output is in the research-owner's handoff message dated 2027-01-01. Treat it as supplied host evidence, not as a run performed by Sarvam. Do not invent missing environment details.

### 1.1 Reconcile and commit the evidence

Inspect the current `r2-00` branch and compare it with the supplied output. The remote report currently contains stale pre-R2-00A/R2-00B values (11 tests, imbalanced entailment splits and no learned scores). Correct this before doing R2-01 implementation.

Update, as applicable:
- `R2_00_REPORT.md`: replace stale test counts, split list, digests, leakage, label balance, learned-baseline results, gate statuses and next action;
- `R2_00_TEST_OUTPUT.txt`: include the complete current 16-test output and the exact command;
- `r2_00_results.json`: regenerate from the current implementation and ensure it matches the supplied host run; do not hand-edit metrics;
- `R2_00_IMPLEMENTATION_PLAN.md`: preserve decisions, but correct any stale split/schema descriptions;
- README and report links only where needed.

Use the exact digests and values from the supplied host output. The run includes a new `entail/val` split. Do not retain old digest or old 11-test claims.

If the current checked-out code does not reproduce the supplied result, stop and identify the exact commit/code mismatch. Do not silently attribute results to a different commit. Record:
- implementation commit SHA;
- evidence provenance (supplied host log versus Sarvam-run);
- toolchain and host only when actually known;
- exact commands and outputs;
- known limitations.

R2-00 may be marked **implementation evidence complete, pending research review** only after the report, text output and JSON agree. Do not claim that a 22-parameter hand-feature linear scorer is a general reasoning model. The 100% smoke scores establish performance on this frozen small benchmark only.

Commit and push the reconciled R2-00 artifacts before beginning Phase 1. Report the commit SHA.

## 2. R2-01 task contract

### 2.1 Expression language

Implement a versioned typed AST for exact rational expressions:

- `Const(Rational)`
- `Neg(Expr)`
- `Add(Expr, Expr)`
- `Sub(Expr, Expr)`
- `Mul(Expr, Expr)`
- `Div(Expr, Expr)`

Use the existing normalized rational type if its invariants are adequate. Rational values must have a positive denominator, coprime numerator/denominator, and canonical zero. All arithmetic must be exact; floating point is forbidden in the correctness path.

Division is defined only when the divisor evaluates to a nonzero rational. The generator must produce well-defined expressions. The parser, constructor and executor must reject malformed trees and division-by-zero transitions explicitly. Define overflow/bounds behavior; never wrap silently.

The initial task is expression evaluation only. No variables or symbolic algebra in this milestone.

### 2.2 Public state and typed actions

A public state contains:
- the current expression tree;
- versioned schema/task metadata;
- the declared action budget;
- opaque node handles where actions need stable references.

It must not contain the target rational, a precomputed answer, the teacher trace, future states, generator-family labels, or evaluator-only metadata.

The initial action set is deliberately small:

- `ReduceNode(node_id)`: legal only when the selected node is a supported operator and all of its immediate children are rational constants. Compute that node exactly and replace it with the resulting constant.
- `Stop`: legal only when the root is a single rational constant.

A reduction changes only the selected subtree. It must not recursively simplify ancestors or siblings. Node IDs are opaque handles and must not encode tree position, value, depth, or the reference action. Reassigning IDs and reordering commutative operands must preserve semantics and policy-visible equivalence.

Enumerate every legal candidate from the current public state. Candidate enumeration must not inspect a teacher trace, hidden answer, future state or success label. Candidate ordering must not encode a preferred action.

### 2.3 Independent verification

Implement an independent expression evaluator and trace checker. The checker must not call:
- the production executor;
- the candidate enumerator;
- the reference policy;
- the dataset generator's answer routine;
- cached target values or recorded validity booleans.

It must independently:
1. validate the AST and rational invariants;
2. recompute the selected local reduction and expected successor;
3. verify that the submitted successor differs only at the selected subtree;
4. check exact semantic preservation;
5. enforce action legality and budget;
6. require a valid `Stop` at a constant root;
7. independently evaluate the original expression and compare it with the terminal answer.

Document shared low-level parsing/types. Add deliberately corrupted traces: wrong node, wrong operator result, changed sibling, changed ancestor, stale ID, repeated/unknown ID, premature Stop, action after Stop, division by zero and budget overrun.

### 2.4 Multiple valid traces

Many expression trees have several simultaneously reducible subtrees. Do not force one arbitrary left-to-right trace to be the only correct target.

At each state, define the **valid target set** as all legal `ReduceNode` candidates that the independent checker confirms lead to a valid successor. The training loss and action metrics must support set-valued targets. A policy receives credit for selecting any member of the valid set.

Reference traces are for reproducible baselines and optional supervision only. They are never model inputs. If behaviour cloning is used, report that limitation and compare against a set-valued objective or augmentation over multiple valid reduction orders.

## 3. Dataset and split protocol

Implement a deterministic generator with an explicit version, seed, PRNG, configuration and draw order. Freeze manifests and SHA-256 digests before final test evaluation.

Generate a small pilot first; measure unique canonical trees and coverage before choosing final sizes. Target a practical initial scale around:
- train: 10,000 expressions;
- validation: 1,000;
- structural holdout: 1,000;
- compositional holdout: 1,000;
- depth holdout: 1,000;
- adversarial/distractor holdout: 1,000.

If uniqueness or runtime makes these counts infeasible, report the measured constraint and propose a smaller frozen manifest; do not silently duplicate examples to reach a target.

Vary:
- all five operators and operator frequencies;
- tree balance and branching structure;
- expression depth and number of reduction steps;
- positive, negative, zero and fractional constants;
- operand order and equivalent commutative presentations;
- magnitude and denominator ranges within declared safe bounds.

Required splits:
1. **Train/validation:** bounded depth and mixed operator compositions.
2. **Structural holdout:** unseen tree shapes/templates.
3. **Compositional holdout:** hold out selected operator compositions while retaining the component operators in training.
4. **Depth holdout:** strictly deeper trees / longer reduction horizons than training.
5. **Adversarial holdout:** irrelevant-looking subtrees, negative values, nested negation, zero-valued subexpressions and distractor structures, without introducing undefined division.

The exact split construction must be written before generation. Prevent leakage using canonicalized tree fingerprints and semantic fingerprints. Keep all alpha-equivalent / commutative-equivalent presentations in one split. Report both structural and semantic overlap. Do not use only random row splitting.

For every split publish counts, depth/size/operator histograms, rejection counts, seed/configuration and digest. Ensure no hidden target, future action, teacher trace or split label enters model-visible features.

## 4. Policies and baselines

Implement and compare:

1. **Reference policy:** deterministic valid reduction order (e.g. leftmost/depth-first); used as a solvability baseline, not evidence of learning.
2. **Independent heuristic:** separately implemented policy with a meaningfully different valid reduction order (e.g. deepest-first or rightmost-first). It must not alias the reference function.
3. **Random legal:** fixed-seed selection from legal candidates.
4. **Learned policy:** small neural candidate scorer trained only on train examples/states. It must score the current public tree and legal candidate, then choose among enumerated candidates. No target value or future trace may be read.

For the learned policy, begin with the smallest sensible architecture that can represent tree context (for example, a compact tree encoder plus candidate-scoring head). A flat fixed-width feature table that directly encodes a preferred tree position is not acceptable as the only learned model. Keep parameter count modest and report it. Do not start with a large Transformer.

Use validation only for model selection. Do not inspect held-out test results while changing architecture or hyperparameters. Use at least three seeds for an exploratory pilot; if the pilot is promising and compute permits, run five independent seeds for confirmatory results. Report all seeds, including failed runs.

Compare against R2-00's 22-parameter linear scorer as a historical baseline where it can be applied meaningfully; do not pretend its equation-specific features are an expression-tree model.

## 5. Evaluation

Report per split and per seed:

- exact final-answer accuracy;
- independently verified complete-trace success;
- valid-transition rate;
- set-valued candidate accuracy at each decision;
- action count / steps to completion;
- invalid actions, premature stops, budget exhaustion and loops;
- performance by depth, operator composition, tree shape and rational complexity;
- parameter count, model bytes, training time, inference latency and peak memory;
- executor and verifier calls / cost.

The primary success metric is **independently verified exact completion**, not teacher-action accuracy. Distinguish teacher-forced candidate selection from free rollout. Do not combine train, validation and OOD into one headline score.

A 100% score on the generated test set is not enough by itself to claim broad reasoning. Include baseline comparisons, denominators, uncertainty across seeds and clear limits.

## 6. Required tests and gates

### Gate A — expression semantics
- AST validation and serialization round trips;
- exact arithmetic for every operator and sign/zero/fraction edge cases;
- division-by-zero rejection;
- overflow/bounds behavior;
- independent hand-calculated cases.

### Gate B — executor and checker
- valid local reductions preserve exact value;
- only selected subtree changes;
- invalid/corrupted traces are rejected;
- checker does not call executor, candidate enumerator or reference policy;
- checker accepts valid traces from both reduction orders.

### Gate C — invariance and information boundaries
- opaque-ID reassignment leaves semantics and candidate equivalence unchanged;
- commutative operand permutation preserves answer and set-valued valid-action semantics;
- candidate order does not encode teacher action;
- model inputs contain no answer, trace, future state, generator label or split label.

### Gate D — dataset
- deterministic regeneration and digest verification;
- canonical structural/semantic deduplication;
- declared structural/compositional/depth holdouts are actually disjoint on their declared axes;
- no answer/trace leakage;
- all distributions and rejection statistics reported.

### Gate E — learning and evaluation
- reference, independent heuristic and random legal baselines run;
- learned model trains reproducibly on train only;
- free rollouts are checked by the independent checker;
- metrics include exact denominators, multiple seeds and resource use;
- no test-set tuning.

Do not weaken a failed gate. Mark it FAIL/PARTIAL, preserve the failing evidence, and fix the underlying cause.

## 7. Execution sequence

1. Complete Phase 0 R2-00 report/artifact reconciliation and push.
2. Write `R2_01_IMPLEMENTATION_PLAN.md` with modules, schema, generator design, model choice, resource budget and test map. Stop for review only if a contract ambiguity changes semantics; otherwise proceed.
3. Implement AST, exact evaluator and independent checker.
4. Implement local candidate enumeration, executor and reference/heuristic/random policies.
5. Implement deterministic generator, frozen splits and leakage audit.
6. Add invariance, corruption and information-boundary tests.
7. Implement and train the small tree-aware neural candidate scorer.
8. Run exploratory seeds; select only on validation.
9. Freeze configuration and evaluate on all held-out splits.
10. Write the final report and machine-readable results.

Use focused tests during development and the complete release test suite at the end. Avoid excessive diagnostics unrelated to a failing gate.

## 8. Required deliverables

In `alphamax7/ffhq-diffusion-rs`:
- isolated `src/r2/expression.rs` (or equivalent);
- independent evaluator/checker;
- candidate enumerator and executor;
- deterministic generator and frozen manifests/digests;
- reference, independent heuristic, random and learned policies;
- tests for Gates A–E;
- CLI entry point for generation, audit, training and evaluation;
- `R2_01_IMPLEMENTATION_PLAN.md`;
- `R2_01_REPORT.md`;
- machine-readable `r2_01_results.json`;
- captured test/evaluation output.

In `unknown-xenon-star/ai_research`, return an evidence-based status update proposal with links and commit SHAs. Do not claim R2-01 complete until the implementation artifacts are pushed and all gates have evidence.

## 9. Forbidden shortcuts and scope changes

- No answer or oracle leakage into policy inputs.
- No executor/reference/teacher calls from the learned policy.
- No one-hot tree-position feature that trivially encodes the chosen action as the only learned model.
- No fixed teacher-action accuracy presented as reasoning success.
- No single trace treated as the only valid trace when multiple reductions are valid.
- No floating-point correctness path.
- No test-set tuning or post-hoc split changes.
- No unreported changes to generator distributions, action semantics or metrics.
- No broad capability, intelligence or generalization claims from this bounded task.
- No expansion to symbolic variables, polynomial manipulation, equations, logic or other domains without a new approved contract.

## 10. Completion report and handoff

The final report must state:
- exact implementation commit and branch;
- R2-00 closeout commit and evidence provenance;
- toolchain, hardware and commands actually used;
- schema/generator versions and frozen digests;
- gate-by-gate PASS/FAIL/PARTIAL with evidence;
- model architecture, parameter count and training configuration;
- per-seed/per-split results with denominators;
- baseline comparisons and uncertainty;
- verifier independence and corruption evidence;
- runtime, memory, latency and verifier cost;
- failed runs, limitations and the single recommended next step.

Commit and push coherent increments. Never report a test as passed unless its output exists. If a host run is supplied by the research owner, label it as supplied evidence rather than Sarvam-run evidence.

**This task authorizes R2-01 only. It does not authorize R2-02, logic-policy training, joint math/logic training, large-scale training or model scaling.**
