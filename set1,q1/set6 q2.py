"""
SET 6 - Question 2:
Write a Python program to implement Beam Search for a given state-space graph.
Display the best path obtained for a specified beam width.
"""

def beam_search(graph, heuristics, start, goal, beam_width=2):
    beam = [(heuristics[start], [start])]

    while beam:
        candidates = []
        for _, path in beam:
            curr = path[-1]
            if curr == goal:
                return path
            for neighbor in graph.get(curr, []):
                if neighbor not in path:
                    candidates.append((heuristics[neighbor], path + [neighbor]))

        if not candidates:
            break
        candidates.sort(key=lambda x: x[0])
        beam = candidates[:beam_width]

    return None

if __name__ == "__main__":
    graph = {
        'A': ['B', 'C', 'D'],
        'B': ['E', 'F'],
        'C': ['G'],
        'D': ['H'],
        'E': ['I'],
        'F': ['I'],
        'G': ['I'],
        'H': ['I'],
        'I': []
    }
    heuristics = {'A': 6, 'B': 4, 'C': 3, 'D': 5, 'E': 3, 'F': 2, 'G': 1, 'H': 4, 'I': 0}
    path = beam_search(graph, heuristics, 'A', 'I', beam_width=2)
    print("Best Path (Beam Width = 2):", " -> ".join(path))
