# General Reasoning Architecture and Research Direction

**Status:** Strategic redesign proposal; supersedes the single-domain-first roadmap as the programme's governing direction. Not an implementation authorization.
**Decision:** R01 linear-equation work is retained as a narrow systems/trajectory benchmark. It is not the programme objective and must not determine the architecture's representational limits.
**Implementation repository:** https://github.com/alphamax7/ffhq-diffusion-rs (repository name only; no dataset implication).

## 1. Research objective

Investigate whether a reusable learned reasoning controller can solve unfamiliar, multi-step problems across mathematical, logical, algorithmic and planning domains.

The target capabilities are:
1. **Understand and represent:** identify entities, relations, constraints, goals and relevant uncertainty.
2. **Decompose:** turn a goal into useful subgoals without assuming a fixed template.
3. **Plan:** select operations and order them under dependencies and resource limits.
4. **Execute and track:** maintain correct intermediate state over long trajectories.
5. **Diagnose:** detect invalid steps, contradictions, dead ends and missing information.
6. **Adapt:** backtrack, revise a subgoal or choose another strategy after failure.
7. **Verify:** distinguish a plausible answer from a valid derivation and know when evidence is insufficient.
8. **Transfer:** reuse procedures on new structures and combinations, not merely new constants or surface forms.

A broad collection of specialised solvers is not evidence of a general reasoning capability. The central hypothesis is that a shared controller can learn useful cross-domain procedures while task-specific representations and exact operators preserve each domain's semantics.

## 2. Core architectural hypothesis

Separate the system into a **shared control layer** and **domain adapters**. Share decision-making mechanisms, not an artificially universal symbolic language.

```text
Task input (structured; language adapter added later)
        |
        v
Domain adapter: parse / ground / construct typed state and goal
        |
        v
Shared state interface: entities, relations, constraints, resources,
                        subgoals, history, available action descriptions
        |
        v
SHARED REASONING CONTROLLER
  represent -> decompose -> choose -> monitor -> revise -> halt
        |
        v
Typed action proposal (operation + arguments + optional subgoal)
        |
        v
Domain operation adapter / environment transition
        |
        +----> observation + transition result + failure information
        |                     |
        +<---- controller <---+
        |
        v
Independent domain verifier + goal checker
        |
        v
verified outcome / counterexample / unresolved status
```

The controller is responsible for choosing what to do and why that action is relevant. An adapter may execute the selected primitive exactly; it must not silently search for the solution, choose the strategy or supply future actions.

## 3. Shared interface without flattening domains

The common interface is a protocol, not a claim that every problem is the same kind of graph.

### 3.1 Task envelope

Every task adapter exposes:
- task-family and representation-version identifiers;
- typed initial state and goal specification;
- entities and identity/binding rules;
- relations, constraints and domain-specific payloads;
- available operation schemas and their argument types;
- observation, resource and termination limits;
- provenance and difficulty metadata separated from model-visible semantics.

### 3.2 State protocol

The shared controller must be able to inspect a bounded structured view containing:
- typed objects/entities and stable identities;
- relations and dependencies;
- current values/assignments and unresolved variables;
- active constraints and goal/subgoal status;
- relevant history or a compact state summary;
- resource budget and explicit uncertainty/unknown fields.

Adapters retain domain-native structures (expression trees, graphs, proof objects, schedules, program states). The shared view must not erase mathematical structure or encode answers in metadata. Canonicalization and equality are domain-defined and tested.

### 3.3 Action protocol

An action is a typed proposal with an operation identifier and typed arguments. Each domain defines its own legal operations, preconditions, effects and failure semantics. The shared controller may learn:
- operation selection;
- argument selection;
- subgoal creation and prioritization;
- whether to continue, revise, backtrack or stop.

Do not freeze a giant universal action ontology. Start with compact, explicit action schemas per task family and test whether controller mechanisms transfer across them.

### 3.4 Trace and feedback

A trace records the observable state before an action, proposed action, environment result, resulting state, verifier feedback and controller decision. It must be replayable. Failure feedback should distinguish:
- malformed/ill-typed action;
- precondition failure;
- valid transition that does not advance the goal;
- contradiction or dead end;
- verifier rejection;
- budget exhaustion or unresolved task.

