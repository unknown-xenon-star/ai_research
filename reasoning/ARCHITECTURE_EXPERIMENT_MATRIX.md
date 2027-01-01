# Architecture and Training Experiment Matrix

**Status:** G0 preregistration framework. No architecture winner is assumed.

## 1. Comparison discipline

Change one major factor at a time. Keep task semantics, frozen instances, splits, verifier versions and tuning budgets matched. Every result records model size, training examples/trajectories, updates, seeds, wall time, peak memory, inference latency, environment calls, verifier calls and search expansions.

## 2. Architecture matrix

| ID | Encoder | Controller | Memory | Question |
|---|---|---|---|---|
| A0 | statistical/handcrafted | linear/MLP | none | shortcut baseline |
| A1 | domain-native | feed-forward policy | none | minimal learned baseline |
| A2 | same as A1 | shared recurrent cell | hidden state | iterative-control hypothesis |
| A3 | same as A1 | recurrent self-attention | hidden state | global interaction + refinement |
| A4 | set/graph/tree-native | feed-forward or recurrent | none | structural inductive bias |
| A5 | same as A2 | recurrent controller | stack/agenda | nested dependency hypothesis |
| A6 | same as A2 | hierarchical options | agenda | temporally extended action hypothesis |
| A7 | best no-search model | bounded search-assisted | search tree | value of explicit planning |
| A8 | domain-specific encoder/controller | specialist | matched | specialist reference |
| A9 | shared encoder/controller across domains | shared | matched | transfer and negative-transfer test |

A1/A2/A3 should share encoder capacity and comparable tuning budgets. A4 isolates representation; A5 isolates memory; A7 isolates search. Do not bundle them.

## 3. Training matrix

| ID | Supervision | Rollout | Question |
|---|---|---|---|
| T0 | verified trace actions | teacher forced | Can the policy learn state-conditioned local control? |
| T1 | multiple traces / valid-action sets | teacher forced | Does set-valued supervision avoid arbitrary trace bias? |
| T2 | terminal outcome only | sampled/on-policy | Can it learn without trace imitation? |
| T3 | T0/T1 initialisation + own rollouts | mixed | Does on-policy correction reduce covariate shift? |
| T4 | T3 + typed verifier feedback | mixed | Does feedback improve validity and recovery? |
| T5 | T4 + bounded search | search-assisted | Does search add value per total compute? |
| T6 | joint/staged multi-domain training | mixed | Does sharing transfer or cause interference? |

Start with supervised baselines and reliable verification, not large-scale RL. Outcome-only training needs explicit exploration and sample budgets.

## 4. Hypothesis matrix

| Hypothesis | Comparison | Primary metric | Falsification |
|---|---|---|---|
| Shared controller transfers | A9 vs A8 and target specialist | target OOD success | no gain/preservation or serious source regressions |
| Recurrence helps horizon | A2 vs A1 | depth-OOD verified success | no meaningful long-horizon gain at matched compute |
| Native structure matters | A4 vs flattened baseline | structural/permutation OOD | no robust benefit |
| Memory helps nested tasks | A5 vs A2 | recursive/dependency OOD | no targeted gain at matched compute |
| Recovery supervision helps | T3/T4 vs T0/T1 | recovery success, loop rate | no recovery gain or verifier exploitation |
| Process supervision helps | T0/T1 vs T2 | valid full-trace success | outcome-only dominates at matched resources |
| Search adds value | A7/T5 vs best no-search | success/total-compute curve | gains vanish after counting search and verifier |
| Schedule matters | joint vs staged/interleaved | per-domain transfer | no robust schedule advantage |
| Adaptive halting helps | fixed depth vs learned halt | quality-compute frontier | cost reduction sacrifices correctness/calibration |

Set the smallest practically meaningful effect and statistical procedure before test evaluation.

## 5. Evaluation axes

| Axis | Construction | Capability |
|---|---|---|
| IID held-out | disjoint instances, same generator family | basic competence |
| Structural OOD | unseen tree/graph/constraint/proof motifs | structure transfer |
| Depth/horizon OOD | longer dependency/action chains | iterative control |
| Compositional OOD | familiar operations in unseen combinations | systematic recombination |
| Magnitude/size OOD | larger values/entities/arrays | numerical/size extrapolation |
| Permutation/renaming | semantics-preserving reorder/rename | invariance |
| Distractor robustness | irrelevant objects/constraints | relevance selection |
| Recovery | invalid action, dead end, changed constraint | monitoring and revision |
| Cross-domain zero-shot | new adapter, no target examples | shared transfer |
| Cross-domain few-shot | fixed support/adaptation budget | rapid adaptation |
| Calibration | ambiguous, unsolvable or incomplete tasks | uncertainty/abstention |
| Efficiency | success against compute and operation counts | resource-aware competence |

Do not combine these into one headline score. Larger graphs do not prove compositionality; magnitude extrapolation does not prove reasoning transfer.

## 6. Recovery protocol

Create paired clean and perturbed tasks: injected invalid proposal, locally valid but poor action, dead-end branch, changed constraint/resource, and unreachable/unsatisfiable goal.

Compare no-recovery policy, failure-feedback training, explicit revise/backtrack controller and bounded search. Score verified success, invalid actions, loops/repeated states, recovery steps, unnecessary backtracks, false success, compute and verifier calls. The environment must not reveal the corrective action.

## 7. Cross-domain protocol

For each source-target pair, compare:
- source-trained policy evaluated zero-shot on target adapter;
- joint source+target training;
- target specialist with matched budget;
- few-shot target adaptation with fixed K and update budget;
- heuristic and exact solver references.

Publish a transfer matrix and per-domain regressions. If action schemas differ, use domain-conditioned heads or adapter-specific output mapping; identical operation names do not imply identical semantics.

## 8. Data integrity

Require multiple valid traces or set-valued targets; no future actions in observations; independent trace replay; duplicate/isomorphism checks; frozen manifests; no test tuning; rejection statistics; policy-visible/oracle-only schema audit; corrupted-trace tests before training; all search/executor/verifier calls counted.

## 9. Statistics

- At least five independent seeds for confirmatory comparisons, unless a compute-limited pilot is followed by a confirmatory run.
- Same frozen test instances for all compared models.
- Validation-only checkpoint selection and tuning.
- Report every seed, paired results and uncertainty.
- Prefer hierarchical paired bootstrap or mixed-effects analysis for seed and instance variability.
- Correct for multiple comparisons or label exploratory tests.
- Publish failed runs and protocol deviations.
- Freeze tests and evaluation code before training.

## 10. Resource accounting and gates

Count model compute, controller decisions, environment transitions, verifier calls/cost, search expansions, memory, latency and training experience. Report success-vs-total-compute curves.

Select architecture only after at least two valid domains and matched specialist baselines. Add memory only for a measured memory-specific failure. Add search only with fixed budgets. Scale only after reliable training fit and reproducible validation gains. No broad reasoning claim until structural, compositional, horizon, recovery and transfer results are reproducible.
