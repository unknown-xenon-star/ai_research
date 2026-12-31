# Directed Degree-Preserving Hard Negatives

## 1. Directed two-edge swap

Start with distinct directed edges (a,b) and (c,d). Propose replacing them with (a,d) and (c,b).

Reject if a=d or c=b (self-loops), either proposed edge already exists, selected edges are not distinct, or another declared graph constraint is violated. Apply the swap atomically after all checks pass.

## 2. Degree-preservation proof

Before the swap:
- a has one outgoing edge through (a,b);
- c has one outgoing edge through (c,d);
- b has one incoming edge;
- d has one incoming edge.

After the swap:
- a has one outgoing edge through (a,d);
- c has one outgoing edge through (c,b);
- d has one incoming edge;
- b has one incoming edge.

No other vertex is incident to a changed edge. Therefore every vertex retains exactly the same in-degree and out-degree. Total edge count is unchanged.

This assumes a valid swap in a simple directed graph. Rejecting self-loops and duplicate edges keeps the result simple.

## 3. What the proof does not establish

A degree-preserving swap does not guarantee:
- target unreachability;
- unchanged shortest-path length;
- preservation of every graph constraint;
- a hard example for a neural model.

Run the oracle after every candidate mutation.

## 4. Negative generation protocol

1. Begin from a graph candidate with known degree sequence.
2. Propose valid directed two-edge swaps.
3. Apply a candidate swap or controlled sequence of swaps.
4. Run BFS.
5. Accept as a negative only if t is unreachable from s.
6. Record proposal count, valid swaps, oracle-rejected swaps, and final degree sequence.
7. If no unreachable counterpart is found within a declared attempt budget, reject and record failure. Never relabel or relax constraints silently.

Keep positive/negative pairs inside one split. Ensure no graph/query duplicate crosses splits.

## 5. Shortcut and distribution audits

Degree-preserving rewiring is a construction mechanism, not proof against all shortcuts. Include:
- metadata-only classifier using node count, edge count/density, source out-degree, target in-degree, and global in/out-degree summaries;
- per-split feature distribution comparisons;
- source/target degree matching or stratification where feasible;
- adversarial negatives with near-path distractor branches, cycles/SCCs, high-degree source/target, and targets receiving edges from components unreachable from s;
- graph-isomorphism or canonical-hash checks where feasible to detect duplicates under node relabeling.

The metadata classifier should be near chance before interpreting the main comparison. High accuracy signals leakage or generator bias.

## 6. Required property tests

For every accepted swap:
- edge count unchanged;
- each vertex's in-degree unchanged;
- each vertex's out-degree unchanged;
- no self-loops;
- no duplicate directed edges;
- graph remains within declared constraints.

For every accepted negative, BFS must say unreachable and all split/metadata constraints must hold. For every positive, BFS must say reachable and the exact requested shortest-path bucket must hold.
