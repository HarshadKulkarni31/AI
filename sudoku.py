
grid = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]


# Find valid numbers for an empty cell
def candidates(board, r, c):
    used = set(board[r])
    
    for i in range(9):
        used.add(board[i][c])

    br = (r // 3) * 3
    bc = (c // 3) * 3

    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            used.add(board[i][j])

    return set(range(1, 10)) - used


# Constraint propagation
def propagate(board):
    changed = True

    while changed:
        changed = False

        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    possible = candidates(board, r, c)

                    if len(possible) == 0:
                        return False

                    if len(possible) == 1:
                        board[r][c] = possible.pop()
                        changed = True

    return True


# Backtracking
def solve(board):

    if not propagate(board):
        return False

    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                possible = candidates(board, r, c)

                for num in possible:
                    new_board = [row[:] for row in board]
                    new_board[r][c] = num

                    if solve(new_board):
                        for i in range(9):
                            board[i] = new_board[i]
                        return True

                return False

    return True


# Solve and print Sudoku
if solve(grid):
    print("Solved Sudoku:")
    for row in grid:
        print(row)
else:
    print("No solution exists.")
