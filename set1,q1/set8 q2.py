"""
SET 8 - Question 2:
Write a Python program to implement the Missionaries and Cannibals problem using Depth First Search.
Display the sequence of valid states.
"""

def is_valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if m > 0 and m < c:
        return False
    if (3 - m) > 0 and (3 - m) < (3 - c):
        return False
    return True

def dfs_mc(state, goal, visited, path):
    if state == goal:
        return path
    m, c, boat = state
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    for dm, dc in moves:
        if boat == 1:
            nxt = (m - dm, c - dc, 0)
        else:
            nxt = (m + dm, c + dc, 1)
        if is_valid(nxt[0], nxt[1]) and nxt not in visited:
            visited.add(nxt)
            res = dfs_mc(nxt, goal, visited, path + [nxt])
            if res:
                return res
    return None

if __name__ == "__main__":
    start = (3, 3, 1)
    goal = (0, 0, 0)
    solution = dfs_mc(start, goal, {start}, [start])
    print("Valid State Sequence (M_left, C_left, Boat):")
    for step in solution:
        print(" ", step)
