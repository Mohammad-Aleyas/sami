"""
SET 1 - Question 2:
Write a Python program to solve the 4-Queens problem using the Backtracking technique.
Display all possible solutions.
"""

def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve_n_queens(n=4):
    solutions = []
    board = [-1] * n

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1

    backtrack(0)
    return solutions

if __name__ == "__main__":
    sols = solve_n_queens(4)
    print(f"Total solutions for 4-Queens: {len(sols)}\n")
    for idx, sol in enumerate(sols, 1):
        print(f"Solution {idx}:")
        for r in range(4):
            line = ["Q" if sol[r] == c else "." for c in range(4)]
            print(" ".join(line))
        print()
