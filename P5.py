
from heapq import heappush, heappop

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Heuristic function
def heuristic(state):
    count = 0

    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1

    return count


def solve(start):

    pq = []
    heappush(pq, (heuristic(start), start, []))

    visited = set()

    while pq:

        cost, state, path = heappop(pq)

        if state in visited:
            continue

        visited.add(state)
        path = path + [state]

        if state == goal:
            return path

        zero = state.index(0)
        row, col = divmod(zero, 3)

        moves = [(-1, 0), (1, 0),
                 (0, -1), (0, 1)]

        for dr, dc in moves:

            r = row + dr
            c = col + dc

            if 0 <= r < 3 and 0 <= c < 3:

                new_zero = r * 3 + c
                new_state = list(state)

                new_state[zero], new_state[new_zero] = (
                    new_state[new_zero], new_state[zero]
                )

                new_state = tuple(new_state)

                if new_state not in visited:
                    heappush(
                        pq,
                        (len(path) + heuristic(new_state),
                         new_state, path)
                    )

    return None


result = solve(start)

if result:
    print("Solution Found:")
    for state in result:
        print(state[:3])
        print(state[3:6])
        print(state[6:])
        print()
else:
    print("No Solution")
