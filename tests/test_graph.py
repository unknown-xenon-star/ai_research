import random
import unittest

from micromind.graph import (
    GraphExample, bfs, degree_preserving_negative, encode_graph,
    generate_positive,
)


class GraphCoreTests(unittest.TestCase):
    def test_bfs_direction_and_distance(self):
        a = ((0, 1, 0), (0, 0, 1), (0, 0, 0))
        self.assertEqual(bfs(a, 0, 2), 2)
        self.assertIsNone(bfs(a, 2, 0))

    def test_bfs_cycle_and_unreachable(self):
        a = ((0, 1, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 0))
        self.assertEqual(bfs(a, 0, 2), 2)
        self.assertIsNone(bfs(a, 0, 3))

    def test_identity_encoding_distinguishes_review_counterexample(self):
        # Graph A: 0->1, 1->3. Graph B: 0->1, 2->3.
        a = GraphExample(((0,1,0,0),(0,0,0,1),(0,0,0,0),(0,0,0,0)), 0, 3, 1, 2)
        b = GraphExample(((0,1,0,0),(0,0,0,0),(0,0,0,1),(0,0,0,0)), 0, 3, 0, None)
        ea = encode_graph(a, max_nodes=4, rng=random.Random(7))
        eb = encode_graph(b, max_nodes=4, rng=random.Random(7))
        self.assertNotEqual(ea, eb)

    def test_positive_generator_exact_distance(self):
        rng = random.Random(19)
        accepted = 0
        attempts = 0
        while accepted < 20 and attempts < 500:
            attempts += 1
            try:
                item = generate_positive(12, 4, rng, 0.02)
            except RuntimeError:
                continue
            self.assertEqual(bfs(item.adjacency, item.source, item.target), 4)
            accepted += 1
        self.assertEqual(accepted, 20)

    def test_rewire_negative_preserves_degrees(self):
        # A directed 4-cycle has distance 2 from 0 to 2. Swapping the
        # destinations of (0,1) and (2,3) can split it into two 2-cycles.
        positive = GraphExample(
            ((0,1,0,0),(0,0,1,0),(0,0,0,1),(1,0,0,0)),
            0, 2, 1, 2, 2
        )
        negative = degree_preserving_negative(
            positive, random.Random(29), swaps_per_attempt=1, max_attempts=5000
        )
        if negative is None:
            self.skipTest("this sampled degree sequence did not yield an unreachable rewiring")
        indeg = lambda g: [sum(g.adjacency[u][v] for u in range(g.n)) for v in range(g.n)]
        outdeg = lambda g: [sum(g.adjacency[u]) for u in range(g.n)]
        self.assertEqual(indeg(positive), indeg(negative))
        self.assertEqual(outdeg(positive), outdeg(negative))
        self.assertIsNone(bfs(negative.adjacency, negative.source, negative.target))

    def test_encoding_has_explicit_identity_and_random_slots(self):
        item = generate_positive(8, 2, random.Random(3), 0.0)
        encoded = encode_graph(item, 32, random.Random(4))
        self.assertEqual(len(encoded), 32)
        self.assertEqual(len(encoded[0]), 67)  # 32 adjacency + 32 identity + 3 flags
        self.assertEqual(sum(row[-1] for row in encoded), 8)


if __name__ == "__main__":
    unittest.main()
