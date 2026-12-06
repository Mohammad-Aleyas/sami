"""
SET 9 - Question 1:
Write a Python program to implement the 15-Puzzle problem using A* Search.
Use Manhattan Distance as the heuristic function.
"""

import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0)

def manhattan(state):
    dist = 0
    for idx, val in enumerate(state):
        if val != 0:
            r, c = divmod(idx, 4)
            gr, gc = divmod(val - 1, 4)
            dist += abs(r - gr) + abs(c - gc)
    return dist

def get_neighbors(state):
    neighbors = []
    idx = state.index(0)
    r, c = divmod(idx, 4)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 4 and 0 <= nc < 4:
            n_idx = nr * 4 + nc
            lst = list(state)
            lst[idx], lst[n_idx] = lst[n_idx], lst[idx]
            neighbors.append(tuple(lst))
    return neighbors

def a_star_15_puzzle(start):
    pq = [(manhattan(start), 0, start, [start])]
    visited = {start: 0}

    while pq:
        f, g, curr, path = heapq.heappop(pq)
        if curr == GOAL:
            return path
        for nxt in get_neighbors(curr):
            new_g = g + 1
            if nxt not in visited or new_g < visited[nxt]:
                visited[nxt] = new_g
                heapq.heappush(pq, (new_g + manhattan(nxt), new_g, nxt, path + [nxt]))
    return None

if __name__ == "__main__":
    start_state = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 0, 12, 13, 14, 11, 15)
    sol = a_star_15_puzzle(start_state)
    print(f"15-Puzzle solved in {len(sol) - 1} moves.")
    print("Final State:", sol[-1])
