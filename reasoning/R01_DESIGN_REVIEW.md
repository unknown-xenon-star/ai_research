# R01 Design Review — Risks, Corrections and Required Decisions

> **ARCHIVED — SUPERSEDED; DO NOT EXECUTE.** Retained as design history only. The completed [R01 Minimal Pilot specification](R01_MINIMAL_PILOT.md), completed task record, and implementation report are authoritative. Do not use this document to implement or schedule work.
> Report: https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md


**Status:** Completed design review; see the final contract and benchmark specification for frozen proposed semantics.
**Implementation status:** Not authorized; explicit research-lead approval remains required.
**Purpose:** Remove avoidable benchmark shortcuts and clarify what the first experiment can legitimately demonstrate.

## 1. Overall assessment

Linear equation balancing is a reasonable first controlled task because it has exact arithmetic, inspectable intermediate states, short traces and independent correctness checks. It is not, by itself, a strong test of general intelligence. It tests a narrow form of sequential symbolic control and compositional transfer.

The task is worth retaining only if its evaluation prevents superficial policies from passing.

## 2. Critical issues in the first draft

### 2.1 Action arguments and scaling are underspecified

The draft asks the policy to emit an arbitrary rational factor for `ScaleBothSides(factor)`. This adds a separate rational-generation problem and makes the action space unnecessarily awkward.

**Correction:** replace it with `ScaleBothSidesByReciprocal(term_id)`. Preconditions: the selected term is the only variable term in the entire equation, is on the left, and has a nonzero coefficient. The executor multiplies both sides by the exact reciprocal of that coefficient. This preserves exact equivalence and keeps the policy decision discrete: select the term and operation.

The model is still responsible for choosing when normalization is appropriate. The executor only performs the requested primitive.

### 2.2 The generator must not encode the answer through a construction convention

If the generator samples a solution first and constructs constants around it in a predictable way, the model may infer the root from generator artifacts.

**Correction:** sample equation coefficients and constants independently from documented distributions, then calculate the unique root with the independent oracle:

`A = sum(left variable coefficients) - sum(right variable coefficients)`
`B = sum(right constants) - sum(left constants)`
`x = B / A`

Reject cases where `A = 0`, the root exceeds configured bounds, or numeric constraints fail. Randomize term order and IDs after generation. The oracle-derived root is label data only and never appears in the policy input.

This does not eliminate all distributional shortcuts. Run a shortcut baseline that sees simple aggregate features and report its performance.

### 2.3 Permutation invariance is not optional

The mathematical meaning of an equation does not depend on the order of its terms or their arbitrary IDs. A model that succeeds only on a fixed serialization has not learned a robust equation policy.

**Correction:** randomize term order and opaque IDs independently on every generated presentation. Include equivalent permutations of the same equation during training and test. Test invariance by evaluating multiple permutations of each frozen test equation.

Do not let IDs encode coefficient magnitude, insertion order, generator order or trace position. When a transition creates a new term, assign a fresh opaque ID independent of semantic value.

Compare at least one permutation-aware set/state encoder with a simple order-sensitive baseline. The architecture comparison should report the gap between canonical and permuted presentations.

### 2.4 A single teacher trace is an arbitrary target

Many valid action sequences solve the same equation. Exact imitation of one chosen trace can punish correct alternatives.

**Correction:** store multiple independently verified traces where practical. At each state, derive or store the set of valid next actions that belong to at least one successful trace. Train action selection against this valid-action set, or use a documented set-valued loss. Evaluate complete rollouts by verifier-accepted transitions and terminal correctness, not exact trace match.

Do not label every locally legal action as a successful action: some legal moves can lead to inefficient or dead-end trajectories under the step budget.

### 2.5 Legal-action masking changes the learning question

A legal-action mask can prevent malformed operations, but it can also hide a portion of action selection from the model.

**Correction:** report two modes:
- **Unmasked:** model emits action and arguments; invalid actions count as failures.
- **Legality-masked:** environment supplies only actions satisfying local preconditions; model chooses among them.

The unmasked mode measures operation validity plus strategy. The masked mode isolates strategy under a trusted interface. Do not report only masked results.

The mask must not encode whether an action is on a shortest or successful path.

### 2.6 The first task is narrow and may be solved by a hand-written policy

This is useful as a control, not a reason to reject the task. A deterministic balancing policy is expected to solve it.

