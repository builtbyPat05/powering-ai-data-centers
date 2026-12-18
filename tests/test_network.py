import json
import unittest
from pathlib import Path
from compare import compare


class NetworkTests(unittest.TestCase):
    def test_reference(self):
        n, k, full, subset, _ = compare()
        self.assertEqual((n, k), (161, 71))
        self.assertAlmostEqual(full - subset, 4106906.93, places=2)

    def test_reachability(self):
        terminals = json.loads((Path(__file__).parents[1]/"network.json").read_text())["terminals"]
        edges = compare()[-1]
        seen = {terminals[0]}
        for _ in edges:
            for u, v, _ in edges:
                if u in seen or v in seen:
                    seen.update((u, v))
        self.assertTrue(set(terminals) <= seen)
