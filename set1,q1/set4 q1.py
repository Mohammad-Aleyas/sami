"""
SET 4 - Question 1:
Write a Python program to implement Greedy Best First Search for a given weighted graph
using a heuristic value for each node.
"""

import heapq

def greedy_best_first_search(graph, heuristics, start, goal):
    pq = [(heuristics[start], start, [start])]
    visited = set()

    while pq:
        h, current, path = heapq.heappop(pq)
        if current == goal:
            return path
        if current in visited:
            continue
        visited.add(current)

        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                heapq.heappush(pq, (heuristics[neighbor], neighbor, path + [neighbor]))
    return None

if __name__ == "__main__":
    graph = {
        'S': [('A', 4), ('B', 2)],
        'A': [('C', 5), ('D', 10)],
        'B': [('E', 3)],
        'C': [('G', 4)],
        'D': [('G', 1)],
        'E': [('D', 4)],
        'G': []
    }
    heuristics = {'S': 7, 'A': 6, 'B': 4, 'C': 3, 'D': 1, 'E': 2, 'G': 0}
    path = greedy_best_first_search(graph, heuristics, 'S', 'G')
    print("Greedy Best-First Path:", " -> ".join(path))