The controller must learn from these outcomes rather than being given hidden oracle solutions.

## 4. Candidate controller capabilities

Treat these as separable hypotheses and ablate them.

| Capability | Minimal mechanism to test | Evidence required |
|---|---|---|
| State-conditioned action selection | Shared policy over typed state and goal | Valid action and completion on held-out structures |
| Multi-step control | Repeated shared controller with state feedback | Long-horizon success, not just one-step accuracy |
| Decomposition | Explicit subgoal proposal/status | Better performance on dependency-rich tasks |
| Progress monitoring | Estimate goal distance/progress or detect stagnation | Fewer loops and premature stops |
| Recovery | Backtrack/revise after injected or naturally occurring failures | Recovery success against matched no-recovery control |
| Working memory | Optional persistent summary/slots | Gains on tasks with demonstrated information-retention need |
| Adaptive compute | Learned decision to search, deliberate or stop | Quality/compute trade-off on held-out tasks |
| Verification use | Interpret independent verifier feedback | Fewer accepted-invalid outcomes and better calibration |

Do not assume recurrence, external memory, a Transformer, latent reasoning tokens, tree search or neural-symbolic design is inherently best. Compare mechanisms at matched data/tuning/compute where possible. Begin with a small shared controller and add complexity only after a measured failure points to a missing capability.

## 5. Domain adapters and curriculum

Use multiple task families with different underlying structures. The first curriculum should be staged, but the long-term benchmark must not collapse into algebra.

### Stage A — Exact primitive competence
- integer and rational arithmetic;
- comparison, divisibility, factors and modular arithmetic;
- expression evaluation and local symbolic transformations;
- typed object/relation manipulation.

Purpose: ensure operation semantics and state tracking are reliable. These tasks alone are not evidence of high-level reasoning.

### Stage B — Multi-step mathematical reasoning
- equation systems, inequalities and algebraic transformations;
- sequences and recurrence problems;
- number-theoretic deductions;
- geometry only when formal objects, constructions and proof checks are well-defined;
- problems requiring selection and composition of multiple mathematical operations.

### Stage C — Logic and constraints
- propositional and first-order fragments with explicit bounds;
- deduction, entailment, contradiction and counterexample construction;
- constraint satisfaction and scheduling;
- proof-state progression with independently checkable proof steps.

### Stage D — Algorithmic and computational reasoning
- graph traversal and shortest-path variants;
- data-structure state transitions;
- algorithm tracing and invariant reasoning;
- program execution, debugging and repair in sandboxed deterministic environments;
- algorithm selection under explicit complexity/resource constraints.

### Stage E — Planning and sequential decisions
- deterministic navigation and resource allocation;
- multi-step action planning with preconditions/effects;
- partial observability introduced only after fully observable controls;
- strategy revision when actions fail or costs change.

### Stage F — Compositional and cross-domain tasks
- combine familiar primitives in unseen dependency structures;
- tasks whose solution requires switching between domains (e.g. arithmetic inside a constraint problem, graph reasoning inside resource planning);
- hold out combinations, graph motifs, operator compositions and task templates;
- test transfer with and without additional domain-specific training.

### Stage G — Language-grounded and open-ended problem solving
Only after structured reasoning is reliable:
- parse natural-language tasks into typed representations;
- identify ambiguity and ask for missing information;
- retrieve or request evidence;
- propose and compare solution strategies;
- state uncertainty and produce verifiable outputs.

Do not conflate language fluency with reasoning. Evaluate parsing, reasoning and answer generation separately.

## 6. Evaluation must test transfer, not task count

For each task family, build an independently verified generator/environment, baselines and frozen tests. Report:

1. **In-distribution competence:** held-out instances from familiar structures.
2. **Structural OOD:** unseen expression trees, graph motifs, proof patterns, constraint topologies or program structures.
3. **Depth/horizon OOD:** longer dependency chains and more intermediate state.
4. **Compositional OOD:** familiar operations in unseen combinations and orderings.
5. **Cross-domain transfer:** shared controller applied to a new adapter, with zero-shot and controlled few-shot settings reported separately.
6. **Recovery:** injected invalid actions, dead ends, misleading intermediate paths and changed constraints.
7. **Robustness:** entity renaming, input permutation, irrelevant distractors and representation-preserving transformations.
8. **Calibration:** confidence, abstention and recognition of under-specified or unsolved tasks.
9. **Efficiency:** success against steps, model FLOPs, environment calls, verifier calls, latency and memory.

