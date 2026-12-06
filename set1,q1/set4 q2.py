"""
SET 4 - Question 2:
Write a Python program to implement the Knapsack Problem using a Genetic Algorithm.
Display the selected items and maximum fitness value.
"""

import random

weights = [2, 3, 4, 5, 9]
values = [3, 4, 8, 8, 10]
CAPACITY = 15
NUM_ITEMS = len(weights)

def fitness(chrom):
    total_w = sum(w * g for w, g in zip(weights, chrom))
    total_v = sum(v * g for v, g in zip(values, chrom))
    return total_v if total_w <= CAPACITY else 0

def genetic_knapsack(pop_size=20, generations=50):
    random.seed(10)
    population = [[random.randint(0, 1) for _ in range(NUM_ITEMS)] for _ in range(pop_size)]

    for _ in range(generations):
        population.sort(key=fitness, reverse=True)
        next_gen = population[:4]
        while len(next_gen) < pop_size:
            p1, p2 = random.sample(population[:10], 2)
            point = random.randint(1, NUM_ITEMS - 1)
            child = p1[:point] + p2[point:]
            if random.random() < 0.2:
                idx = random.randint(0, NUM_ITEMS - 1)
                child[idx] ^= 1
            next_gen.append(child)
        population = next_gen

    best = max(population, key=fitness)
    return best, fitness(best)

if __name__ == "__main__":
    best_chrom, max_val = genetic_knapsack()
    selected = [i + 1 for i, gene in enumerate(best_chrom) if gene == 1]
    total_weight = sum(weights[i - 1] for i in selected)
    print("Best Chromosome:", best_chrom)
    print("Selected Item Indices (1-based):", selected)
    print(f"Total Weight: {total_weight}/{CAPACITY}")
    print("Maximum Fitness (Value):", max_val)
