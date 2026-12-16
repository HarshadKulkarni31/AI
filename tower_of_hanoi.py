
from collections import deque   #use to implement queue

pegs = ["A", "B", "C"]

start = ((3, 2, 1), (), ())
goal = ((), (), (3, 2, 1))

queue = deque([(start, [])])
visited = {start}

while queue:
    state, path = queue.popleft()

    if state == goal:
        print("Solution Found!")
        for i, move in enumerate(path, 1):
            print("Step", i, ":", move)
        print("Total Moves:", len(path))
        break

    for source in range(3):
        if not state[source]:
            continue

        for target in range(3):
            if source == target:
                continue

            disk = state[source][-1]

            if state[target] and state[target][-1] < disk:
                continue

            new_state = [list(rod) for rod in state]
            new_state[source].pop()
            new_state[target].append(disk)

            new_state = tuple(tuple(rod) for rod in new_state)

            if new_state not in visited:
                visited.add(new_state)

                move = f"Move disk {disk} from {pegs[source]} to {pegs[target]}"
                queue.append((new_state, path + [move]))
