# Multi-Domain Reasoning Curriculum

**Status:** G0 design deliverable. A domain is not implemented until its generator/environment, independent verifier, frozen splits, tests and baselines exist.

## 1. Curriculum sequence

| Stage | Domain | Main capability |
|---|---|---|
| C0 | Exact typed primitives | local operations, identity and invariants |
| C1 | Algebraic transformations | sequential symbolic control |
| C2 | Logic and CSP | assignments, constraints, contradiction |
| C3 | Graph planning | relational state, action effects and recovery |
| C4 | Algorithm/program state | control flow, invariants and recursion |
| C5 | Compositional integration | unseen combinations and cross-domain subgoals |
| C6 | Language grounding | parse ambiguity and map language to typed state |

Increase structural diversity before model scale. Introduce the second domain early enough to detect negative transfer; do not spend months optimising algebra before testing sharing.

## 2. C0 — exact primitives

Tasks: integer/rational arithmetic, comparison, divisibility, expression-tree rewrite, object identity and relation updates.

Generator: controlled typed inputs, edge cases and metamorphic variants with fixed seeds and content digests.

Verifier: exact arithmetic or independent semantic equivalence; inverse/identity/conservation properties.

Splits: held-out magnitudes, operand lengths, type/shape combinations.

Baselines: deterministic function, random legal operation, small MLP.

Gate: exact semantics and serialization. This stage is not high-level reasoning evidence.

## 3. C1 — R01 algebraic transformation

Native state: equation sides as typed multisets of rational variable/constant terms with opaque IDs.

Actions: combine same-kind pair on one side; move term with sign inversion; scale both sides by reciprocal under strict preconditions; stop at canonical solved form.

Tests: exact state tracking, action selection, local preconditions, permutation invariance and trace validity.

Generator/oracle/splits: use the frozen R01 benchmark specification. Sample terms independently; derive root only after sampling; independently verify by substitution.

Baselines: deterministic solver, handwritten balancing policy, random legal policy, order-sensitive MLP, permutation-aware set policy.

Limitation: a simple heuristic may solve it. Success validates narrow control/interface infrastructure only.

## 4. C2 — propositional logic and constraint satisfaction

### Bounded propositional SAT

Representation: variables with opaque IDs; formula AST/CNF clauses; assignment map with TRUE/FALSE/UNKNOWN; explicit SAT/UNSAT goal.

Actions: assign variable; propagate one unit clause; resolve a declared clause pair if included; select unresolved variable/clause; introduce subgoal; backtrack; halt with assignment or certificate.

Generator:
- controlled random k-SAT and planted satisfiable families;
- bounded unsatisfiable instances with generated proof certificates;
- vary incidence-graph topology, clause width, occurrence count, propagation depth and solution multiplicity;
- balance SAT/UNSAT per split;
- avoid only planted instances that leak a construction rule.

Verifier:
- SAT: directly evaluate every clause under proposed assignment.
- UNSAT: require a checkable certificate for the selected bounded proof system, or use an independent exact solver as a terminal oracle while keeping it out of policy-visible input.
- Transition verifier checks assignment/propagation/resolution preconditions and semantic preservation.

OOD: unseen incidence motifs, variable-count/width extrapolation, propagation depth, familiar local patterns in novel global combinations, renaming and clause permutations.

Baselines: unit propagation, DPLL with fixed branching, greedy clause heuristic, random variable choice, specialist policy.

Risk: DPLL is a strong solver baseline, not an adapter feature. Legal masks must not expose a satisfying assignment or winning branch.

### Finite-domain CSP and scheduling

Representation: variables, finite domains, constraints, partial assignment and remaining domains; optional resources, time slots and precedence.

Actions: assign variable/value; apply one named propagation rule; choose unresolved variable; add subgoal; undo/backtrack; halt with complete assignment or unsat certificate.

Tasks: graph colouring, Latin-square fragments, bounded scheduling and resource allocation. Vary constraint topology/density, domain size, symmetry and solution multiplicity.

Verifier: check every complete assignment against all constraints; check each propagation step; unsat claims require certificate or independent solver evidence.

