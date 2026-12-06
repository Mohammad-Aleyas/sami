"""
SET 5 - Question 1:
Write a Python program to implement the AO* Search algorithm for a given AND-OR graph.
Display the optimal solution path.
"""

class AOGraph:
    def __init__(self, graph, heuristic):
        self.graph = graph
        self.h = heuristic
        self.solution = {}

    def ao_star(self, node):
        if node not in self.graph or not self.graph[node]:
            return self.h[node]

        min_cost = float('inf')
        best_branch = None

        for branch in self.graph[node]:
            cost = 0
            for child, edge_cost in branch:
                cost += edge_cost + self.ao_star(child)
            if cost < min_cost:
                min_cost = cost
                best_branch = [child for child, _ in branch]

        self.h[node] = min_cost
        self.solution[node] = best_branch
        return min_cost

    def print_solution(self, node):
        if node not in self.solution:
            return node
        children = " AND ".join(self.print_solution(c) for c in self.solution[node])
        return f"{node} -> ({children})"

if __name__ == "__main__":
    and_or_graph = {
        'A': [[('B', 1), ('C', 1)], [('D', 1)]],
        'B': [[('E', 1)], [('F', 1)]],
        'C': [[('G', 1)]],
        'D': [[('H', 1), ('I', 1)]]
    }
    heuristics = {'A': 10, 'B': 4, 'C': 2, 'D': 3, 'E': 2, 'F': 4, 'G': 1, 'H': 3, 'I': 3}

    solver = AOGraph(and_or_graph, heuristics)
    optimal_cost = solver.ao_star('A')
    print("Optimal Cost from A:", optimal_cost)
    print("Optimal Solution Graph:", solver.print_solution('A'))
