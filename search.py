"""Maze state transitions for AI101 search exercises."""

from collections import deque


def neighbors(maze, state):
    """Return open neighboring states in Up, Down, Left, Right order."""
    row, col = state

    directions = (
        (-1, 0),   # Up
        (1, 0),    # Down
        (0, -1),   # Left
        (0, 1),    # Right
    )

    valid_neighbors = []

    for row_change, col_change in directions:
        next_row = row + row_change
        next_col = col + col_change

        if not 0 <= next_row < len(maze):
            continue

        if not 0 <= next_col < len(maze[next_row]):
            continue

        if maze[next_row][next_col] not in (".", "S", "G"):
            continue

        valid_neighbors.append((next_row, next_col))

    return valid_neighbors


def bfs(maze):
    """Return (path, explored, max_frontier) using breadth-first search.

    The maze is a (grid, start, goal) tuple.
    A successful path includes both endpoints.
    An unreachable goal produces a path of None.
    """
    grid, start, goal = maze

    frontier = deque([start])
    visited = {start}
    parents = {start: None}

    explored = 0
    max_frontier = 1

    while frontier:
        state = frontier.popleft()
        explored += 1

        # Count the goal when removed, without expanding it.
        if state == goal:
            path = []
            current = goal

            # Follow first-discovery links back to the start.
            while current is not None:
                path.append(current)
                current = parents[current]

            path.reverse()

            return path, explored, max_frontier

        for next_state in neighbors(grid, state):
            if next_state in visited:
                continue

            # Register discovery before adding to the queue.
            visited.add(next_state)
            parents[next_state] = state
            frontier.append(next_state)

            max_frontier = max(
                max_frontier, len(frontier)
            )

    return None, explored, max_frontier



def dfs(maze):
    """Return (path, explored, max_frontier) using depth-first search.

    The maze is a (grid, start, goal) tuple.
    A successful path includes both endpoints.
    An unreachable goal produces a path of None.
    """
    grid, start, goal = maze

    frontier = [start]
    visited = {start}
    parents = {start: None}

    explored = 0
    max_frontier = 1

    while frontier:
        state = frontier.pop()
        explored += 1

        # Count the goal when removed, without expanding it.
        if state == goal:
            path = []
            current = goal

            # Follow first-discovery links back to the start.
            while current is not None:
                path.append(current)
                current = parents[current]

            path.reverse()

            return path, explored, max_frontier

        # Preserve natural neighbor insertion order.
        # The newest eligible neighbor is removed first.
        for next_state in neighbors(grid, state):
            if next_state in visited:
                continue

            # Register discovery before adding to the stack.
            visited.add(next_state)
            parents[next_state] = state
            frontier.append(next_state)

            max_frontier = max(
                max_frontier, len(frontier)
            )

    return None, explored, max_frontier
