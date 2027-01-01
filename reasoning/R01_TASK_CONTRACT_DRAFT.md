# R01 Candidate Task Contract — Linear Equation Balancing

> **ARCHIVED — SUPERSEDED; DO NOT EXECUTE.** This document is preserved for provenance only. The oversized R01/R02 design package was replaced by the completed R01 Minimal Pilot. Use the current reasoning index and archive register; do not schedule this document.
> Current status and report: https://github.com/unknown-xenon-star/ai_research/blob/main/reasoning/README.md and https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md


**Status:** R01 APPROVED for the scoped R02 implementation task. Neural implementation and training are not approved.
**Scope:** One narrow structured reasoning task. This is not the full programme's target capability.

## 1. Why this candidate

Start with one-variable linear equations represented as explicit collections of terms on the left and right of an equality. The task requires a sequence of dependent, validity-preserving transformations, has exact arithmetic, supports independent checking, and allows controlled increases in structural complexity.

This is preferable to beginning with free-form language parsing or a broad multi-domain benchmark: it isolates the reasoning controller from parsing and natural-language ambiguity. It is also more informative than plain arithmetic evaluation because the model must choose transformations and their order.

The task is intentionally limited. A success would show only that the tested system learned this equation-balancing task and the named held-out generalization axes—not general mathematical intelligence.

## 2. Problem schema

An equation is a pair of finite term multisets:

`L = {t_1, ..., t_m}, R = {u_1, ..., u_n}`

Each term has:
- a stable term ID;
- a kind: `Variable` or `Constant`;
- an exact rational coefficient.

A variable term with coefficient `a` denotes `a*x`. A constant term with coefficient `b` denotes `b`. The equation means the sum of left terms equals the sum of right terms.

Use reduced rational values with positive denominator. Reject malformed fractions and enforce explicit numerator/denominator bounds to prevent overflow. IDs are identity handles, not semantic features; randomize their assignment and test invariance to ID/order permutations.

The model receives only the current equation state and goal type. It must not receive the generated root, hidden coefficient aggregates, oracle calculations or teacher trace metadata.

## 3. State and goal

The state is:
- left term multiset;
- right term multiset;
- current step count;
- optional provenance of prior actions, available only in a separately identified history-enabled model variant.

The goal is a canonical isolated equation equivalent to `x = p/q`:
- exactly one variable term with coefficient +1 on the left;
- no other variable terms;
- either exactly one nonzero constant term on the right, or no constant terms (the empty right side denotes zero);
- no constant terms on the left.

Thus `x = 0` is represented by one variable term with coefficient +1 on the left and an empty right side. Zero-valued ordinary terms are never stored. The canonical orientation is variable on the left and constant on the right. A state satisfying the goal is terminal; the model must emit `Stop`. Stopping earlier is incorrect.

## 4. Atomic action vocabulary

### 4.1 `CombinePair(side, id_a, id_b)`

Preconditions:
- both IDs exist on the same side;
- both terms have the same kind.

Effect:
- replace the pair with one term whose coefficient is the exact rational sum;
- if the sum is zero, remove both terms without inserting a zero term;
- assign the result a fresh opaque ID independent of coefficient value, insertion order, generator order or trace position. Randomize IDs across equivalent presentations.

This action combines only one pair. It does not aggregate an entire side in one hidden operation.

### 4.2 `MoveTerm(id)`

Preconditions: the ID exists on either side.

Effect:
- remove the term from its current side;
- insert it on the opposite side with the coefficient negated.

This is shorthand for adding the additive inverse of the term to both sides. The transition must preserve equation equivalence.

### 4.3 `ScaleBothSidesByReciprocal(id)`

Preconditions:
- the selected ID identifies the only variable term in the equation;
- that variable term is on the left side;
- its coefficient is nonzero;
- scaling all coefficients stays within declared numeric bounds.

Effect: multiply every term coefficient on both sides by the exact reciprocal of the selected variable coefficient. The left variable coefficient becomes +1. The executor performs exact arithmetic, but the policy must choose when to normalize and which term to select. No arbitrary rational factor is predicted.

### 4.4 `Stop`

Precondition: the canonical goal is satisfied. Effect: terminate successfully.

No general solver, search oracle or automatic simplifier is exposed as a model action. Exact rational arithmetic is provided only to execute the selected primitive.

## 5. Generator and independent oracle

Generate equations by independently sampling:
1. term counts for variable and constant terms on each side;
2. nonzero exact rational coefficients for every term from the split-specific frozen distributions;
3. signs and magnitudes under the split's declared configuration.

Then calculate, using the independent oracle, the net variable coefficient and constant difference:

`A = sum(left variable coefficients) - sum(right variable coefficients)`

`B = sum(right constants) - sum(left constants)`

If `A != 0`, the unique root is `x = B/A`. Reject if `A = 0`, the root exceeds configured bounds, any coefficient/denominator limit is violated, or a duplicate decomposition identity is generated. Do not silently repair rejected samples. Do not reject `B = 0`; it produces the valid root zero.

Randomize opaque term IDs and term order after sampling. The root and aggregate values are oracle labels only; they must not appear in the model-visible input.

