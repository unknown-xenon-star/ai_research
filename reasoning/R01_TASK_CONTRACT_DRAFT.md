# R01 Candidate Task Contract — Linear Equation Balancing

**Status:** Design candidate for review; not approved for implementation.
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
- optional provenance of prior actions, available only if the selected model variant uses trace history.

The goal is a canonical isolated equation equivalent to `x = p/q`:
- exactly one variable term with coefficient +1 on one side;
- exactly one constant term on the other side;
- no other terms.

The canonical orientation is variable on the left and constant on the right. A state satisfying the goal is terminal. The model must emit `Stop`; stopping earlier is incorrect.

## 4. Atomic action vocabulary

### 4.1 `CombinePair(side, id_a, id_b)`

Preconditions:
- both IDs exist on the same side;
- both terms have the same kind.

Effect:
- replace the pair with one term whose coefficient is the exact rational sum;
- if the sum is zero, remove both terms without inserting a zero term;
- assign the result a deterministic fresh ID under a documented ID policy.

This action combines only one pair. It does not aggregate an entire side in one hidden operation.

### 4.2 `MoveTerm(id)`

Preconditions: the ID exists on either side.

Effect:
- remove the term from its current side;
- insert it on the opposite side with the coefficient negated.

This is shorthand for adding the additive inverse of the term to both sides. The transition must preserve equation equivalence.

### 4.3 `ScaleBothSides(factor)`

Preconditions:
- factor is a nonzero exact rational;
- scaling all coefficients stays within declared numeric bounds.

Effect: multiply every term coefficient on both sides by the factor. This can normalize the final variable coefficient to +1. Zero scaling is forbidden.

### 4.4 `Stop`

Precondition: the canonical goal is satisfied. Effect: terminate successfully.

No general solver, search oracle or automatic simplifier is exposed as a model action. Exact rational arithmetic is provided only to execute the selected primitive.

## 5. Generator and independent oracle

Generate equations by sampling:
1. a nonzero net variable coefficient;
2. a rational solution within a configured range;
3. left/right variable-term coefficients;
4. left/right constant terms satisfying the equation at the sampled solution;
5. a partition of coefficients into individual terms, with configurable term counts and signs.

Reject instances that violate uniqueness, bounds or the configured difficulty profile. Do not silently repair a rejected sample.

Independent oracle:
- independently sum variable coefficients on each side;
- independently sum constants on each side;
- solve the resulting exact linear equation;
- reject zero net variable coefficient;
- verify the reported root by direct substitution into both original sides.

The oracle must not call the transition executor. The trace verifier must replay each action using a separate implementation or independently coded rules, then check equation equivalence and terminal root. Include hand-calculated cases and intentionally corrupted transitions.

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

Keep each axis as a separate test slice; do not collapse all OOD claims into one score.

| Split | Train | Validation | Test |
|---|---|---|---|
| Term-count composition | up to 2 variable and 2 constant terms per side | up to 3 of each | up to 4–5 of each |
| Coefficient magnitude | bounded small integers | intermediate range | larger unseen range |
| Sign structure | common mixed-sign patterns | less frequent patterns | held-out sign arrangements |
| Rational solutions | integer-heavy, bounded denominators | mixed integer/rational | denominator ranges held out |
| Serialization | randomized IDs and term order in all splits | same | same; test additional permutations |

Freeze exact ranges and generation counts before producing the primary test. Use disjoint seeds and content-digest manifests. Deduplicate canonical equations across splits, including side swaps and equivalent term permutations. Do not treat different serializations of the same equation as independent examples.

The term-count split is the primary compositional OOD test. Magnitude and denominator splits are separate numerical extrapolation tests.

## 8. Baselines and shortcut checks

Required:
1. deterministic algebraic solver (upper-bound/reference; not a learned result);
2. hand-written balancing policy;
3. random legal-action policy;
4. small feed-forward neural action policy;
5. recurrent policy only as a later comparison.

Also test:
- answer-only predictor;
- coefficient/statistics-only shortcut baseline;
- action policy with no trace supervision;
- executor-only control.

The deterministic solver must not be used at inference to select actions for the neural policy. It can generate teacher traces and verify final solutions. Report its compute separately.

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
- per-seed results and paired confidence intervals.

A correct answer reached through invalid transitions does not count as a valid reasoning success.

## 10. Initial model comparison

Do not begin with a large or complex architecture. First compare a simple feed-forward state-to-action policy with a recurrent policy under controlled parameter/compute budgets. Working memory is excluded initially because this task has explicit, bounded state and may not need a separate memory mechanism.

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
- compute/resource limits are agreed.

**No implementation or training is authorized by this draft.** The user must approve the task contract and the implementation scope separately.
