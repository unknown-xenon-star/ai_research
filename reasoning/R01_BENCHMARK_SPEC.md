# R01 Benchmark Specification — Concrete Proposal

**Status:** Proposed parameters for research-lead review; not approved for implementation.
**Depends on:** `R01_TASK_CONTRACT_DRAFT.md` and `R01_DESIGN_REVIEW.md`.
**Purpose:** Convert the task contract into a measurable, reproducible benchmark proposal. Values below are recommendations, not experimental findings.

## 1. Benchmark question

Can a compact learned policy acquire a sequence of exact equation transformations and transfer that policy to unseen equation structures, coefficient regimes and equivalent serializations?

The benchmark is deliberately narrow. It does not test natural-language parsing, proof discovery or general mathematical intelligence.

## 2. Representation decisions to freeze

### 2.1 Canonical zero

The existing draft says the terminal equation has exactly one constant term on the right. That is not valid when the solution is zero, because ordinary zero-valued terms are removed.

**Proposed correction:** canonical goal is:
- exactly one variable term, coefficient +1, on the left;
- no other variable terms;
- the right side contains either one nonzero constant term or no terms (the empty side denotes zero);
- the left contains no constants.

Thus `x = 0` is represented by one variable term on the left and an empty right side. Zero-valued ordinary terms remain forbidden. The task contract must be amended before implementation.

### 2.2 Term identity

IDs are opaque handles. They are regenerated for each presentation and after every combine operation. Models may use IDs only to point to terms; numeric ID embeddings or ordering must not carry semantic information. Test with several independent ID assignments for each frozen equation.

### 2.3 Rational arithmetic

Use reduced signed rationals, positive denominator, exact integer arithmetic. Proposed generation bounds:
- input coefficient numerator: integer in [-9, 9], excluding zero;
- input coefficient denominator: integer in [1, 5];
- reduce fractions before storage;
- absolute solved root: at most 20;
- solved-root denominator: at most 12 after reduction;
- exact intermediate arithmetic; reject samples that exceed the declared serialized numerator/denominator safety bound of 10,000.

These bounds are intentionally modest for a first experiment. A separate extrapolation split tests larger values; do not mix it into the primary structural OOD score.

### 2.4 Degenerate samples

Reject equations when:
- net variable coefficient A is zero;
- the root violates the root bounds;
- any input or intermediate rational violates numeric limits;
- the equation is a canonical duplicate of another split item.

Do not reject B=0; represent the root as zero using the empty-side convention above. Record rejection counts and rates by reason. Rejection rates are part of the dataset audit because conditioning on a nonzero A and bounded root can alter the sampled distribution.

## 3. Generator distributions

Sample each term's kind, side and coefficient independently under the selected count configuration. Do not sample a root first.

For each side, independently sample:
- variable-term count from the split's allowed range;
- constant-term count from the split's allowed range.

For the primary train, validation and structural-test distributions, sample numerator uniformly from nonzero integers in [-5,5] and denominator uniformly from [1,3], then reduce. For the magnitude slice, sample absolute numerator from [6,9] and denominator from [1,3]. For the denominator slice, sample numerator from nonzero integers in [-5,5] and denominator from [4,7]. The global input denominator limit is therefore 7. This makes the held-out numerical ranges explicit rather than merely changing random seeds. Report empirical histograms after reduction and rejection; if conditioning causes severe skew, redesign the sampler before freezing the test set.

Use a balanced sign-generation protocol: record coefficient-sign patterns and ensure the primary dataset does not accidentally consist mostly of one sign arrangement. Do not duplicate canonical equations to force balance.

## 4. Dataset sizes and split policy

Proposed unique canonical equation counts:

| Split | Unique equations | Role |
|---|---:|---|
| Train | 100,000 | Policy learning |
| Validation | 5,000 | Model selection and early stopping |
| Primary test | 10,000 | Frozen structural OOD evaluation |
| Secondary test: coefficient magnitude | 2,000 | Numerical extrapolation |
| Secondary test: denominator | 2,000 | Rational extrapolation |
| Secondary test: sign structure | 2,000 | Held-out sign-pattern evaluation |
| Secondary test: semantic decomposition | 2,000 | Equivalent equations with different term decompositions |

