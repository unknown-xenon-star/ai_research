# R01 Minimal Pilot — Linear Equation Transformation

**Status:** FROZEN SPECIFICATION — the R01 Minimal Pilot run was completed on 2027-01-01. This replaced the oversized R01 benchmark. It is intentionally small and is not a claim about general reasoning.
**Run report:** [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md). This specification records the completed experiment; it is not a new execution task.

## 1. Question and claim boundary

Can a small learned policy produce valid sequences of elementary equation transformations on equations with more terms than it saw during training, while handling term-order and opaque-ID changes?

The sole structural extrapolation point is three terms per side and kind. A result supports only this bounded pilot claim; it does not establish a general scaling law or general mathematical reasoning.

## 2. Scope

One domain only: one-variable linear equations represented as term multisets on the two sides of an equality.

No multi-domain controller, language input, rational coefficient extrapolation, sign holdouts, semantic-decomposition transfer, recurrence, search, GPU work, or large-scale training.

## 3. State and actions

A state contains left and right lists of terms. Each term has:
- opaque ID used only as an action pointer;
- kind: variable or constant;
- nonzero integer coefficient.

The equation denotes the sum of its terms on each side. Zero-valued terms are never stored. IDs must not be embedded as numeric/model features.

Actions:
1. `CombinePair(side, id_a, id_b)`: combine two distinct same-kind terms on the same side; remove both if their sum is zero; otherwise replace them with one term with a fresh opaque ID.
2. `MoveTerm(id)`: move one term to the opposite side and negate its coefficient.
3. `ScaleBothSidesByReciprocal(id)`: allowed only when the selected term is the sole variable term and is on the left; multiply every coefficient by its reciprocal.
4. `Stop`: allowed only at canonical `x = c`; `x = 0` is represented by an empty right side.

Every action is one atomic transition. No bulk simplification or hidden solver is available to the policy. Use exact rational arithmetic internally; checked 64-bit integer numerators/denominators are sufficient for this bounded integer-input pilot. Reject arithmetic overflow rather than rounding.

## 4. Data generation

Frozen dataset sizes:
- Train: 5,000 unique equations.
- Validation: 500 unique equations.
- Test: 500 unique equations.

Term counts:
- Train and validation: independently sample each of the four buckets (left-variable, right-variable, left-constant, right-constant) uniformly from {1,2}.
- Test: exactly 3 terms in each of the four buckets.

Coefficients:
- Independently sample each input coefficient uniformly from {-5,-4,-3,-2,-1,1,2,3,4,5}.
- Do not sample the root first.
- Reject if net variable coefficient A = sum(left variable) - sum(right variable) is zero.
- Do not reject based on root magnitude. The stated input bounds imply small exact rational intermediates; record overflow or any other rejection if encountered.

Split isolation:
- Aggregate identity is the tuple (left-variable sum, right-variable sum, left-constant sum, right-constant sum).
- Keep identities disjoint across train, validation and test. The generator must assert disjointness and fail if it cannot fill the requested split sizes under a documented maximum-attempt limit.
- Rejection conditioning changes the sampled distribution. Report raw proposal counts, each rejection reason, acceptance rates, and coefficient/aggregate histograms before and after rejection. Do not hide or silently rebalance this effect.

Reproducibility:
- Use a documented deterministic PRNG algorithm, fixed seed, pinned implementation/version and fixed draw order.
- Canonicalize each equation before hashing. Store split manifests and SHA-256 digests.
- Generate four deterministic test presentations per equation by independently shuffling term order and reassigning opaque IDs. These are variants, not independent equations.

## 5. Oracle, reference solver and verification

Implement:
- exact rational arithmetic;
- a deterministic reference solver using only the public primitive actions;
- an independently implemented verifier that replays each action without calling the production transition executor;
- direct substitution of the exact solved root into the original equation;
- corruption tests for unknown IDs, wrong-side IDs, mismatched term kinds, illegal scaling, premature Stop, altered post-state and invalid arithmetic.

The canonical reference strategy combines same-kind terms within each side, moves the right variable aggregate to the left, combines variable aggregates, moves the left constant aggregate to the right, combines constants, scales by the reciprocal of the remaining variable coefficient, then Stops. Omit moves/combinations when their preconditions do not apply.

For the maximum test size, V = 6 variable terms and C = 6 constants. The conservative bound V + C + 2 is 14 actions. Use a fixed 24-action rollout budget to leave slack for valid alternative traces. Every reference trace must independently verify and fit within budget; otherwise fail generation and report the reason.

## 6. Model interface and baselines

All learned policies receive only:
- current term state (side, kind, coefficient);
- goal type (canonical isolated equation);
- remaining action budget.

They must not receive root, aggregate sums, oracle values, reference-trace position, future actions or hidden generator variables.

For each state, construct a mechanically enumerated candidate-action list from current IDs and the public action schema. Candidate construction must not use the oracle or determine whether an action leads to a solution. The policy scores candidates; the environment validates and applies the selected proposal. IDs are pointers only and are not model features. Keep invalid proposals in rollout traces.

Compare:
1. deterministic reference solver (correctness/trace upper bound, not a learned result);
2. handwritten balancing policy;
3. random legal-action policy;
4. small order-sensitive MLP policy over a fixed padded serialization;
5. small permutation-aware set encoder policy.

The MLP and set model must score the same typed candidate-action interface. The set model should encode terms with shared per-term layers, pool context separately by side and kind, and score each candidate from its action type and referenced term/pair features plus pooled context. Its output must be equivariant to term permutation and ID reassignment. Do not feed numeric ID values to either model.

Use teacher-forced supervision from one deterministic canonical reference trace per training equation. If multiple terms are semantically interchangeable, treat their equivalent pointer choices as equivalent targets. Report teacher-action accuracy separately from rollout success. Do not label all locally legal actions as successful targets.

Use at least 3 independent training seeds, identical frozen data, equal tuning budgets and no test tuning. Start with small models and CPU-capable training.

## 7. Metrics

Primary: percentage of unique test equations solved with a fully valid trace within 24 actions, requiring all four presentations to succeed.

Also report:
- per-presentation and per-equation success;
- teacher-action accuracy;
- valid/invalid action rate and invalid-action categories;
- premature Stop rate;
- train and validation rollout success;
- action count;
- results per training seed;
- permutation consistency;
- handwritten-policy success.

A correct final root reached through an invalid transition is not a success. Four presentations count as one equation for the primary metric.

## 8. Interpretation and stop rule

This is a pilot of sequential equation control and one structural extrapolation point only.

If the handwritten policy solves essentially all test cases, report that plainly: the task is a useful infrastructure/competence check but too easy to discriminate learned reasoning. Do not inflate the claim or add complexity after seeing results.

If the learned policy fails, classify errors (action selection, state encoding, stopping, numerical handling, permutation sensitivity) before proposing changes. Do not expand the benchmark until this pilot is reproducible.

## 9. Completion gate

The pilot is ready to run when:
1. generator and manifests reproduce from the frozen seed;
2. split identities are disjoint;
3. raw/post-rejection distribution audits are reported;
4. oracle and independent verifier pass hand cases and corruption tests;
5. all reference traces independently verify and fit within budget;
6. deterministic and handwritten baselines run;
7. model-visible data excludes roots, aggregate sums, oracle outputs and future actions.

## 10. Explicit non-goals

Do not implement a general reasoning framework, second domain, large dataset, advanced curriculum, broad architecture search, or neural training infrastructure. Do not modify historical MicroMind/K2 work. Do not use the old Cycle 010 instructions.