**Correction:** state the claim precisely: the experiment asks whether a learned policy can acquire a reusable transformation strategy and transfer across the specified held-out structures. The symbolic solver is a reference upper bound, not evidence of neural reasoning.

If the heuristic solves every test case with a short rule, this task may be too easy to distinguish architectures. That outcome should trigger a task redesign rather than a claim of success.

## 3. Corrected action contract

Use the following minimal actions:

1. `CombinePair(side, id_a, id_b)`: combine two same-kind terms on the same side using exact addition; remove a zero result.
2. `MoveTerm(id)`: move one term to the opposite side and negate its coefficient.
3. `ScaleBothSidesByReciprocal(id)`: scale both sides by the reciprocal of the selected nonzero variable coefficient, subject to the precondition that the selected variable is the only variable term remaining on its side.
4. `Stop`: valid only when the canonical goal is satisfied.

The state transition implementation must reject any action whose preconditions are false. The verifier independently checks each transition.

The final R01 contract fixes the `ScaleBothSidesByReciprocal` precondition: exactly one variable term remains in the entire equation, it is on the left, and its coefficient is nonzero. Scaling by its reciprocal yields coefficient +1.

## 4. Stronger generator specification

A recommended generation procedure:

1. Sample a configured number of variable and constant terms for each side.
2. Sample nonzero exact rational coefficients independently from frozen distributions.
3. Calculate `A` and `B` from the resulting equation.
4. Reject if `A = 0`, if the exact root is outside configured bounds, or if any coefficient/denominator limit is violated.
5. Reject degenerate or duplicate canonical equations.
6. Assign opaque term IDs and randomize term order independently.
7. Compute the final root again using an independent oracle implementation and direct substitution.

Document rejection rates. High rejection rates can distort the intended distribution and must be monitored.

To reduce trivial construction leakage, sample term counts, coefficient signs and magnitudes independently within the split's declared configuration. Do not use a single fixed pattern for placing the solution-bearing constant.

## 5. Evaluation additions

Add these mandatory checks:

- **Permutation consistency:** same equation under different term orders and opaque IDs.
- **Semantic equivalence:** equivalent equations with different term decompositions.
- **Action legality:** report unmasked invalid-action rate.
- **Trace validity:** every transition and the final answer must pass independent verification.
- **Shortcut comparison:** coefficient aggregate/statistics baseline and hand-written balancing policy.
- **Budget sensitivity:** report success against a fixed maximum number of actions; do not let test-time search silently increase.
- **Paired evaluation:** compare models on exactly the same frozen equations and permutations.

Primary success should be the fraction of test problems solved with a fully valid trace under the fixed action budget. Report both masked and unmasked results.

## 6. Model architecture recommendation

Do not start with a Transformer or a large recurrent network.

The first meaningful architecture comparison should be:
- an order-sensitive MLP baseline over a fixed serialization;
- a permutation-aware set encoder over typed terms, with side/kind embeddings and pooled state representation;
- optionally, a recurrent controller over the same state encoder if multi-step history proves necessary.

Use identical task data and comparable tuning budgets. Do not add external memory initially: the full symbolic state is already observable at each step. Add history or memory only if a specific partially observable or long-range dependency is introduced and justified.

The policy should predict an operation class and its typed arguments. Keep executor semantics outside neural layers.

## 7. What this experiment can and cannot establish

If successful, it can support a limited claim:

> The tested learned controller acquired a policy for exact linear-equation transformations and transferred to the specified held-out term structures, coefficients, decompositions and permutations under the frozen evaluation protocol.

It cannot establish:
- general mathematical intelligence;
- natural-language mathematical understanding;
- proof discovery;
- transfer to unrelated domains;
- autonomous self-correction unless recovery is explicitly included and tested;
- superiority of neural-symbolic systems in general.

## 8. Required decisions before R01 approval

The user/research lead must approve the concrete decisions recorded in `R01_BENCHMARK_SPEC.md`, including:
1. equation representation and zero canonicalization;
2. exact rational bounds and split-specific coefficient distributions;
3. term-count ranges, decomposition identity and frozen split sizes;
4. scale-action precondition and canonical orientation;
5. multiple-trace / valid-action supervision format;
6. masked and unmasked evaluation;
7. fixed maximum action budget and reference-trace bound;
8. minimum number of training seeds and compute budget.

Until these are settled, R01 remains a design draft. No Sarvam implementation request should be issued.
