# R2-00 — Architecture, Representations, Datasets, and Independent Verification

**Programme:** R2 — Mathematical and Logical Reasoning  
**Milestone:** R2-00  
**Status:** Research/design specification; implementation is not authorized by this document  
**Date:** 2027-01-01  
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs

## 0. Purpose and completion definition

R2-00 converts the strategic R2 programme into an implementable, auditable technical contract. It settles the first model boundary, mathematical and logical state representations, task/action schemas, deterministic data generation, split methodology, independent validators, and baseline evaluation protocol.

R2-00 is complete only when another engineer can implement the narrow vertical slice from this specification without inventing task semantics or relying on hidden oracle information.

**R2-00 does not require a trained general reasoning model.** It establishes correct infrastructure and a small, reproducible benchmark. The first vertical slice is exact rational arithmetic and linear equation transformations, plus propositional logic. Predicate logic, geometry, advanced mathematics, and long-horizon planning remain later extensions.

### Deliverables
1. Versioned typed state and action schemas for the initial math and logic domains.
2. Canonical serialization and semantic-equivalence rules.
3. Deterministic generators with frozen seeds and structural splits.
4. Independent validators that do not call the generator's reference solver or teacher policy.
5. Dataset manifests, hashes, and leakage checks.
6. A small typed-action baseline and deterministic reference baselines.
7. Tests for semantic correctness, invalid actions, renaming/permutation invariance, and verifier independence.
8. A reproducible report containing counts, denominators, resource use, and known limitations.

## 1. Architecture decision for the first vertical slice

### 1.1 Recommended minimum architecture

Do not begin with a large language model or the full R2 architecture. Use a small typed neural policy with:
- Domain-specific input encoders for math and propositional logic.
- A shared state/action scoring interface, but initially separate domain encoders and output heads.
- Explicit candidate-action enumeration from the current public state.
- A learned scorer that ranks legal candidate actions.
- A deterministic executor that applies the selected action.
- An independent verifier that checks transitions and terminal answers.
- A bounded rollout controller with explicit stop and failure outcomes.

This is an infrastructure baseline, not a claim that a shared reasoning core is optimal. Compare separate math/logic policies against shared parameters only after each domain works independently.

### 1.2 Separation of responsibilities

| Subsystem | May do | Must not do |
|---|---|---|
| Parser/normalizer | Parse input and construct typed state | Add hidden solution information |
| Candidate enumerator | Generate actions legal by public preconditions | Consult future reference trace or success labels |
| Neural policy | Score current state and candidate actions | Read answer, roots, hidden aggregates, or future actions |
| Executor | Apply an action with explicit preconditions | Silently repair invalid actions |
| Reference solver | Produce a baseline/teacher trace | Supply hidden features to the learned policy |
| Independent verifier | Check a proposed transition or proof | Call the reference solver to decide validity |
| Evaluator | Compute metrics from recorded traces | Modify model decisions or states |

A task instance is a tuple of domain, initial state, public task specification, limits, and instance ID. A transition maps current state and action to next state, status, and evidence. Status must distinguish valid, invalid, terminal success, terminal failure, and budget exhaustion.

The policy observes only the current state, explicitly public task fields, and remaining budget. It must not observe reference traces, future states, hidden target values, or evaluator labels.

## 2. Mathematical representation

### 2.1 First-slice scope

Implement exact rational arithmetic and linear equations in one variable. Do not use floating-point arithmetic in the correctness path.

Represent a rational as a normalized numerator/denominator pair:
- denominator strictly positive;
- numerator and denominator coprime;
- zero represented as 0/1;
- denominator zero invalid.

Use arbitrary-precision integers if supported. If bounded integers are used, define overflow explicitly and prove generator bounds fit.

### 2.2 Typed expression representation

Use a typed expression AST with:
- Const(Rational)
- Var(SymbolId)
- Add(Expr, Expr)
- Sub(Expr, Expr)
- Mul(Expr, Expr)
- Div(Expr, Expr)
- Neg(Expr)

For the first equation task, an executable normalized linear form is sufficient: a*x + b = c*x + d, where all coefficients are exact rationals. Preserve the original AST separately when syntax-sensitive tasks require it.

A state includes left/right linear forms, variable identity, public task metadata, step index, remaining action budget, and stable term identities only when actions refer to terms. IDs are opaque references, not semantic features. Consistent ID reassignment and term reordering must not change mathematical meaning or semantic decisions.

### 2.3 Initial math actions

1. CombineLikeTerms(side, id_a, id_b): combine two terms of the same kind on the same side.
2. MoveTerm(id): transfer a term to the opposite side with sign inversion.
3. ScaleBothSides(factor): multiply both sides by a nonzero rational factor. Initially restrict the action to a justified reciprocal when isolating the variable.
4. Stop: terminate only when the equation is in an accepted solved canonical form.

