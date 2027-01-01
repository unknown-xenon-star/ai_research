# Reasoning Architecture Proposal

**Status:** Supporting hypothesis and interface proposal. The governing strategic direction is [GENERAL_REASONING_ARCHITECTURE.md](GENERAL_REASONING_ARCHITECTURE.md); this document must be interpreted within that multi-domain programme.
**Decision rule:** Keep only components justified by ablations and measurable failure analysis.

## 1. Design objective

The system should learn to transform a structured problem state through a sequence of valid operations until it reaches a verified solution.

The primary learning target is not a free-form chain-of-thought string. It is a structured trajectory:

`(problem, state_0) -> (action_0, state_1) -> ... -> (action_{T-1}, state_T, answer)`

Each transition must be checkable. Natural-language explanation can be generated from the structured trace later; it is not the ground truth representation.

## 2. Proposed conceptual pipeline

```text
Problem
  |
  v
Parser / task adapter
  |
  v
Typed problem representation
  |
  v
State encoder ------------------------------+
  |                                         |
  v                                         |
Reasoning policy / controller               |
  |                                         |
  +--> choose operation / arguments         |
  |                                         |
  v                                         |
Transition executor <--- current state      |
  |                                         |
  v                                         |
New state --> trace recorder ---------------+
  |
  v
Verifier + terminal/halting decision
  |
  v
Answer + validated derivation
```

The controller is the learned component. The executor applies an action to the state under explicit semantics. The verifier checks validity and terminal correctness. The controller must still learn which operations to apply, in what order, and when the task is complete.

## 3. Typed interfaces

Keep the first version domain-neutral but small.

### Problem

A problem contains:
- `domain_id`: task family identifier;
- `entities`: typed symbols, constants, variables and objects;
- `relations`: typed relations or constraints;
- `initial_state`: the state from which reasoning begins;
- `goal_spec`: an explicit terminal condition;
- `metadata`: provenance and difficulty fields, never hidden answer features.

### State

A state is a canonical, serializable collection of typed facts and values. It must support:
- stable entity identity and variable binding;
- explicit types and units where relevant;
- deterministic equality/canonicalization;
- partial and intermediate states;
- invalid-state rejection;
- a bounded, inspectable representation for tests.

Do not use plain strings as the sole state representation. Strings may be one input/output view, not the semantic substrate.

### Action

An action is a typed operation with arguments, for example:
- `Add(lhs, rhs)`;
- `Multiply(lhs, rhs)`;
- `Substitute(variable, expression)`;
- `ApplyBothSides(equation, operation)`;
- `Compare(lhs, rhs)`;
- `IntroduceSubgoal(goal)`;
- `ResolveConstraint(constraint_id, assignment)`.

The first action vocabulary should be minimal and task-specific. Do not create a universal action ontology before evidence requires it. Each action has preconditions and a defined state transition.

### Trace

A trace records:
- state identifier or state digest before the action;
- action type and typed arguments;
- executor result;
- state identifier or digest after the action;
- verifier result;
- optional teacher/source provenance.

A trace is not merely a sequence of textual explanations. It must be replayable and independently verifiable.

## 4. Model components

### 4.1 Input encoders

Use separate encoders/adapters for structured symbolic state and optional natural-language text. Do not force all domains through one byte-token path.

Candidate representations:
- typed entity/value embeddings;
- relation or graph message passing;
- expression-tree encoders for algebraic structure;
- token encoder only where language is genuinely part of the task.

Start with one representation for one task family. Multi-view fusion is a later ablation.

### 4.2 Reasoning controller

A policy maps the current state and goal to an action distribution:

`pi_theta(a_t | s_t, g, m_t)`

where `m_t` is optional learned working memory.

The first baseline should not include every proposed sophistication. Compare:
- feed-forward state-to-action policy;
- recurrent controller with shared weights;
- recurrent controller plus explicit memory.

The model must expose action probabilities and selected arguments for evaluation. A controller that outputs only the final answer repeats the old objective mismatch.

### 4.3 Working memory

Memory is optional, not assumed beneficial. If included, it must have a clear contract:
- what can be written;
- what can be read;
- how slots are addressed;
- whether memory is differentiable;
- whether memory persists across steps;
- what prevents leakage of hidden target information.

Measure memory ablations. Do not include a memory module simply because the system is called reasoning.

### 4.4 Transition executor

The executor performs exact, deterministic operations and returns either a new state or a typed failure. It is not a general theorem prover in the initial design.

The executor may calculate the result of an operation chosen by the policy. It must not choose the whole solution strategy or search an unbounded space for the answer in the primary learned-reasoning benchmark.

### 4.5 Verifier

Use an independent verifier, preferably implemented through a path distinct from the generator and executor where feasible. It checks:
- action preconditions;
- state-transition correctness;
- preservation of constraints;
- terminal goal satisfaction;
- final answer extraction.

Generator, executor and verifier should not share all implementation logic, or a common bug can make invalid traces appear valid.

### 4.6 Halting

The controller must decide when to stop, but the environment can enforce a hard maximum step budget. Evaluate:
- correct termination;
- premature termination;
- unnecessary extra steps;
- invalid or looping trajectories.

## 5. Training objective

The first proposed objective combines:

