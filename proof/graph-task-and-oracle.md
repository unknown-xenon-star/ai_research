# Directed Reachability and BFS Oracle

## 1. Formal task

A sample is a finite directed graph G=(V,E), source s∈V, and target t∈V. The label is 1 iff there exists a directed path from s to t.

A path of length p is v0,...,vp where v0=s, vp=t, and (v(i-1),vi)∈E for every i. Shortest-path distance is the minimum such p; it is infinity when t is unreachable. Define s=t explicitly (recommended: distance 0 and positive label) or exclude it from generated queries and test that exclusion.

The graph is unweighted. Edge direction is semantically significant.

## 2. BFS oracle

Use adjacency lists. Initialize distance[s]=0 and all other distances to infinity. Enqueue s. Repeatedly dequeue u and inspect each outgoing neighbor v. If v is undiscovered, set distance[v]=distance[u]+1 and enqueue it.

Oracle outputs:
- Reachability: distance[t] is finite.
- Shortest distance: distance[t] if finite, otherwise infinity.
- Optional parent array for path reconstruction.

For exact shortest-distance metadata, complete traversal or stop only when t is dequeued.

## 3. BFS correctness proof

**Invariant:** When a vertex v is first discovered, distance[v] equals the length of a shortest directed path from s to v.

**Proof by induction on shortest-path distance.**

Base: s is discovered at distance 0, which is optimal.

Inductive step: assume vertices at distance at most k are discovered with their true shortest distances before any vertex at distance k+1 is dequeued. When BFS processes u at distance k, it examines every outgoing edge (u,v). If v is undiscovered, it receives distance k+1, corresponding to an actual path. If a shorter path to v existed, its predecessor would have distance at most k-1 and would have been processed earlier, discovering v first. Contradiction. FIFO order ensures nondecreasing processing distance.

When the queue empties, every vertex reachable from s has been discovered: induction along any path shows each next vertex is discovered when its predecessor is processed. Conversely, each discovered vertex is reached by its parent-edge path. Thus the discovered set equals the set reachable from s, and the oracle label is correct.

## 4. Complexity

With adjacency lists:
- Each vertex is enqueued at most once: O(V).
- Each outgoing adjacency entry is inspected once: O(E).
- Total time: O(V+E).
- Auxiliary memory: O(V), excluding graph storage.

With a dense adjacency matrix, scanning full rows costs O(V²). State the actual representation; do not claim O(V+E) for a matrix implementation that scans all possible neighbors.

## 5. Exact shortest-path-length positives

For a requested positive shortest-path length p:
1. Require at least p+1 distinct active vertices.
2. Select a simple ordered path v0=s,...,vp=t.
3. Add its p directed path edges.
4. Add optional distractor edges.
5. Run BFS and accept only if distance(s,t)=p.

The final oracle check is essential: extra edges may create a shortcut. If p+1>|V|, reject the request and record infeasibility; never silently shorten the path.

## 6. Split design

Keep extrapolation axes separate.

### Graph-size generalization
- Train: 8–16 active nodes.
- Validation: 17–23 active nodes.
- Test: 24–32 active nodes.
- Keep positive shortest-path buckets within the training range (2,4,6,8 where feasible).

### Path-length extrapolation
- Exactly 16 active nodes.
- Train path lengths: 2,4,6,8.
- Validation: 10.
- Test: 12,14.

### Combined stress test
- 24–32 nodes with path lengths 12,16,20 where feasible.
- Report separately because both graph size and path length shift.

The graph-size test is not arbitrary sequence-length extrapolation: the tensor is padded to 32 node slots.

## 7. Oracle validation tests

Required deterministic tests:
- Single directed edge s→t is positive at distance 1.
- Directed chain of p edges is positive at distance p.
- Reverse-only edge t→s is negative for query s→t.
- Disconnected target is negative.
- Directed cycle terminates and labels correctly.
- Shortcut edge reduces shortest distance and causes a requested-p sample to be rejected.
- Self-loop does not create a false shorter path.
- s=t follows the documented convention.
- Compare BFS against an independent transitive-closure implementation on many tiny random graphs.

## 8. CLRS-30 secondary validation

CLRS-30 is a benchmark suite of classical algorithmic tasks, including BFS. It is not interchangeable with the custom binary reachability task. CLRS represents algorithm execution using structured inputs, hints, and outputs. Inspect the official BFS sampler/specification and probe types before defining a conversion.

For a binary label derived from CLRS BFS, derive it from the final valid discovered/parent state, not ground-truth intermediate hints. Document the conversion and report this evaluation separately from the custom generator.

Sources are listed in references.md.
