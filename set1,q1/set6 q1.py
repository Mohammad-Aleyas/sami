"""
SET 6 - Question 1:
Write a Python program to implement Constraint Satisfaction Problem (CSP) for a Sudoku puzzle.
Solve the Sudoku using backtracking.
"""

def is_valid(grid, r, c, num):
    if num in grid[r]:
        return False
    if any(grid[i][c] == num for i in range(9)):
        return False
    sr, sc = 3 * (r // 3), 3 * (c // 3)
    for i in range(sr, sr + 3):
        for j in range(sc, sc + 3):
            if grid[i][j] == num:
                return False
    return True

def solve_sudoku(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                for num in range(1, 10):
                    if is_valid(grid, r, c, num):
                        grid[r][c] = num
                        if solve_sudoku(grid):
                            return True
                        grid[r][c] = 0
                return False
    return True

if __name__ == "__main__":
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    if solve_sudoku(puzzle):
        print("Solved Sudoku:")
        for row in puzzle:
            print(" ".join(map(str, row)))
