"""Small checks for Algorithm 1. Run with python -m unittest -v."""

import random
import unittest
from unittest.mock import Mock, call

from basic_random_walk import basic_random_walk, recommendations
from sample_graph import BOARDS, build_pin_index


class BasicWalkTests(unittest.TestCase):
    def test_restart_and_complete_last_walk(self):
        boards = {"first": ["A", "B"], "second": ["B", "C"]}
        rng = Mock()
        rng.random.side_effect = [0.2, 0.9, 0.1]  # Walk lengths 1 and 2
        rng.choice.side_effect = ["first", "B", "first", "B", "second", "C"]
        visits = basic_random_walk("A", build_pin_index(boards), boards, 0.5, 2, rng)
        self.assertEqual(visits, {"B": 2, "C": 1})
        # The second walk restarts from A. Its second step continues from B.
        self.assertEqual(rng.choice.call_args_list[::2], [
            call(["first"]), call(["first"]), call(["first", "second"])
        ])

    def test_returns_to_query_count_but_are_hidden_in_ranking(self):
        boards = {"solo": ["A"]}
        visits = basic_random_walk("A", build_pin_index(boards), boards, 1, 5, random.Random(1))
        self.assertEqual(visits, {"A": 5})
        self.assertEqual(recommendations(visits, "A", 5), [])

    def test_example_repeats_and_recommends(self):
        index = build_pin_index(BOARDS)
        first = basic_random_walk("Iced latte", index, BOARDS, 0.4, 1000, random.Random(42))
        again = basic_random_walk("Iced latte", index, BOARDS, 0.4, 1000, random.Random(42))
        self.assertEqual(first, again)
        self.assertEqual(recommendations(first, "Iced latte", 1), ["Cold brew"])