Action legality must be mathematically defined and checked by executor and independent verifier. For term-based scaling, the selected variable term must be nonzero, on the permitted side, and the only variable term in the entire equation; constants may remain on either side. A condition such as left_terms length equals one is not a valid substitute.

### 2.4 Math terminal semantics

For a*x = b with a nonzero, the solution is x=b/a. For 0*x=b, b=0 means infinitely many solutions and b nonzero means no solution. The first pilot may generate unique-solution equations only, but the state/terminal contract must classify degenerate cases explicitly.

The checker must verify equivalence of initial and final equations, correctness of the claimed solution by exact substitution, and validity of every individual transition.

## 3. Logical representation

### 3.1 First-slice scope

Begin with propositional logic. Predicate logic is deferred because quantifier scope, variable binding, substitution, and unification add substantial semantic complexity.

Represent formulae as a typed AST:
- Atom(AtomId)
- Not(Formula)
- And(Formula, Formula)
- Or(Formula, Formula)
- Implies(Formula, Formula)
- Iff(Formula, Formula)

Truth constants may be included if required. Atom renaming must preserve semantics. Canonicalization may reorder commutative operands only where proof/action semantics are preserved.

### 3.2 Logical task types

**A. Entailment**
- Public premises: finite set/list of propositional formulae.
- Public query: a formula.
- Terminal answer: entailed, not_entailed, or unknown for deliberately bounded procedures.
- Ground truth: truth-table semantics over the finite atom set.

**B. Proof-state transition**
- Public proof context and current goal.
- Model proposes a typed inference action.
- Executor applies only a rule whose preconditions hold.
- Independent verifier checks the resulting proof state.
- Terminal success requires the goal to be derivable under the specified proof system.

Initial proof rules should be few and completely specified, for example conjunction introduction/elimination and implication elimination (modus ponens). Assumption introduction/discharge may be added only with correctly represented scopes.

Do not claim completeness for a bounded proof system unless established. Distinguish semantic entailment labels from proof-construction success.

### 3.3 Future binder support

Reserve schema space for binder-aware formulae. Predicate logic must later represent bound-variable identity, quantifier scope, capture-avoiding substitution, and free-variable checks explicitly. Do not encode predicate formulae as plain strings.

## 4. Dataset generation and split protocol

### 4.1 General requirements

Every generator is deterministic given generator version, seed, configuration, and split identifier. Specify PRNG and draw order. Persist configuration and seed. Hash serialized examples and split manifests.

Each example includes stable ID, domain/task type, schema version, public state, target answer or reference trace stored separately from model-visible fields, generation metadata, difficulty descriptors, canonical semantic fingerprint, and split assignment.

### 4.2 Math generators

Generate exact rational linear equations from known nonzero coefficients and solutions, then derive the equation. Vary:
- term count;
- positive/negative coefficients;
- integer and rational coefficients;
- left/right placement;
- term order;
- symbol names and opaque IDs;
- equivalent syntactic presentations.

Reject or separately label degenerate equations according to the task contract. Prevent train/test overlap with canonical semantic fingerprints and generator-family separation.

### 4.3 Logic generators

Generate propositional formulae and entailment tasks with controlled atom count, formula depth, connective distribution, premise count, proof depth, distractor premises, and equivalent syntactic variants.

For entailment, compute labels independently using exhaustive truth-table semantics for bounded atom counts. For proof tasks, generate traces with a reference proof constructor but validate each proof independently.

### 4.4 Structural splits

Random row-level splitting is insufficient. Create split families that hold out:
- formula/tree templates;
- operation compositions;
- depth ranges;
- term-count ranges;
- premise/query structures;
- symbol-renaming and term-order variants.

Use generator-family or canonical-structure separation, not only random seeds. No canonical semantic fingerprint or prohibited equivalent variant may cross splits.

Maintain:
1. IID diagnostic split.
2. Structural holdout split.
3. Compositional holdout split.
4. Depth extrapolation split where defined.
5. Adversarial/distractor robustness split.

Keep test manifests sealed from model selection. Choose dataset sizes only after measuring uniqueness and coverage; do not invent large counts before checking diversity.

### 4.5 Leakage checks

Automated checks must test duplicate IDs/examples, canonical semantic fingerprint overlap, prohibited structural overlap, answer/future-trace leakage in model-visible features, and split-specific artefacts that trivially identify labels. Publish overlap counts and rejected-collision samples.

## 5. Independent verification

### 5.1 Independence rule

A verifier must not call the reference solver, teacher-policy function, dataset generator's answer routine, or cached target labels as a substitute for checking a submitted transition. It may share low-level types and parsing utilities, but its correctness path must be separately implemented and tested. Document shared code.

### 5.2 Math verification

For each proposed action:
- check preconditions from current state;
- recompute the expected successor independently;
- compare semantic equality of actual successor;
- reject illegal or malformed transitions.

For final answers, substitute the claimed value into the original equation using exact rational arithmetic, independently verify uniqueness where required, and check every trace step.

