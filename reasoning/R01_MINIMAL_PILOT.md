# R01 Minimal Pilot — Linear Equation Transformation

**Status:** Minimal pilot specification. This replaces the oversized R01 benchmark as the next experiment. It is intentionally small and is not a claim about general reasoning.

## Question

Can a small learned policy produce valid sequences of elementary equation transformations on equations with more terms than it saw during training, while remaining invariant to term order and opaque IDs?

## Scope

One domain only: one-variable linear equations represented as term multisets on the two sides of an equality.

No multi-domain controller, language input, rational extrapolation, sign holdouts, semantic-decomposition transfer, recurrence, search, GPU work, or large-scale training in this pilot.

## State and actions

A state contains left and right lists of terms. Each term has:
- opaque ID;
- kind: variable or constant;
- integer coefficient.

The equation denotes the sum of its terms on each side. Zero-valued terms are not stored.

Actions:
1. `CombinePair(side, id_a, id_b)`: combine two same-kind terms on the same side; remove the pair if the sum is zero.
2. `MoveTerm(id)`: move one term to the opposite side and negate its coefficient.
3. `ScaleBothSidesByReciprocal(id)`: allowed only when the selected term is the sole variable term and is on the left; multiply every coefficient by its reciprocal. For this pilot, use exact rational arithmetic internally.
4. `Stop`: allowed only at canonical `x = c), including `x = 0` as an empty right side.

Every action is one atomic transition. No bulk simplification or hidden solver is available to the policy.

## Data

Use a deterministic, small dataset:
- Train: 5,000 unique equations.
- Validation: 500 unique equations.
- Test: 500 unique equations.
- Train/validation: 1–2 variable terms and 1–2 constant terms on each side.
- Test: exactly 3 variable terms and 3 constant terms on each side.
- Coefficients: nonzero integers sampled uniformly from [-5,-1] ∪ [1,5].
- Reject equations with net variable coefficient zero.
- Keep exact equation aggregates disjoint between train, validation and test. Aggregate identity is (left-variable sum, right-variable sum, left-constant sum, right-constant sum).
- Do not reject based on the solved root except when exact arithmetic or the declared safety bounds are exceeded. Record every rejection reason.
- Generate 4 deterministic test presentations per equation by independently shuffling term order and reassigning opaque IDs. These are variants, not independent equations.

Use a fixed, documented PRNG and seed. Save manifests, counts, rejection rates and SHA-256 digests. The dataset generator must fail if split identities overlap.

## Oracle and trace verification

Implement:
- exact rational arithmetic;
- a deterministic reference solver using only the public primitive actions;
- an independent verifier that replays each action without calling the production transition executor;
- direct substitution of the solved root into the original equation;
- corruption tests for unknown IDs, wrong-side IDs, mismatched term kinds, illegal scaling, premature Stop, altered post-state and invalid arithmetic.

Every generated reference trace must reach the canonical goal and fit within a 24-action budget. If a sample cannot meet this, reject it with a recorded reason.

## Models and baselines

Run only:
1. deterministic reference solver (correctness/trace upper bound, not a learned result);
2. handwritten balancing policy;
3. random legal-action policy;
4. small order-sensitive MLP policy;
5. small permutation-aware set encoder policy.

Use the same frozen data and action budget. Start with teacher-forced valid-action supervision. Report training fit before interpreting test performance. No test tuning.

## Metrics

Primary: percentage of unique test equations solved with a fully valid trace within 24 actions, requiring all four presentations to succeed.

Also report:
- per-presentation success;
- valid/invalid action rate;
- premature Stop rate;
- training and validation success;
- action count;
- results per training seed (at least 3);
- permutation consistency;
- handwritten-policy success.

A correct final root reached through an invalid transition is not a success.

## Interpretation

This is a pilot of sequential equation control and structural generalization only. It cannot establish general mathematical reasoning.

If the handwritten policy solves essentially all test cases, report that result plainly: the task is a useful infrastructure/competence check but too easy to discriminate learned reasoning. Do not inflate the claim or add complexity mid-run.

If the learned policy fails, first classify errors (action selection, state encoding, stopping, numerical handling, permutation sensitivity). Do not expand the benchmark until this pilot is reproducible.

## Completion gate

The pilot is ready to run when:
1. generator and manifests reproduce from the frozen seed;
2. split identities are disjoint;
3. oracle and independent verifier pass hand cases and corruption tests;
4. all reference traces verify within budget;
5. deterministic and handwritten baselines run;
6. model-visible data excludes roots, aggregate sums, oracle outputs and future actions.

The first run should be CPU-capable. GPU optimization is not a prerequisite.

## Explicit non-goals

Do not implement a general reasoning framework, second domain, large dataset, advanced curriculum, broad architecture search, or neural training infrastructure. Do not modify historical MicroMind/K2 work. Do not use the old Cycle 010 instructions.

