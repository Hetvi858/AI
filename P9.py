
from itertools import permutations

# Distance matrix
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

cities = ['A', 'B', 'C', 'D']

start = 0

min_distance = float('inf')
best_route = None

# Generate all possible routes
for route in permutations(range(1, len(cities))):

    current_route = (start,) + route + (start,)

    total_distance = 0

    for i in range(len(current_route) - 1):

        total_distance += distance[
            current_route[i]
        ][
            current_route[i + 1]
        ]

    if total_distance < min_distance:

        min_distance = total_distance
        best_route = current_route

# Display result
print("Best Route:")

for city in best_route:
    print(cities[city], end=" ")

print("\nMinimum Distance:", min_distance)
