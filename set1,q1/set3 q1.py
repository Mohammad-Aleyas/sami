"""
SET 3 - Question 1:
Write a Python program to implement Hill Climbing Search for finding the maximum value
of a mathematical function. Display the states visited during the search.
"""

def objective_function(x):
    # Parabola with maximum at x = 3 -> f(3) = 25
    return -(x - 3) ** 2 + 25

def hill_climbing(start_x, step_size=0.5, max_iter=100):
    current_x = start_x
    current_val = objective_function(current_x)
    visited = [(current_x, current_val)]

    for _ in range(max_iter):
        neighbors = [current_x - step_size, current_x + step_size]
        best_x = current_x
        best_val = current_val

        for nx in neighbors:
            val = objective_function(nx)
            if val > best_val:
                best_val = val
                best_x = nx

        if best_val <= current_val:
            break

        current_x, current_val = best_x, best_val
        visited.append((current_x, current_val))

    return current_x, current_val, visited

if __name__ == "__main__":
    best_x, max_val, history = hill_climbing(start_x=0.0, step_size=0.5)
    print("States visited (x, f(x)):")
    for state in history:
        print(f"  x = {state[0]:.2f}, f(x) = {state[1]:.2f}")
    print(f"\nMaximum found at x = {best_x:.2f} with value f(x) = {max_val:.2f}")