Use exact correctness where possible, but include task-appropriate proof/goal validity. A final answer alone is insufficient when a trace is available. Do not combine all axes into one headline score; publish per-domain and per-axis results.

## 7. Essential baselines and causal controls

For each domain include, where applicable:
- random and simple statistical baselines;
- domain-specific deterministic solver/search baseline;
- transparent hand-written heuristic;
- independent domain adapter/executor upper bound;
- small shared neural controller;
- domain-specific neural policy with matched budget;
- shared controller trained jointly across domains;
- per-domain training versus multi-domain training;
- ablations for decomposition, memory, recovery and verifier feedback.

A domain-specific solver is a solvability reference, not evidence that the shared controller learned reasoning. Count every search, tool, executor and verifier operation. Ensure the controller does not receive oracle aggregates, shortest paths, hidden answers or teacher future actions.

## 8. Research programme phases and gates

### G0 — Strategic architecture and protocol (current)
Deliver a stable domain-neutral controller contract, adapter boundary, curriculum, evaluation matrix and explicit hypotheses. Resolve which interface fields are genuinely shared and which remain domain-native. No implementation task is authorized by this document.

### G1 — R01 microbenchmark foundation (optional, scoped)
R01 linear equations may validate exact state/action/trace/verifier infrastructure. It is a plumbing and narrow sequential-control benchmark only. Its success cannot establish broad reasoning; failure cannot by itself reject the shared-controller hypothesis. R02 must be revised to make this bounded role explicit before implementation proceeds.

### G2 — Second and third domain adapters
Select domains that differ structurally (for example, logic/CSP and graph planning), not merely three variants of algebra. Implement independent generators, verifiers and deterministic baselines.

### G3 — Shared-controller comparison
Compare one shared controller across task families with domain-specific controllers and simple baselines. Measure negative transfer, positive transfer and per-domain regressions.

### G4 — Compositional and long-horizon generalization
Freeze unseen combinations, depth and recovery tests. Test whether learned procedures transfer beyond individual task templates.

### G5 — Capability expansion
Only add memory, search, adaptive compute, language grounding or larger models when failure analysis demonstrates the need. Every expansion has an ablation and a measurable target.

## 9. Architecture decisions deliberately left open

- State encoding: typed sets, relational/graph encoding, domain-native structured encoders, or a hybrid.
- Controller: feed-forward, recurrent, attention-based or hierarchical.
- Action granularity: atomic actions versus learned action chunks/options.
- Decomposition representation: explicit subgoal graph, stack, agenda or learned latent structure.
- Search: none, bounded external search, learned search control or hybrid.
- Memory: none, recurrent hidden state, explicit external memory or compressed trace.
- Training: verified trace imitation, outcome supervision, verifier-guided rollouts, curriculum and later policy optimization.
- Multi-task schedule: joint, staged, interleaved or transfer/adaptation.
- Language interface: separate parser, joint encoder or tool-mediated grounding.

Choose by preregistered comparisons, not preference or fashion.

## 10. Failure modes and stop rules

Stop and revise if:
- adapters leak solutions or choose strategies for the controller;
- a single domain dominates training or metrics hide catastrophic regressions;
- random splits are presented as compositional generalization;
- improvements vanish against a simple heuristic or domain-specific policy;
- the controller succeeds only with oracle-provided action masks;
- trace imitation is mistaken for independent problem solving;
- transfer is claimed without frozen cross-domain tests;
- scaling improves training fit but not OOD/recovery performance;
- the verifier shares enough code with the generator/executor to mask common errors.

## 11. Immediate decision

**Do not send the existing R02 task to Sarvam yet.** It is a coherent implementation task for the approved equation benchmark, but its current framing treats a narrow benchmark as the programme's first foundation. First revise the research roadmap and R02 scope so that the equation task validates reusable interfaces without dictating the general architecture. The GPU work can continue independently.
