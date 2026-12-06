"""
SET 7 - Question 2:
Write a Python program to implement a Tic-Tac-Toe game using Minimax with Alpha-Beta Pruning.
Display the best move selected by the AI.
"""

import math

def check_winner(board):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    return 'Draw' if ' ' not in board else None

def alphabeta(board, depth, alpha, beta, is_max):
    winner = check_winner(board)
    if winner == 'X': return 10 - depth
    if winner == 'O': return depth - 10
    if winner == 'Draw': return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = max(best, alphabeta(board, depth + 1, alpha, beta, False))
                board[i] = ' '
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = min(best, alphabeta(board, depth + 1, alpha, beta, True))
                board[i] = ' '
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best

def find_best_move(board):
    best_val = -math.inf
    best_move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            move_val = alphabeta(board, 0, -math.inf, math.inf, False)
            board[i] = ' '
            if move_val > best_val:
                best_val = move_val
                best_move = i
    return best_move

if __name__ == "__main__":
    board = [
        'X', 'O', 'X',
        'O', 'O', ' ',
        ' ', ' ', ' '
    ]
    move = find_best_move(board)
    print(f"Best move for AI ('X'): Index {move} (Row {move//3}, Col {move%3})")
