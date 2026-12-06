"""
SET 2 - Question 2:
Write a Python program to solve the 8-Puzzle problem using the Best First Search algorithm.
Use the number of misplaced tiles as the heuristic function.
"""

import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def misplaced_tiles(state):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != GOAL[i])

def get_neighbors(state):
    neighbors = []
    idx = state.index(0)
    r, c = divmod(idx, 3)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            n_idx = nr * 3 + nc
            lst = list(state)
            lst[idx], lst[n_idx] = lst[n_idx], lst[idx]
            neighbors.append(tuple(lst))
    return neighbors

def best_first_8_puzzle(start):
    pq = [(misplaced_tiles(start), start, [start])]
    visited = {start}

    while pq:
        h, current, path = heapq.heappop(pq)
        if current == GOAL:
            return path
        for nxt in get_neighbors(current):
            if nxt not in visited:
                visited.add(nxt)
                heapq.heappush(pq, (misplaced_tiles(nxt), nxt, path + [nxt]))
    return None

if __name__ == "__main__":
    initial = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    solution = best_first_8_puzzle(initial)
    print(f"Solved in {len(solution) - 1} moves:\n")
    for step, state in enumerate(solution):
        print(f"Step {step}:")
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
