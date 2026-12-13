"""Small checks for Algorithm 3. Run with python -m unittest -v."""

import math
import unittest

from pixie_random_walk_multiple import (
    allocate_steps, multi_hit_booster, pixie_random_walk_multiple, recommendations
)
from sample_graph import BOARDS


class MultipleWalkTests(unittest.TestCase):
    def test_allocation_uses_global_max_and_unweighted_denominator(self):
        index = {"A": [1], "B": [1, 2], "C": [1, 2, 3, 4]}
        targets = allocate_steps({"A": 1.5, "B": 0.5}, index, 1000)
        scale_a = 4
        scale_b = 2 * (4 - math.log(2))
        self.assertEqual(targets["A"], round(1500 * scale_a / (scale_a + scale_b)))
        self.assertEqual(targets["B"], round(500 * scale_b / (scale_a + scale_b)))

    def test_boost_for_equal_raw_totals(self):
        scores = multi_hit_booster({"Q1": {"A": 9, "B": 13}, "Q2": {"A": 4}})
        self.assertAlmostEqual(scores["A"], 25)
        self.assertAlmostEqual(scores["B"], 13)
        self.assertEqual(recommendations(scores, [], 2), ["A", "B"])

    def test_query_order_and_separate_counters(self):
        weights = {"Iced latte": 1.2, "Cinnamon roll": 1.0, "Blueberry muffin": 0}
        args = (BOARDS, ("en", "baking"), 0.4, 1000, 5, 40, 42)
        scores, counts, targets = pixie_random_walk_multiple(weights, *args)
        reverse = dict(reversed(list(weights.items())))
        _, other_counts, _ = pixie_random_walk_multiple(reverse, *args)
        self.assertEqual(counts, other_counts)
        self.assertEqual(targets["Blueberry muffin"], 0)
        self.assertEqual(counts["Blueberry muffin"], {})
        self.assertIsNot(counts["Iced latte"], counts["Cinnamon roll"])
        self.assertTrue(scores)
        self.assertTrue(set(recommendations(scores, weights, 5)).isdisjoint(weights))
