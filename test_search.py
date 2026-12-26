"""Verification of AI101 maze state transitions."""

import unittest
from unittest.mock import patch

from maze import load_maze
from search import bfs, dfs, neighbors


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


class TestBFS(unittest.TestCase):
    """Verify breadth-first search and its measurement contract."""

    def test_bfs_01_official_maze_reachable(self):
        path, explored, maximum = bfs(load_maze())

        self.assertIsInstance(path, list)
        self.assertGreater(len(path), 0)
        self.assertGreater(explored, 0)
        self.assertGreaterEqual(maximum, 1)

    def test_bfs_02_official_endpoints(self):
        maze = load_maze()
        grid, start, goal = maze

        path, _, _ = bfs(maze)

        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)

    def test_bfs_03_legal_consecutive_moves(self):
        maze = load_maze()
        grid, start, goal = maze

        path, _, _ = bfs(maze)

        for current, following in zip(path, path[1:]):
            with self.subTest(
                current=current,
                following=following,
            ):
                self.assertIn(
                    following,
                    neighbors(grid, current),
                )

                distance = (
                    abs(current[0] - following[0])
                    + abs(current[1] - following[1])
                )

                self.assertEqual(distance, 1)

    def test_bfs_04_official_shortest_length(self):
        path, _, _ = bfs(load_maze())

        self.assertEqual(len(path) - 1, 21)
        self.assertEqual(len(path), 22)

    def test_bfs_05_unreachable_goal(self):
        maze = (
            ["S.#", "..#", "##G"],
            (0, 0),
            (2, 2),
        )

        path, explored, maximum = bfs(maze)

        self.assertIsNone(path)
        self.assertEqual(explored, 4)
        self.assertEqual(maximum, 2)

    def test_bfs_06_narrow_corridor(self):
        maze = (
            ["S...G"],
            (0, 0),
            (0, 4),
        )

        path, explored, maximum = bfs(maze)

        self.assertEqual(
            path,
            [
                (0, 0),
                (0, 1),
                (0, 2),
                (0, 3),
                (0, 4),
            ],
        )

        self.assertEqual(len(path) - 1, 4)
        self.assertEqual(explored, 5)
        self.assertEqual(maximum, 1)

    def test_bfs_07_cyclic_maze(self):
        maze = (
            ["S..", "...", "..G"],
            (0, 0),
            (2, 2),
        )

        path, explored, maximum = bfs(maze)

        self.assertEqual(len(path) - 1, 4)
        self.assertEqual(explored, 9)
        self.assertEqual(maximum, 3)

    def test_bfs_08_deterministic_parent_selection(self):
        maze = (
            ["S..", "...", "..G"],
            (0, 0),
            (2, 2),
        )

        path, _, _ = bfs(maze)

        self.assertEqual(
            path,
            [
                (0, 0),
                (1, 0),
                (2, 0),
                (2, 1),
                (2, 2),
            ],
        )

    def test_bfs_09_start_equals_goal(self):
        maze = (
            ["S"],
            (0, 0),
            (0, 0),
        )

        self.assertEqual(
            bfs(maze),
            ([(0, 0)], 1, 1),
        )

    def test_bfs_10_goal_removal_not_discovery(self):
        maze = (
            ["SG", ".."],
            (0, 0),
            (0, 1),
        )

        path, explored, maximum = bfs(maze)

        self.assertEqual(path, [(0, 0), (0, 1)])
        self.assertEqual(explored, 3)
        self.assertEqual(maximum, 2)

    def test_bfs_11_input_preservation(self):
        maze = load_maze()
        grid, start, goal = maze

        original = (grid.copy(), start, goal)

        bfs(maze)

        self.assertEqual(maze, original)

    def test_bfs_12_repeated_execution_consistency(self):
        maze = load_maze()

        first = bfs(maze)
        second = bfs(maze)
        third = bfs(maze)

        self.assertEqual(first, second)
        self.assertEqual(second, third)
        self.assertIsNot(first[0], second[0])

    def test_bfs_13_return_structure(self):
        result = bfs(load_maze())

        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 3)

        path, explored, maximum = result

        self.assertIsInstance(path, list)
        self.assertIs(type(explored), int)
        self.assertIs(type(maximum), int)

        for state in path:
            with self.subTest(state=state):
                self.assertIsInstance(state, tuple)
                self.assertEqual(len(state), 2)
                self.assertIs(type(state[0]), int)
                self.assertIs(type(state[1]), int)

    def test_bfs_14_no_repeated_path_states(self):
        path, _, _ = bfs(load_maze())

        self.assertEqual(
            len(path),
            len(set(path)),
        )

    def test_bfs_15_frontier_accounting(self):
        maze = (
            ["S..", "...", "..G"],
            (0, 0),
            (2, 2),
        )

        path, explored, maximum = bfs(maze)

        # Manually traced queue sizes, including initialization.
        expected_queue_sizes = (
            1, 2, 3, 3, 3, 3, 2, 2, 1, 0
        )

        self.assertEqual(
            maximum,
            max(expected_queue_sizes),
        )

        self.assertEqual(
            explored,
            len(expected_queue_sizes) - 1,
        )

        self.assertEqual(len(path) - 1, 4)


