
import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Manhattan Distance
def heuristic(state):
    total = 0

    for i, tile in enumerate(state):
        if tile != 0:
            target = goal.index(tile)
            total += abs(i//3 - target//3) + abs(i%3 - target%3)

    return total

# Initialize A*
frontier = [(heuristic(start), 0, start)]
cost = {start: 0}
parent = {start: None}

while frontier:
    f, g, state = heapq.heappop(frontier)

    if g != cost[state]:
        continue

    if state == goal:
        break

    blank = state.index(0)
    r, c = divmod(blank, 3)

    for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
        nr, nc = r+dr, c+dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            nxt = nr*3 + nc

            board = list(state)
            board[blank], board[nxt] = board[nxt], board[blank]
            neighbor = tuple(board)

            new_g = g+1

            if new_g < cost.get(neighbor, float("inf")):
                cost[neighbor] = new_g
                parent[neighbor] = state
                heapq.heappush(frontier, (new_g + heuristic(neighbor), new_g, neighbor))

# Display solution
if goal in parent:
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    print("Solution found! Moves:", len(path)-1)

    for step, state in enumerate(path):
        print("Step", step)
        for i in range(0, 9, 3):
            print(*("_" if n == 0 else n for n in state[i:i+3]))
else:
    print("No solution found.")