The independent oracle:
- independently sums variable coefficients on each side;
- independently sums constants;
- solves the exact equation;
- verifies the root by direct substitution into both original sides.

The oracle must not call the transition executor. The trace verifier must replay each action using a separate implementation or independently coded rules, then check equation equivalence and terminal root. Include hand-calculated cases and intentionally corrupted transitions.

The decomposition identity used for split isolation is the tuple of four exact reduced aggregates: left-variable, right-variable, left-constant and right-constant sums. The separately reported semantic-decomposition transfer slice may share this identity across training and test by design; it is not an equation-level OOD slice.

## 6. Trace generation and ambiguity

There are many valid transformation orders. A single canonical trace must not be treated as the only correct solution.

For each problem:
- generate at least one deterministic canonical trace;
- generate additional valid traces by varying pair-combination order and the choice/order of term transfers;
- verify every stored trace independently;
- evaluate model rollouts by transition validity and final goal satisfaction, not only exact imitation of one trace.

For supervised action loss, use the available valid next-action set where possible. If only one trace is stored, report that the training target is a selected teacher policy, not the unique correct reasoning path.

Trace steps include pre-state digest, typed action, post-state digest and verifier outcome.

## 7. Proposed split axes

The concrete split sizes, coefficient distributions, rational bounds, count ranges, permutation protocol, action budget and compute ceiling are specified in [R01_BENCHMARK_SPEC.md](R01_BENCHMARK_SPEC.md). The key separation rules are:

- **Primary compositional OOD:** train and validation have 1–2 variable and 1–2 constant terms per side; primary test has 3–5 of each per side.
- **Magnitude extrapolation:** primary data uses numerator magnitudes 1–5; the separate magnitude slice uses 6–9.
- **Denominator extrapolation:** primary data uses reduced denominators 1–3; the separate denominator slice uses 4–7.
- **Sign structure:** hold out predeclared joint sign signatures across left-variable, right-variable, left-constant and right-constant buckets.
- **Serialization:** randomize IDs and term order in every split; evaluate each frozen test equation under eight presentation variants.
- **Semantic decomposition:** separately pair a training decomposition with a different decomposition having the same four aggregate values. This is representation transfer, not equation-level OOD.

Deduplicate the primary, validation, magnitude, denominator and sign-pattern splits by the four-aggregate decomposition identity. Do not count multiple serializations as independent equations. Freeze seeds, manifests and content digests before training.

## 8. Baselines and shortcut checks

Required:
1. deterministic algebraic solver (upper-bound/reference; not a learned result);
2. hand-written balancing policy;
3. random legal-action policy;
4. small feed-forward neural action policy;
5. permutation-aware set/state encoder with a small action policy;
6. recurrent policy only as a later comparison, using the same state encoder.

Also test:
- answer-only predictor;
- coefficient/statistics-only shortcut baseline;
- action policy with no trace supervision;
- executor-only control.

The deterministic solver must not be used at inference to select actions for the neural policy. It can generate teacher traces and verify final solutions. Report its compute separately.

Also compare canonical serialization against randomized permutations. Report the permutation consistency gap. Evaluate both unmasked action prediction (invalid actions are failures) and legality-masked selection (the environment supplies only locally legal actions). A legality mask must not reveal whether an action leads to a solution or shortest path.

## 9. Metrics

Primary:
- percentage of held-out problems solved with a fully valid trace and correct terminal state.

Secondary:
- valid action rate;
- goal success ignoring trace validity (diagnostic only);
- step count and efficiency;
- invalid action rate;
- premature stop rate;
- action accuracy against the set of valid teacher actions;
- performance by term count, coefficient magnitude, sign pattern and denominator;
- permutation consistency and canonical-versus-permuted performance gap;
- masked and unmasked performance;
- per-seed results and paired confidence intervals.

A correct answer reached through invalid transitions does not count as a valid reasoning success.

## 10. Initial model comparison

Do not begin with a large or complex architecture. First compare an order-sensitive MLP over a fixed serialization with a permutation-aware set encoder over typed terms, under controlled parameter/compute budgets. A recurrent controller can follow as a later comparison if history is shown to matter. Working memory is excluded initially because the full symbolic state is observable at each step.

If a simple policy solves the training distribution and generalizes, recurrence has no presumed advantage. If it fails, classify errors before adding components.

## 11. Acceptance gates before implementation

The design is ready for implementation only after:
- the exact coefficient and term-count ranges are frozen;
- term identity and canonicalization rules are specified;
- the independent oracle and trace-verifier algorithms are written separately;
- multiple-valid-trace handling is agreed;
- primary and secondary split manifests are specified;
- baselines and shortcut checks are fixed;
- the model-visible input boundary is documented;
- permutation and opaque-ID randomization are specified;
- masked and unmasked evaluation modes and a fixed action budget are specified;
- compute/resource limits are agreed.

**R01 design approval:** accepted for R02 data, exact arithmetic, verifier, trace and deterministic-baseline foundations only. R02 is governed by [R02_IMPLEMENTATION_TASK.md](R02_IMPLEMENTATION_TASK.md). This does not authorize neural model implementation or training.
