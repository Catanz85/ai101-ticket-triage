"""Maze state transitions for AI101 search exercises."""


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
