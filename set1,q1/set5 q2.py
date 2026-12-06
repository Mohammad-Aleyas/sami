"""
SET 5 - Question 2:
Write a Python program to implement the Traveling Salesman Problem using a Genetic Algorithm.
Display the shortest route obtained.
"""

import random

dist_matrix = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
CITIES = ['A', 'B', 'C', 'D']

def route_distance(route):
    total = 0
    for i in range(len(route)):
        u = route[i]
        v = route[(i + 1) % len(route)]
        total += dist_matrix[u][v]
    return total

def ordered_crossover(p1, p2):
    a, b = sorted(random.sample(range(len(p1)), 2))
    child = [-1] * len(p1)
    child[a:b] = p1[a:b]
    fill = [x for x in p2 if x not in child]
    idx = 0
    for i in range(len(child)):
        if child[i] == -1:
            child[i] = fill[idx]
            idx += 1
    return child

def ga_tsp(pop_size=20, generations=60):
    random.seed(7)
    n = len(CITIES)
    population = [random.sample(range(n), n) for _ in range(pop_size)]

    for _ in range(generations):
        population.sort(key=route_distance)
        next_gen = population[:4]
        while len(next_gen) < pop_size:
            p1, p2 = random.sample(population[:10], 2)
            child = ordered_crossover(p1, p2)
            if random.random() < 0.2:
                i, j = random.sample(range(n), 2)
                child[i], child[j] = child[j], child[i]
            next_gen.append(child)
        population = next_gen

    best = min(population, key=route_distance)
    return best, route_distance(best)

if __name__ == "__main__":
    best_route, min_dist = ga_tsp()
    named_route = [CITIES[i] for i in best_route] + [CITIES[best_route[0]]]
    print("Shortest Route:", " -> ".join(named_route))
    print("Total Distance:", min_dist)
