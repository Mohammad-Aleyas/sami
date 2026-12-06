"""
SET 8 - Question 1:
Write a Python program to implement A* Search for a 2D grid pathfinding problem.
The program should avoid obstacles and find the shortest path from the start position to the goal position.
"""

import heapq

def a_star_grid(grid, start, goal):
    rows, cols = len(grid), len(grid[0])

    def h(pos):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    pq = [(h(start), 0, start, [start])]
    visited = set()

    while pq:
        f, g, curr, path = heapq.heappop(pq)
        if curr == goal:
            return path
        if curr in visited:
            continue
        visited.add(curr)

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = curr[0] + dr, curr[1] + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                if (nr, nc) not in visited:
                    new_g = g + 1
                    heapq.heappush(pq, (new_g + h((nr, nc)), new_g, (nr, nc), path + [(nr, nc)]))
    return None

if __name__ == "__main__":
    grid = [
        [0, 0, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 0],
        [0, 1, 1, 0]
    ]
    path = a_star_grid(grid, (0, 0), (3, 3))
    print("Shortest A* Grid Path:", path)
