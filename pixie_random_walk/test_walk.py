"""Small checks for Algorithm 2. Run with python -m unittest -v."""

import random
import unittest
from unittest.mock import Mock

from pixie_random_walk import personalized_neighbor, pixie_random_walk, recommendations
from sample_graph import BOARDS, build_pin_index


class PixieWalkTests(unittest.TestCase):
    def test_preference_weights(self):
        rng = Mock()
        rng.choices.return_value = ["A"]
        features = {"A": ("en", "coffee"), "B": ("en", "food"),
                    "C": ("es", "coffee"), "D": ("es", "food")}
        personalized_neighbor(list(features), features, ("en", "coffee"), rng)
        rng.choices.assert_called_once_with(list(features), weights=[6, 4, 3, 1], k=1)

    def test_strict_stop_and_complete_last_walk(self):
        boards = {"Coffee at home": ["Iced latte", "Cold brew"]}
        rng = Mock()
        rng.random.side_effect = [0.1, 0.1, 0.8, 0.1]  # Lengths 1, 1 and 2
        rng.choices.side_effect = [
            ["Coffee at home"], ["Iced latte"],
            ["Coffee at home"], ["Iced latte"],
            ["Coffee at home"], ["Cold brew"],
            ["Coffee at home"], ["Cold brew"],
        ]
        visits = pixie_random_walk(
            "Iced latte", build_pin_index(boards), boards, ("en", "coffee"),
            0.5, 100, 1, 1, rng
        )
        self.assertEqual(visits, {"Iced latte": 2, "Cold brew": 2})
        self.assertEqual(rng.choices.call_count, 8)
        self.assertEqual(recommendations(visits, "Iced latte", 2), ["Cold brew"])

    def test_budget_when_threshold_is_unreachable(self):
        visits = pixie_random_walk(
            "Iced latte", build_pin_index(BOARDS), BOARDS, ("es", "coffee"),
            1, 100, 50, 1, random.Random(42)
        )
        self.assertEqual(sum(visits.values()), 100)