Use property-based tests for equivalence-preserving transformations and adversarial invalid-action tests.

### 5.3 Logic verification

For entailment, enumerate all valuations over the bounded atom set and determine whether every valuation satisfying the premises also satisfies the query.

For proof traces, check each inference rule's premises and conclusion, track assumption/discharge scopes, reject unavailable premises and improperly discharged assumptions, and independently check the final goal.

Do not use the same proof generator as the proof checker.

### 5.4 Verifier tests

Test valid transitions/proofs, malformed ASTs and IDs, illegal actions, sign/coefficient/denominator edge cases, reordered equivalent representations, atom renaming, corrupted successors, invalid intermediate steps, and agreement with a second independent implementation on a small exhaustive domain.

Measure false-accept and false-reject rates on generated valid and invalid cases. Passing unit tests alone does not establish verifier independence.

## 6. Candidate actions and information boundaries

Candidate enumeration depends only on current public state and declared action schema. It must not use reference next action, future state/trace, hidden solution, eventual success, test labels, or evaluator outcomes.

Record canonical semantic action representations. Candidate order must not encode privileged information. If multiple actions are semantically equivalent, allow all equivalent targets or use a deterministic tie-break based only on observable semantics.

Model inputs must exclude hidden roots/aggregates, future actions, reference trace position, and generator-only labels unless explicitly included in a separate experiment.

## 7. Baselines

The vertical slice includes:
1. Deterministic reference solver, for solvability and reference traces; not a learned baseline.
2. Independently implemented rule-based policy, not an alias of the reference solver.
3. Random legal-action policy.
4. Small learned typed-action baseline scoring current-state candidates.
5. Optional direct-answer baseline for entailment/simple equation tasks, reported separately from trace generation.

Report math and logic separately. Do not combine into a headline score until per-domain and per-task metrics are available.

## 8. Acceptance gates

**Gate A — Schema and semantics**
- AST parse/serialization round-trip.
- Rational normalization and arithmetic properties.
- State/action schema validation.
- Correct edge-case classification.
- Canonicalization preserves semantics.

**Gate B — Executor and verifier**
- All action preconditions and successors tested.
- Independent checker rejects invalid transitions.
- Verifier correctness path does not call reference solver/teacher policy.
- Corrupted traces and invalid intermediate steps are rejected.

**Gate C — Invariance**
- Symbol/atom renaming preserves semantics.
- Reordering preserves semantics where specified.
- Opaque-ID reassignment does not change semantic action validity/choice.
- Candidate features and target masks are permutation-consistent.

**Gate D — Dataset integrity**
- Deterministic regeneration reproduces manifests/hashes.
- No prohibited semantic/structural overlap across splits.
- No answer/future-trace leakage into model-visible features.
- Split and difficulty counts are reported.

**Gate E — Baseline reproducibility**
- All baselines run on a fixed smoke manifest.
- Denominators, seeds, budgets and failure categories are reported.
- Parameter count and resource use are measured.

R2-00 passes only when Gates A–E pass. Compilation alone is not completion.

## 9. Reporting requirements

The R2-00 report includes commit SHA/toolchain versions, schema versions, exact task contracts, generator source/configuration/seed/PRNG, dataset sizes and uniqueness, difficulty distributions, split fingerprints, leakage audit, verifier independence audit, tests and false-accept/false-reject rates, baseline definitions and denominators, parameter count, compute, peak memory, runtime, hardware, failed tests, unresolved defects, and deviations.

No reasoning-capability claim may be made from infrastructure tests alone.

## 10. Exclusions

Not required for R2-00: predicate logic, full symbolic algebra/calculus, geometry, natural-language problem parsing, large transformer training, I3-style dynamic parameter growth, unbounded theorem proving/search, DAgger, or complex on-policy training.

## 11. Execution order

1. Freeze schemas and semantics.
2. Implement exact rational and propositional AST types.
3. Implement math and logic state/action executors.
4. Implement independent checkers with explicit dependency boundaries.
5. Implement deterministic generators and reference trace/label generation.
6. Add structural splits and leakage audit.
7. Add invariance/property tests.
8. Implement simple and learned baselines.
9. Run a fixed smoke manifest and produce the R2-00 report.
10. Review Gates A–E before authorizing R2-01.

## 12. Decision record and open choices

**Recommended first-slice choices:** exact rational arithmetic; one-variable linear equations; propositional logic; typed AST/state objects; explicit candidate actions and bounded traces; independent checkers; structural/compositional splits.

**Must be documented before coding:** implementation language and serialization format; exact proof calculus and assumption-scope representation; arbitrary-precision or bounded integer choice; generator sizes and difficulty ranges; whether the first learned baseline shares encoder parameters; hardware/resource ceiling.

Changes to task semantics, information boundaries, or acceptance gates require a documented revision before implementation.

**Milestone state:** Specification drafted. Implementation not yet authorized.  
**Next action:** review/freeze this contract, then issue a separate explicit R2-00 implementation task.
