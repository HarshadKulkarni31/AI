
# Distance between cities
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

cities = ["A", "B", "C", "D"]
k = 2  # Beam width


# Calculate total route distance
def cost(route):
    total = 0

    for i in range(len(route)):
        total += distance[route[i]][route[(i + 1) % len(route)]]

    return total


# Initial possible routes
beam = [
    [0, 1, 2, 3],
    [0, 2, 1, 3]
]

best_route = min(beam, key=cost)
best_cost = cost(best_route)

visited = {tuple(route) for route in beam}


# Local Beam Search
while True:
    neighbors = []

    for route in beam:
        for i in range(1, 4):
            for j in range(i + 1, 4):

                new_route = route.copy()
                new_route[i], new_route[j] = new_route[j], new_route[i]

                if tuple(new_route) not in visited:
                    visited.add(tuple(new_route))
                    neighbors.append(new_route)

    if not neighbors:
        break

    neighbors.sort(key=cost)

    if cost(neighbors[0]) >= best_cost:
        break

    beam = neighbors[:k]

    best_route = beam[0]
    best_cost = cost(best_route)


# Display result
print("Best route:", end=" ")

for city in best_route:
    print(cities[city], end=" -> ")

print(cities[best_route[0]])
print("Minimum distance:", best_cost)
