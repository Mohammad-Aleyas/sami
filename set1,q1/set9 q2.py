"""
SET 9 - Question 2:
Write a Python program to implement a Genetic Algorithm for the 8-Queens problem.
Display the chromosome, fitness value, crossover and mutation operations.
"""

import random

MAX_FITNESS = 28

def fitness(chrom):
    clashes = 0
    for i in range(8):
        for j in range(i + 1, 8):
            if chrom[i] == chrom[j] or abs(chrom[i] - chrom[j]) == abs(i - j):
                clashes += 1
    return MAX_FITNESS - clashes

def crossover(p1, p2):
    pt = random.randint(1, 7)
    return p1[:pt] + p2[pt:], pt

def mutate(chrom):
    idx = random.randint(0, 7)
    val = random.randint(0, 7)
    chrom[idx] = val
    return chrom

if __name__ == "__main__":
    random.seed(12)
    pop = [[random.randint(0, 7) for _ in range(8)] for _ in range(50)]
    sample_p1, sample_p2 = pop[0], pop[1]
    child_demo, cp = crossover(sample_p1, sample_p2)
    print(f"Sample Parent 1: {sample_p1} | Fitness: {fitness(sample_p1)}")
    print(f"Sample Parent 2: {sample_p2} | Fitness: {fitness(sample_p2)}")
    print(f"Crossover at point {cp} -> Child: {child_demo}")
    print(f"After Mutation -> {mutate(child_demo[:])}\n")

    for gen in range(1, 2001):
        pop.sort(key=fitness, reverse=True)
        if fitness(pop[0]) == MAX_FITNESS:
            print(f"Optimal Solution found at Generation {gen}:")
            print(f"Chromosome: {pop[0]} | Fitness: {fitness(pop[0])}/{MAX_FITNESS}")
            break
        next_gen = pop[:10]
        while len(next_gen) < 50:
            p1, p2 = random.sample(pop[:20], 2)
            c, _ = crossover(p1, p2)
            if random.random() < 0.3:
                c = mutate(c)
            next_gen.append(c)
        pop = next_gen