class TestDFS(unittest.TestCase):
    """Verify iterative DFS and controlled BFS comparisons."""

    def setUp(self):
        self.official = load_maze()

        self.counterexample = (
            ["S..", ".#.", "G.."],
            (0, 0),
            (2, 0),
        )

    def verify_path(self, maze, path):
        grid, start, goal = maze

        self.assertIsInstance(path, list)
        self.assertGreaterEqual(len(path), 1)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)

        for state in path:
            self.assertIsInstance(state, tuple)
            self.assertEqual(len(state), 2)

            row, col = state

            self.assertGreaterEqual(row, 0)
            self.assertLess(row, len(grid))
            self.assertGreaterEqual(col, 0)
            self.assertLess(col, len(grid[row]))
            self.assertIn(grid[row][col], ".SG")

        for current, following in zip(path, path[1:]):
            self.assertIn(
                following,
                neighbors(grid, current),
            )

            distance = (
                abs(current[0] - following[0])
                + abs(current[1] - following[1])
            )

            self.assertEqual(distance, 1)

    def test_dfs_01_official_maze_reachable(self):
        path, explored, maximum = dfs(self.official)

        self.assertIsNotNone(path)
        self.assertGreater(explored, 0)
        self.assertGreater(maximum, 0)

    def test_dfs_02_correct_endpoints(self):
        _, start, goal = self.official
        path, _, _ = dfs(self.official)

        self.assertIsNotNone(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)

    def test_dfs_03_legal_consecutive_moves(self):
        for maze in (self.official, self.counterexample):
            with self.subTest(start=maze[1], goal=maze[2]):
                path, _, _ = dfs(maze)
                self.verify_path(maze, path)

    def test_dfs_04_return_structure(self):
        result = dfs(self.official)

        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 3)

        path, explored, maximum = result

        self.assertIsInstance(path, list)
        self.assertIs(type(explored), int)
        self.assertIs(type(maximum), int)

        for state in path:
            self.assertIsInstance(state, tuple)
            self.assertEqual(len(state), 2)

            for coordinate in state:
                self.assertIs(type(coordinate), int)

    def test_dfs_05_unreachable_goal(self):
        maze = (
            ["S.#", "..#", "##G"],
            (0, 0),
            (2, 2),
        )

        reachable = {
            (0, 0), (0, 1),
            (1, 0), (1, 1),
        }

        with patch(
            "search.neighbors",
            wraps=neighbors,
        ) as observed:
            path, explored, maximum = dfs(maze)

        expanded = [
            call.args[1]
            for call in observed.call_args_list
        ]

        self.assertIsNone(path)
        self.assertEqual(set(expanded), reachable)
        self.assertEqual(len(expanded), len(reachable))
        self.assertEqual(explored, len(reachable))
        self.assertGreaterEqual(maximum, 1)
        self.assertLessEqual(maximum, len(reachable))

    def test_dfs_06_start_equals_goal(self):
        start = (0, 0)
        maze = (["S"], start, start)

        with patch(
            "search.neighbors",
            wraps=neighbors,
        ) as observed:
            path, explored, maximum = dfs(maze)

        self.assertEqual(path, [start])
        self.assertEqual(len(path) - 1, 0)
        self.assertEqual(explored, 1)
        self.assertEqual(maximum, 1)
        observed.assert_not_called()

    def test_dfs_07_cycle_expansion_protection(self):
        maze = (
            ["S..", "...", "..G"],
            (0, 0),
            (2, 2),
        )

        with patch(
            "search.neighbors",
            wraps=neighbors,
        ) as observed:
            path, explored, maximum = dfs(maze)

        expanded = [
            call.args[1]
            for call in observed.call_args_list
        ]

        self.verify_path(maze, path)

        self.assertEqual(
            len(expanded),
            len(set(expanded)),
        )

        self.assertNotIn(maze[2], expanded)
        self.assertEqual(explored, len(expanded) + 1)
        self.assertLessEqual(explored, 9)
        self.assertGreaterEqual(maximum, 1)
        self.assertLessEqual(maximum, 9)

    def test_dfs_08_deterministic_lifo_order(self):
        maze = self.counterexample
        grid, start, _ = maze

        initial_neighbors = neighbors(grid, start)

        self.assertGreater(len(initial_neighbors), 1)

        with patch(
            "search.neighbors",
            wraps=neighbors,
        ) as observed:
            dfs(maze)

        expanded = [
            call.args[1]
            for call in observed.call_args_list
        ]

        self.assertGreaterEqual(len(expanded), 2)
        self.assertEqual(expanded[0], start)
        self.assertEqual(
            expanded[1],
            initial_neighbors[-1],
        )

        self.assertNotEqual(
            expanded[1],
            initial_neighbors[0],
        )

    def test_dfs_09_parent_chain_validity(self):
        maze = (
            ["S..", "...", "G.."],
            (0, 0),
            (2, 0),
        )

        grid, start, goal = maze

        with patch(
            "search.neighbors",
            wraps=neighbors,
        ) as observed:
            path, _, _ = dfs(maze)

        self.verify_path(maze, path)

        parents = {start: None}

        for call in observed.call_args_list:
            state = call.args[1]

            for candidate in neighbors(grid, state):
                if candidate not in parents:
                    parents[candidate] = state

        self.assertIn(goal, parents)

        reconstructed = []
        current = goal

        while current is not None:
            self.assertNotIn(current, reconstructed)
            reconstructed.append(current)
            current = parents[current]

        reconstructed.reverse()

        self.assertEqual(path, reconstructed)
        self.assertEqual(len(path), len(set(path)))

    def test_dfs_10_non_shortest_counterexample(self):
        maze = self.counterexample

        bfs_path, _, _ = bfs(maze)
        dfs_path, _, _ = dfs(maze)

        self.verify_path(maze, bfs_path)
        self.verify_path(maze, dfs_path)

        self.assertGreater(
            len(dfs_path) - 1,
            len(bfs_path) - 1,
        )

    def test_dfs_11_input_preservation(self):
        grid, start, goal = self.official

        original = (
            grid.copy(),
            start,
            goal,
        )

        dfs(self.official)

        self.assertEqual(self.official, original)

    def test_dfs_12_repeated_execution_consistency(self):
        for maze in (self.official, self.counterexample):
            with self.subTest(start=maze[1], goal=maze[2]):
                first = dfs(maze)
                second = dfs(maze)

                self.assertEqual(first, second)
                self.assertIsNotNone(first[0])
                self.assertIsNot(first[0], second[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
