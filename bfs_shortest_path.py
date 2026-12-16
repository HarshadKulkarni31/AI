
from collections import deque

grid = [
    ["S", ".", "#", "."],
    [".", ".", "#", "."],
    ["#", ".", ".", "."],
    [".", "#", ".", "G"]
]

start, goal = (0, 0), (3, 3)
queue = deque([[start]])
visited = {start}

moves = [(0,1), (1,0), (0,-1), (-1,0)]

while queue:
    path = queue.popleft()
    r, c = path[-1]

    if (r, c) == goal:
        print("Shortest path:", path)
        print("Total moves:", len(path)-1)

        for r, c in path:
            if grid[r][c] == ".":
                grid[r][c] = "*"

        print("Path on grid:")
        for row in grid:
            print(" ".join(row))
        break

    for dr, dc in moves:
        nr, nc = r+dr, c+dc

        if 0 <= nr < 4 and 0 <= nc < 4:
            if grid[nr][nc] != "#" and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(path + [(nr, nc)])

else:
    print("No path found.")