OOD: unseen constraint topologies, more variables/depth, novel constraint compositions, symmetry transformations and changed resource capacities after partial progress.

Baselines: backtracking with MRV/degree heuristics, arc consistency, greedy assignment, random legal policy.

Start with one bounded CSP family. Keep SAT and scheduling separate until the first adapter is sound.

## 5. C3 — graph planning

Representation: typed graph, nodes/edges, action preconditions/effects, current state/location, resources and goal predicate.

Tasks: deterministic navigation, obstacles, key/door prerequisites, resource-constrained paths, precedence planning; partial observability only later.

Actions: move across available edge; acquire/use resource; execute one precondition/effect action; revise/backtrack; halt when goal predicate holds.

Generator: grid, tree, sparse random and layered DAG topologies; vary shortest-path length, branching, dead ends, edge costs and resource constraints. Include unreachable goals and paired cases with a constraint changed after partial execution.

Verifier: replay transitions from initial state; check preconditions, resources, goal and budget. Measure optimality separately from feasibility.

OOD: unseen motifs/topologies, node/path-length extrapolation, new combinations of keys/prerequisites/resources, graph isomorphism/renaming, recovery after edge closure or resource change.

Baselines: BFS/Dijkstra/A* as appropriate, fixed heuristic planner, random legal policy, specialist neural policy.

Leakage: do not expose shortest path, distance-to-goal or oracle reachability unless explicitly testing heuristic-feature assistance. Count all expansions and oracle calls. The adapter never chooses the move.

## 6. C4 — algorithms and program-state reasoning

Algorithm execution: arrays, lists, heaps, trees and graphs; operation-level transitions and explicit invariants; BFS/DFS, sorting, topological ordering and dynamic-programming table updates. Use CLRS/CLRS-30 as a reference, but freeze a local subset and exact semantics.

Program reasoning: small typed imperative language with assignment, branch, loop, function call and bounded memory. A deterministic interpreter is the environment. Tasks include state prediction, invariant violation, single-bug repair and counterexample construction.

OOD: longer loops/call depth, unseen control-flow motifs, semantics-preserving renaming/reordering, novel statement combinations, off-by-one and aliasing faults.

Verifier: interpreter replay, invariant checker, property-based tests or proof certificate. Avoid using one shared implementation for generator, executor and verifier.

## 7. C5 — compositional and cross-domain tasks

Create only after component domains have valid independent contracts.

Examples:
- scheduling where durations require rational arithmetic;
- graph navigation with Boolean constraints and resource assignments;
- program branch conditions requiring arithmetic over graph-structured control flow;
- logic subgoal requiring a bounded arithmetic fact;
- resource allocation combining precedence graph and capacity constraints.

Hold out the combinations, not merely constants. Each primitive should occur in training in other contexts while the joint arrangement is absent.

Transfer conditions:
- zero-shot: new adapter, no target-domain examples;
- few-shot: fixed support set and adaptation budget;
- joint: target domain included during multi-task training;
- specialist: target-domain policy trained with matched budget.

Few-shot is not zero-shot. Report all separately.

## 8. C6 — language grounding

Score parsing and reasoning separately:
1. map natural language to typed task/state/goal;
2. run controller over the formal representation.

Use paraphrases, ambiguity, irrelevant details and missing constraints. The correct response to under-specification may be clarification or abstention. Fluent explanation is not a substitute for verified trace.

## 9. Shared capabilities and explicit tests

Test action-schema selection, goal-directed action choice, state maintenance, subgoal prioritisation, loop/stagnation detection, invalid-action recovery, changed-constraint revision, unsatisfiable/unreachable recognition and calibrated halting. A capability is not learned merely because the output schema contains a field for it; each needs a frozen test slice and ablation.

## 10. Recommended order

1. R01 algebra as interface microbenchmark.
2. One bounded CSP/SAT family as the first structurally different adapter.
3. Graph planning as the third domain.
4. Start shared-vs-specialist comparisons as soon as two domains are valid.
5. Add program reasoning, compositional integration and language only after the earlier contracts are sound.
