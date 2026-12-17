
# Initial configuration
on = {
    "A": "Table",
    "B": "Table",
    "C": "Table"
}

# Goal configuration
goal = {
    "A": "Table",
    "B": "A",
    "C": "B"
}

# Find clear blocks
def clear_blocks():
    clear = set(on.keys())

    for block in on:
        if on[block] != "Table":
            clear.discard(on[block])

    return clear


# Move a block
def move(block, destination):

    if block not in clear_blocks():
        return False

    if destination != "Table" and destination not in clear_blocks():
        return False

    on[block] = destination
    print("Move", block, "onto", destination)
    return True


# Goal Stack Planning
stack = list(goal.items())

while stack:
    block, destination = stack.pop()

    if on[block] == destination:
        continue

    if destination == "Table":
        move(block, "Table")
    else:
        # First achieve the support block's position
        if on[destination] != goal[destination]:
            stack.append((block, destination))
            stack.append((destination, goal[destination]))
        else:
            move(block, destination)


print("\nFinal configuration:")
for block in on:
    print(block, "on", on[block])