`L = lambda_a L_action + lambda_s L_state + lambda_g L_goal + lambda_v L_validity`

- `L_action`: teacher-forced action prediction on verified traces;
- `L_state`: optional next-state prediction or state-consistency objective;
- `L_goal`: terminal answer/goal correctness;
- `L_validity`: penalties or constraints for invalid action choices.

The terms must be ablated independently. Do not assume all are needed. Begin with action supervision plus terminal correctness; add state prediction only if it addresses a measured failure.

Teacher traces are not unique in many domains. The dataset must either store multiple valid traces, canonicalize traces with a documented rule, or use verifier-based acceptance that does not punish an alternative valid derivation. Otherwise action cross-entropy can train imitation of arbitrary teacher choices rather than reasoning.

Use a mixture of:
- supervised replay of verified traces;
- on-policy rollouts with verifier feedback;
- carefully controlled perturbations and recovery examples.

Do not begin with reinforcement learning. Establish deterministic supervised baselines and reliable reward/verification first.

## 6. Preventing symbolic-executor leakage

A hybrid system can appear intelligent while its symbolic component does all the work. Explicit controls are mandatory:

1. **Policy-only control:** measure whether the neural policy selects correct actions without an oracle search routine.
2. **Executor-only control:** measure what the executor can solve without a learned policy.
3. **Fixed heuristic policy:** compare against a hand-written strategy where one exists.
4. **Neural-only control:** where practical, test learned transition prediction without exact execution.
5. **Ablation:** remove trace supervision, memory, recurrence or verifier feedback one at a time.
6. **Operation accounting:** report executor operations separately from neural compute.
7. **No hidden solution channel:** do not pass target answers, shortest paths or oracle-derived features into the policy input.

The executor may calculate a requested primitive operation. It must not silently perform search, decomposition or answer selection that the model is supposed to learn.

## 7. Modularity and likely mapping to the existing framework

| Reasoning module | Responsibility | Framework support |
|---|---|---|
| Task adapter/parser | Convert task input to typed state | New reasoning-level code |
| State encoder | Encode entities, relations, expressions | Existing layers/autograd; new adapters |
| Policy/controller | Predict action and arguments | Existing Module, Linear, attention, recurrent composition |
| Working memory | Store/retrieve intermediate information | New module only if justified |
| Executor | Apply typed action to state | Non-neural deterministic Rust |
| Trace recorder | Persist replayable transitions | New task/data schema |
| Verifier | Independently validate transitions and goals | Extend/reuse reasoning oracle patterns |
| Trainer | Optimize policy and trace losses | Existing Trainer/Task, subject to data contract |
| Evaluator | Structural OOD and statistical reporting | Reuse scaling/evaluation utilities, extend metrics |

Do not put domain-specific execution inside generic tensor or neural-network layers. Keep the layer dependency rules intact.

## 8. First implementation boundary (not yet authorized)\n\nThe first implementation is no longer assumed to define the programme's architecture. R01 linear equations are a narrow microbenchmark for validating interface and verification mechanics. Keep its domain-specific state/action semantics in an adapter; do not generalize them into the universal reasoning representation. A shared controller must later be tested on structurally different domains.

The first implementation, once approved, should support only one narrow domain and a minimal action set. It should include:
- typed state/action/trace structs;
- deterministic transition semantics;
- independent trace verification;
- dataset generator with frozen split manifests;
- a simple policy baseline;
- step-level and final-answer metrics;
- replay tests and negative/corrupted trace tests.

It should not include a large language model, broad natural-language parser, multimodal input, adaptive compute, complex external memory or a multi-domain universal planner.

## 9. Decisions and remaining experiments

The strategic interface and curriculum decisions are now specified in [SHARED_CONTROLLER_SPEC.md](SHARED_CONTROLLER_SPEC.md), [MULTI_DOMAIN_CURRICULUM.md](MULTI_DOMAIN_CURRICULUM.md) and [ARCHITECTURE_EXPERIMENT_MATRIX.md](ARCHITECTURE_EXPERIMENT_MATRIX.md).

Fixed at the research-design level:
1. R01 algebra is the first bounded interface/verification microbenchmark.
2. Bounded CSP/SAT is the recommended second, structurally distinct domain.
3. Graph planning is the recommended third domain.
4. Share the controller protocol and control mechanisms; preserve domain-native state and action semantics.
5. Begin with feed-forward and small recurrent controller baselines; recurrence is a hypothesis, not a selected winner.
6. Begin without explicit external memory; test stack/agenda memory only on nested or long-horizon tasks.
7. Use verified traces and valid-action sets as initial supervised baselines, with outcome-only and verifier-guided comparisons.

Still open for empirical selection:
- exact state encoder and fusion method;
- feed-forward vs recurrent vs recurrent-attention controller;
- shared vs domain-conditioned action heads;
- action chunking vs atomic actions;
- subgoal agenda/stack representation;
- value of state-prediction loss;
- when explicit memory, bounded search or adaptive compute improves quality per unit cost;
- joint vs staged multi-domain training schedule.

These are not blockers to the research direction. They are explicit experiment variables. The architecture is a testable decomposition, not a novelty claim or proof that neural-symbolic systems are inherently superior.
