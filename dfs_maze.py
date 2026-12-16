
maze = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"]
]

rows, cols = len(maze), len(maze[0])
visited = set()
path = []

def dfs(r, c):

    # Check boundaries
    if not (0 <= r < rows and 0 <= c < cols):
        return False

    # Check wall or visited cell
    if maze[r][c] == "#" or (r, c) in visited:
        return False

    visited.add((r, c))
    path.append((r, c))
    print("Visiting:", (r, c))

    # Check whether goal is reached
    if maze[r][c] == "G":
        return True

    # Move Right, Down, Left, Up
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        if dfs(r + dr, c + dc):
            return True

    # Backtracking
    print("Backtracking from:", (r, c))
    path.pop()
    return False


if dfs(0, 0):
    print("Path found:", path)
    print("Total moves:", len(path) - 1)

    for r, c in path:
        if maze[r][c] == ".":
            maze[r][c] = "*"

    print("Final maze:")
    for row in maze:
        print(" ".join(row))
else:
    print("No path found.")