The primary test is never used for tuning. Define the **decomposition identity** as the tuple of four exact reduced aggregates `(sum L-variable, sum R-variable, sum L-constant, sum R-constant)`. Keep the primary, validation, magnitude, denominator and sign-pattern slices disjoint by this identity, not merely by serialized input. This identity preserves side placement and term-kind aggregates; it is stricter than matching only the final root. Publish generator seeds, split manifests and content digests.

### 4.1 Structural term-count split

Count ranges are per side and per kind.

| Split | Variable terms per side | Constant terms per side |
|---|---:|---:|
| Train | 1–2 | 1–2 |
| Validation | 1–2 | 1–2 |
| Primary test | 3–5 | 3–5 |

This deliberately creates a structural gap. Add a **diagnostic boundary-count slice** with 3 variable and 3 constant terms per side, kept separate from the primary OOD score and excluded from checkpoint selection. If the model cannot fit training or this diagnostic slice, do not interpret primary OOD failure as evidence about compositional transfer.

The generator must include asymmetric count configurations, not only cases with equal counts on both sides. Report performance by all four count dimensions. The primary test remains disjoint from training and validation by decomposition identity.

### 4.2 Secondary extrapolation splits

Keep each axis separate:

- **Magnitude:** input numerator magnitudes 6–9, outside the primary train/validation/structural-test support of 1–5.
- **Denominator:** reduced input denominators 4–7, outside the primary support of 1–3. The global input denominator limit is 7.
- **Sign structure:** hold out defined joint sign signatures. A signature is the positive/negative count pair in each of four buckets: left-variable, right-variable, left-constant and right-constant. Select and publish held-out signature classes before generation.
- **Semantic decomposition:** a dedicated representation-transfer slice. For each underlying four-aggregate decomposition identity, put one term decomposition in training and a distinct decomposition in this slice, with the same exact four aggregate values. This intentionally shares decomposition identity across this slice and training, so it is **not** counted as equation-level OOD and is reported separately. Keep all presentations of each decomposition identity within the same group for the primary and other OOD splits.

Do not call a split OOD unless the held-out property is formally specified and verified from the generated manifest.

## 5. Permutations and presentation variants

For each frozen test equation, generate 8 deterministic presentation variants:
- independently shuffled term order on each side;
- independently assigned opaque IDs;
- same mathematical equation and same canonical identity.

Report equation-level success: a problem is permutation-consistent only if all 8 variants are solved validly. Also report per-presentation success and the worst-case / mean success across variants. Do not count the 8 variants as 8 independent mathematical problems.

During training, randomize serialization and IDs online or pre-generate a fixed reproducible set. Ensure the model cannot memorize a stable mapping from IDs to actions.

## 6. Action budget

Let V be the total number of variable terms and C the total number of constant terms in the input equation.

A straightforward canonical strategy:
1. combines all terms of each kind within each side;
2. moves the right-side variable aggregate to the left, if nonzero;
3. combines the two variable aggregates, if both exist;
4. moves the left-side constant aggregate to the right, if nonzero;
5. combines the two constant aggregates, if both exist;
6. scales both sides by the reciprocal of the remaining variable coefficient;
7. emits Stop.

Worst-case action count:
- variable combines: at most V − 1;
- constant combines: at most C − 1;
- moves: at most 2;
- scale: 1;
- stop: 1.

Total conservative upper bound: **V + C + 2**. This assumes the environment exposes only the pairwise actions in the task contract and does not perform hidden bulk simplification. Zero aggregate groups can reduce the actual count.

**Proposed fixed budget:** 32 actions for the primary test, with no test-time search or budget extension. With at most 5 variable and 5 constant terms per side, V ≤ 10 and C ≤ 10, giving a conservative bound of 22 actions. Validate the bound with hand-derived edge cases and the independent reference solver. Record reference trace lengths and policy trace lengths. Reject or revise any generated sample whose valid reference trace exceeds 32 actions before freezing the benchmark.

## 7. Baselines

Run all baselines on the exact same frozen equations and presentation variants.

1. **Deterministic reference solver:** establishes solvability and trace-length upper bound; not a neural result.
2. **Hand-written balancing policy:** estimates how much of the task is captured by a simple fixed strategy.
3. **Random legal policy:** lower-bound control.
4. **Order-sensitive MLP policy:** first learned baseline.
5. **Permutation-aware set encoder + action head:** primary architecture comparison.
6. **Aggregate-statistics shortcut:** receives only global coefficient summaries, not term-level state, to detect answer or action leakage.
7. **Answer-only predictor:** predicts the root without producing a trace; diagnostic only.
8. **No-trace-supervision policy:** tests whether trace supervision contributes.

