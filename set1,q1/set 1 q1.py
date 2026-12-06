"""
SET 1 - Question 1:
Write a Python program to implement Iterative Deepening Depth First Search (IDDFS)
for a given state-space graph. Display the path from the initial node to the goal node.
"""

def dls(graph, current, goal, limit, path):
    if current == goal:
        return path
    if limit <= 0:
        return None
    for neighbor in graph.get(current, []):
        if neighbor not in path:
            result = dls(graph, neighbor, goal, limit - 1, path + [neighbor])
            if result is not None:
                return result
    return None

def iddfs(graph, start, goal, max_depth):
    for depth in range(max_depth + 1):
        path = dls(graph, start, goal, depth, [start])
        if path is not None:
            return path, depth
    return None, -1

if __name__ == "__main__":
    state_space = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F', 'G'],
        'D': [],
        'E': ['H'],
        'F': [],
        'G': [],
        'H': []
    }
    start_node = 'A'
    goal_node = 'H'
    solution_path, found_depth = iddfs(state_space, start_node, goal_node, max_depth=5)
    if solution_path:
        print(f"Goal '{goal_node}' found at depth {found_depth}.")
        print("Path:", " -> ".join(solution_path))
    else:
        print("Goal not reachable within max depth.")
