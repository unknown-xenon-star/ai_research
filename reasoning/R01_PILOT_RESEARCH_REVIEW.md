# R01 Minimal Pilot — Focused Research Review

**Date:** 2027-01-01  
**Purpose:** Check whether the reduced pilot is methodologically defensible and close ambiguities before its first run.  
**Decision:** Retain the small pilot. Use it as a controlled sequential-action and one-point structural-extrapolation experiment, not as evidence of general reasoning.

## 1. Relevant research

### Permutation structure

- Zaheer et al., *Deep Sets* (NeurIPS 2017): develops permutation-invariant functions for set inputs and discusses permutation-equivariant mappings. https://proceedings.neurips.cc/paper/2017/hash/f22e4747da1aa27e363d86d40ff442fe-Abstract.html
- Lee et al., *Set Transformer* (ICML 2019): uses attention-based set encoders/decoders for permutation-invariant tasks. https://proceedings.mlr.press/v97/lee19d.html

Implication: an order-sensitive MLP and a permutation-aware set model are a meaningful controlled comparison. For this tiny pilot, a simple Deep-Sets-style encoder is sufficient; a Set Transformer is not required. The action pointer must be equivariant: IDs identify terms for execution but must never become numeric embeddings or semantic features.

### Neural algorithmic reasoning and generalisation

- Ibarz et al., *A Generalist Neural Algorithmic Learner* (LoG 2022): reports that a shared processor can incorporate capabilities learned by specialist models across algorithmic tasks, while emphasizing the importance of effective single-task learning first. https://proceedings.mlr.press/v198/ibarz22a.html
- Aggarwal, Jayalath and Jürß, *Rethinking Test Generalisation in Neural Algorithmic Reasoning* (LoG 2025 extended abstract): finds that conclusions based on one selected test size can misrepresent generalisation across a range of sizes; proposes evaluating score over a size distribution. https://openreview.net/pdf?id=mX0tP6kivu

Implication: do not begin multi-domain training before a single-domain task is understood. Also, the pilot's test size of exactly three terms per bucket is one extrapolation point, not a generalisation curve. Its conclusions must remain narrow.

## 2. Research findings on the pilot

### What is sound

1. The environment exposes atomic transformations rather than a hidden algebra solver.
2. The independent verifier is separate from the production executor.
3. Root and aggregate labels are excluded from policy observations.
4. Test equations are structurally larger than train/validation equations.
5. Term permutations and opaque-ID reassignment directly test whether the model learned order/ID shortcuts.
6. The handwritten policy is an essential difficulty control. If it saturates the benchmark, that is a meaningful negative result about task discrimination.

### What needed clarification

The pilot specification was amended to resolve these points:

- Corrected the malformed canonical goal notation to `x = c`.
- Specified all four term-count buckets and their sampling distributions.
- Removed an undefined root safety-bound reference. With the bounded integer inputs, use exact checked arithmetic; reject overflow rather than rounding.
- Required rejection-rate and raw/post-rejection distribution reporting because conditioning on nonzero net variable coefficient and split disjointness changes the sampled distribution.
- Specified a deterministic reference strategy and derived a conservative maximum of 14 actions for test cases; retained a 24-action rollout budget for slack.
- Defined the learned-policy interface as scoring mechanically enumerated typed candidate actions. Candidate generation may use only the current state and public action schema, never oracle success information.
- Defined the set model as a small shared per-term encoder with side/kind pooling and candidate scoring. No Transformer is needed.
- Replaced ambiguous “valid-action supervision” with one deterministic canonical teacher trace, accepting semantically equivalent pointer choices for interchangeable terms.
- Required teacher-action accuracy to be reported separately from closed-loop rollout success.

## 3. Remaining limitations (accepted for this pilot)

- A single OOD size cannot establish a scaling law. Do not add more sizes now; record the limitation and run the pilot.
- The task has a strong hand-coded solution. The experiment tests whether a small neural policy can learn and transfer a sequence policy, not whether algebra itself requires learning.
- A single canonical teacher trace introduces a teacher-policy bias. This is acceptable for the first compact pilot if trace imitation and independent rollout success are reported separately.
- The aggregate-identity split may create nontrivial rejection bias. The required audit must make that visible. If the requested sizes cannot be generated under the documented attempt limit, stop and report rather than silently weakening disjointness.
- Four presentations per equation are correlated variants. The primary metric correctly treats them as one equation and requires all four to succeed.

## 4. Interpretation rules

- **Handwritten policy near 100%, neural policy weak:** benchmark is too easy for the heuristic to distinguish learned reasoning; do not claim neural reasoning.
- **Neural train fit high, test weak:** evidence of failure to extrapolate from 1–2 to 3 terms, not evidence that all neural approaches fail.
- **Neural test high, all four variants high:** evidence of successful transfer on this specific bounded transformation task only.
- **MLP and set model similar:** no evidence that permutation-aware architecture adds value at this scale.
- **Set model stronger under permutations:** evidence that respecting set structure helps this representation/task; not proof of a general architectural advantage.

## 5. Current decision

Proceed with the minimal pilot exactly as specified in `R01_MINIMAL_PILOT.md` and `R01_MINIMAL_PILOT_TASK.md`. Do not add domains, more architectures, broader curriculum or new benchmark splits before the first report. The next decision should be based on the frozen run's evidence, not further speculative design.