A recurrent policy is deferred until a concrete reason exists to believe current-state visibility is insufficient. Do not introduce a Transformer as the default.

## 8. Training protocol proposal

Initial protocol:
- 5 independent training seeds per learned architecture;
- identical train/validation/test manifests;
- same maximum hyperparameter-search budget per architecture;
- no test-set tuning;
- checkpoint selection by validation valid-trace success, with a fixed tie-breaker;
- report parameter count, training steps, wall time, peak memory and inference cost;
- report all seed results, mean, standard deviation and paired confidence intervals.

Start with teacher-forced action supervision over verified traces and a set-valued target for multiple valid next actions. Add on-policy rollouts only as a separately reported experiment. Do not combine a change in architecture, loss and data distribution in one comparison.

A proposed first compute ceiling is 3,000 optimizer updates per seed for each small baseline, with a maximum of 3 hyperparameter configurations per architecture. This is a starting budget, not an assertion that it is sufficient. If training fit is inadequate, diagnose before expanding the budget.

## 9. Metrics and reporting

### Primary metric
**Valid full-trace success:** percentage of unique test equations for which the policy produces a complete trace, every transition is independently verified, and the final canonical goal is reached within 32 actions.

Report this metric:
- unmasked;
- legality-masked;
- per seed;
- averaged over seeds;
- at equation level across all 8 permutations.

### Required secondary metrics
- valid action rate;
- invalid action rate;
- premature stop rate;
- final-goal success regardless of trace validity (diagnostic, not primary);
- action count and excess actions relative to reference trace;
- valid-next-action set accuracy;
- permutation consistency;
- performance by term-count tuple;
- performance by sign pattern, magnitude and denominator;
- training/validation/primary-test gap;
- inference latency and compute.

A correct final answer reached after an invalid transition is not a valid-trace success.

## 10. Leakage and integrity audit

Before training:
- verify split disjointness by the declared four-aggregate decomposition identity (except the explicitly separate semantic-decomposition transfer slice);
- verify no root, A, B, oracle aggregate or teacher future action is present in model input;
- verify term IDs are independent of semantic values and trace position;
- verify every stored teacher trace with the independent verifier;
- corrupt actions and state transitions to confirm verifier rejection;
- test that legal-action masks expose only local preconditions;
- compare the generator's empirical distributions before and after rejection;
- verify no test-derived normalization statistics or vocabulary are used in training.

Publish the audit output with the frozen manifest.

## 11. Decision gates

R01 can be approved only when the research lead explicitly accepts:
1. the zero canonicalization correction;
2. rational bounds and split-specific sampler;
3. term-count ranges and split sizes;
4. the 32-action budget and the V + C + 2 reference-trace bound;
5. the four-aggregate decomposition identity and semantic-transfer exception;
6. the 8-permutation evaluation protocol;
7. five-seed training and compute ceiling;
8. baseline list and primary metric;
9. independent oracle/verifier separation;
10. exact model-visible input schema.

If the hand-written policy solves every primary and secondary OOD test case, treat that as evidence the task may be too easy to distinguish learned reasoning mechanisms. Do not claim neural reasoning from matching the heuristic. Either retain it as a basic competency test or redesign the next task family.

**No implementation or training is authorized by this proposal.** After review, the task contract must be updated to match the approved decisions, then a separate implementation scope can be written.



R01 can be approved only when the research lead explicitly accepts:
1. the zero canonicalization correction;
2. rational bounds and sampler;
3. term-count ranges and split sizes;
4. the 32-action budget and its proof/validation;
5. 8-permutation evaluation protocol;
6. five-seed training and compute ceiling;
7. baseline list and primary metric;
8. independent oracle/verifier separation;
9. exact model-visible input schema.

If the hand-written policy solves every primary and secondary test case, treat that as evidence the task may be too easy to distinguish learned reasoning mechanisms. Do not claim neural reasoning from matching the heuristic. Either retain it as a basic competency test or redesign the next task family.

**No implementation or training is authorized by this proposal.** After review, the task contract must be updated to match the approved decisions, then a separate implementation scope can be written.
