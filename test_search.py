"""Verification of AI101 maze state transitions."""

import unittest

from maze import load_maze
from search import neighbors


class TestNeighbors(unittest.TestCase):
    """Verify official-maze and supplemental movement behavior."""

    def setUp(self):
        self.maze, self.start, self.goal = load_maze()

        self.fixture = [
            "S..",
            "...",
            "..G",
        ]

    def verify_case(
        self,
        identifier,
        description,
        source,
        maze,
        state,
        expected,
    ):
        """Report and verify an independently predicted result."""
        print()
        print(f"Test: {identifier}")
        print(f"Description: {description}")
        print(f"Maze source: {source}")
        print(f"Input state: {state}")
        print(f"Expected result: {expected}")

        actual = neighbors(maze, state)

        print(f"Actual result: {actual}")

        self.assertEqual(actual, expected)

        return actual

    def test_a01_start_state(self):
        self.assertEqual(self.start, (1, 1))

        self.verify_case(
            "L07-A01",
            "Official start state",
            "Official repository maze",
            self.maze,
            self.start,
            [(2, 1), (1, 2)],
        )

        print("Verification status: PASS")

    def test_a02_upper_corridor(self):
        self.verify_case(
            "L07-A02",
            "Upper corridor and start destination",
            "Official repository maze",
            self.maze,
            (1, 2),
            [(1, 1), (1, 3)],
        )

        print("Verification status: PASS")

    def test_a03_interior_turn(self):
        self.verify_case(
            "L07-A03",
            "Interior turn with blocked neighbors",
            "Official repository maze",
            self.maze,
            (3, 3),
            [(4, 3), (3, 4)],
        )

        print("Verification status: PASS")

    def test_a04_three_way_junction(self):
        self.verify_case(
            "L07-A04",
            "Three-way junction and directional ordering",
            "Official repository maze",
            self.maze,
            (5, 8),
            [(4, 8), (6, 8), (5, 7)],
        )

        print("Verification status: PASS")

    def test_a05_vertical_corridor(self):
        self.verify_case(
            "L07-A05",
            "Vertical corridor with horizontal walls",
            "Official repository maze",
            self.maze,
            (4, 1),
            [(3, 1), (5, 1)],
        )

        print("Verification status: PASS")

    def test_a06_goal_state(self):
        self.assertEqual(self.goal, (11, 10))

        self.verify_case(
            "L07-A06",
            "Official goal state",
            "Official repository maze",
            self.maze,
            self.goal,
            [(10, 10), (11, 9)],
        )

        print("Verification status: PASS")

    def test_b01_upper_left_corner(self):
        self.verify_case(
            "L07-B01",
            "Negative row and column protection",
            "Supplemental 3x3 fixture",
            self.fixture,
            (0, 0),
            [(1, 0), (0, 1)],
        )

        print("Verification status: PASS")

    def test_b02_upper_boundary(self):
        self.verify_case(
            "L07-B02",
            "Upper boundary protection",
            "Supplemental 3x3 fixture",
            self.fixture,
            (0, 1),
            [(1, 1), (0, 0), (0, 2)],
        )

        print("Verification status: PASS")

    def test_b03_left_boundary(self):
        self.verify_case(
            "L07-B03",
            "Left boundary protection",
            "Supplemental 3x3 fixture",
            self.fixture,
            (1, 0),
            [(0, 0), (2, 0), (1, 1)],
        )

        print("Verification status: PASS")

    def test_b04_four_direction_center(self):
        self.verify_case(
            "L07-B04",
            "Complete Up, Down, Left, Right ordering",
            "Supplemental 3x3 fixture",
            self.fixture,
            (1, 1),
            [(0, 1), (2, 1), (1, 0), (1, 2)],
        )

        print("Verification status: PASS")

    def test_b05_lower_right_corner(self):
        self.verify_case(
            "L07-B05",
            "Positive row and column overflow protection",
            "Supplemental 3x3 fixture",
            self.fixture,
            (2, 2),
            [(1, 2), (2, 1)],
        )

        print("Verification status: PASS")

    def test_c01_input_preservation(self):
        original = self.maze.copy()

        self.verify_case(
            "L07-C01",
            "Input maze preservation",
            "Official repository maze",
            self.maze,
            self.start,
            [(2, 1), (1, 2)],
        )

        self.assertEqual(self.maze, original)

        print("Input maze unchanged: True")
        print("Verification status: PASS")

    def test_c02_return_structure(self):
        actual = self.verify_case(
            "L07-C02",
            "List and coordinate tuple structure",
            "Supplemental 3x3 fixture",
            self.fixture,
            (1, 1),
            [(0, 1), (2, 1), (1, 0), (1, 2)],
        )

        self.assertIsInstance(actual, list)

        for coordinate in actual:
            self.assertIsInstance(coordinate, tuple)
            self.assertEqual(len(coordinate), 2)
            self.assertIs(type(coordinate[0]), int)
            self.assertIs(type(coordinate[1]), int)

        print("Return type: list")
        print("Coordinate type: two-element integer tuple")
        print("Verification status: PASS")

    def test_c03_repeated_call_consistency(self):
        expected = [(4, 8), (6, 8), (5, 7)]

        first = self.verify_case(
            "L07-C03",
            "Repeated-call consistency",
            "Official repository maze",
            self.maze,
            (5, 8),
            expected,
        )

        second = neighbors(self.maze, (5, 8))
        third = neighbors(self.maze, (5, 8))

        print(f"Second result: {second}")
        print(f"Third result: {third}")

        self.assertEqual(first, expected)
        self.assertEqual(second, expected)
        self.assertEqual(third, expected)

        print("Repeated results identical: True")
        print("Verification status: PASS")

    def test_c04_goal_destination(self):
        actual = self.verify_case(
            "L07-C04",
            "Movement into the official goal",
            "Official repository maze",
            self.maze,
            (10, 10),
            [(9, 10), (11, 10)],
        )

        self.assertIn(self.goal, actual)

        print(f"Goal destination present: {self.goal}")
        print("Verification status: PASS")


if __name__ == "__main__":
    unittest.main(verbosity=2)
