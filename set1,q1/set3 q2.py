"""
SET 3 - Question 2:
Write a Python program to solve the N-Queens problem using Simulated Annealing.
Display the final board configuration.
"""

import random
import math

def conflicts(state):
    n = len(state)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                count += 1
    return count

def simulated_annealing_n_queens(n=8, temp=100.0, cooling=0.99, max_steps=10000):
    random.seed(42)
    current = [random.randint(0, n - 1) for _ in range(n)]
    curr_cost = conflicts(current)

    for _ in range(max_steps):
        if curr_cost == 0:
            return current
        row = random.randint(0, n - 1)
        col = random.randint(0, n - 1)
        neighbor = current[:]
        neighbor[row] = col
        next_cost = conflicts(neighbor)
        delta = next_cost - curr_cost

        if delta < 0 or random.random() < math.exp(-delta / max(temp, 1e-6)):
            current = neighbor
            curr_cost = next_cost
        temp *= cooling

    return current

if __name__ == "__main__":
    n = 8
    solution = simulated_annealing_n_queens(n)
    print(f"Final Conflicts: {conflicts(solution)}")
    print("Board Configuration:")
    for r in range(n):
        print(" ".join("Q" if solution[r] == c else "." for c in range(n)))
