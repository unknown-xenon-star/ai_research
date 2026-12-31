"""Graph primitives, oracle, generator, and lossless node-token encoding.

The implementation uses only the Python standard library. Node slots are fixed
at max_nodes; active vertices are assigned to randomly chosen slots so small
graphs do not always occupy a prefix.
"""
from __future__ import annotations

from dataclasses import dataclass
import random
from typing import Optional, Sequence


@dataclass(frozen=True)
class GraphExample:
    adjacency: tuple[tuple[int, ...], ...]
    source: int
    target: int
    label: int
    shortest_path_length: Optional[int]
    requested_path_length: Optional[int] = None
    pair_id: Optional[str] = None

    @property
    def n(self) -> int:
        return len(self.adjacency)

    @property
    def edge_count(self) -> int:
        return sum(sum(row) for row in self.adjacency)


def validate_adjacency(adjacency: Sequence[Sequence[int]]) -> None:
    n = len(adjacency)
    if any(len(row) != n for row in adjacency):
        raise ValueError("adjacency must be a square matrix")
    for i, row in enumerate(adjacency):
        for j, value in enumerate(row):
            if value not in (0, 1, False, True):
                raise ValueError("adjacency entries must be binary")
            if i == j and value:
                raise ValueError("self-loops are not allowed")


def bfs(adjacency: Sequence[Sequence[int]], source: int, target: int) -> Optional[int]:
    """Return shortest directed path length, or None if target is unreachable."""
    validate_adjacency(adjacency)
    n = len(adjacency)
    if not (0 <= source < n and 0 <= target < n):
        raise IndexError("source and target must be valid node indices")
    if source == target:
        return 0

    distance = [-1] * n
    distance[source] = 0
    queue = [source]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        for v, edge in enumerate(adjacency[u]):
            if edge and distance[v] == -1:
                distance[v] = distance[u] + 1
                if v == target:
                    return distance[v]
                queue.append(v)
    return None


def _matrix(n: int) -> list[list[int]]:
    return [[0] * n for _ in range(n)]


def generate_positive(
    n: int,
    path_length: int,
    rng: random.Random,
    extra_edge_probability: float = 0.08,
) -> GraphExample:
    """Plant a path, add random distractors, and retain only exact-distance graphs."""
    if n < 2 or not (1 <= path_length <= n - 1):
        raise ValueError("path_length must satisfy 1 <= p <= n-1")
    if not 0.0 <= extra_edge_probability <= 1.0:
        raise ValueError("extra_edge_probability must be in [0, 1]")

    # Randomly place path vertices among all n node identities.
    order = rng.sample(range(n), n)
    path = order[: path_length + 1]
    source, target = path[0], path[-1]
    a = _matrix(n)
    for u, v in zip(path, path[1:]):
        a[u][v] = 1

    for u in range(n):
        for v in range(n):
            if u != v and not a[u][v] and rng.random() < extra_edge_probability:
                a[u][v] = 1

    # Extra edges can shorten the planted path. Reject rather than silently
    # changing the requested bucket.
    distance = bfs(a, source, target)
    if distance != path_length:
        raise RuntimeError("sample rejected: distractor edge shortened planted path")
    return GraphExample(tuple(map(tuple, a)), source, target, 1, distance, path_length)


def degree_preserving_negative(
    positive: GraphExample,
    rng: random.Random,
    swaps_per_attempt: Optional[int] = None,
    max_attempts: int = 500,
) -> Optional[GraphExample]:
    """Rewire a positive graph while preserving every in/out degree; BFS verifies label."""
    if positive.label != 1:
        raise ValueError("input must be a positive example")
    n = positive.n
    original_edges = [(u, v) for u in range(n) for v in range(n) if positive.adjacency[u][v]]
    if len(original_edges) < 2:
        return None
    swaps = swaps_per_attempt or max(1, 2 * len(original_edges))

    for _ in range(max_attempts):
        a = [list(row) for row in positive.adjacency]
        edges = original_edges.copy()
        for _ in range(swaps):
            i, j = rng.sample(range(len(edges)), 2)
            u, v = edges[i]
            x, y = edges[j]
            if u == x or v == y:
                continue
            new1, new2 = (u, y), (x, v)
            if (u == y or x == v or new1 == new2
                or a[u][y] or a[x][v]):
                continue
            a[u][v] = a[x][y] = 0
            a[u][y] = a[x][v] = 1
            edges[i], edges[j] = new1, new2

        if bfs(a, positive.source, positive.target) is None:
            return GraphExample(
                tuple(map(tuple, a)), positive.source, positive.target, 0, None,
                positive.requested_path_length, positive.pair_id
            )
    return None


def encode_graph(
    example: GraphExample,
    max_nodes: int = 32,
    rng: Optional[random.Random] = None,
) -> tuple[tuple[float, ...], ...]:
    """Encode one token per slot: adjacency row + one-hot node identity + 3 flags.

    The returned token at slot i describes the node whose identity is i. Active
    node IDs are randomly assigned across all max_nodes slots; inactive slots
    remain all-zero except for their own identity one-hot.
    """
    if example.n > max_nodes:
        raise ValueError("graph has more nodes than max_nodes")
    rng = rng or random.Random()
    slots = rng.sample(range(max_nodes), example.n)
    slot_of = {node: slot for node, slot in enumerate(slots)}
    rows = []
    for slot in range(max_nodes):
        # Identity is explicit: adjacency-column j refers to identity j.
        identity = [0.0] * max_nodes
        identity[slot] = 1.0
        adjacency_row = [0.0] * max_nodes
        source_flag = target_flag = active_flag = 0.0
        if slot in slot_of.values():
            node = next(node for node, assigned in slot_of.items() if assigned == slot)
            active_flag = 1.0
            source_flag = float(node == example.source)
            target_flag = float(node == example.target)
            for neighbour, edge in enumerate(example.adjacency[node]):
                if edge:
                    adjacency_row[slot_of[neighbour]] = 1.0
        rows.append(tuple(adjacency_row + identity + [source_flag, target_flag, active_flag]))
    return tuple(rows)
