"""
SET 7 - Question 1:
Write a Python program to implement the Water Jug problem using Breadth First Search.
Use 5-litre and 3-litre jugs and obtain exactly 4 litres of water.
"""

from collections import deque

def water_jug_bfs(cap1=5, cap2=3, target=4):
    start = (0, 0)
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        (x, y), path = queue.popleft()
        if x == target or y == target:
            return path

        next_states = [
            (cap1, y),
            (x, cap2),
            (0, y),
            (x, 0),
            (x - min(x, cap2 - y), y + min(x, cap2 - y)),
            (x + min(y, cap1 - x), y - min(y, cap1 - x))
        ]

        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [state]))
    return None

if __name__ == "__main__":
    steps = water_jug_bfs(5, 3, 4)
    print("Steps (5L Jug, 3L Jug):")
    for s in steps:
        print(" ", s)
