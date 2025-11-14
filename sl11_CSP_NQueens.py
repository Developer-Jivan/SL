def is_safe(board, row, col, n, cols, diag1, diag2):
    return not (cols[col] or diag1[row + col] or diag2[row - col + n - 1])

def solve_n_queens_util(row, n, board, cols, diag1, diag2):
    if row == n:
        return True
    for col in range(n):
        if is_safe(board, row, col, n, cols, diag1, diag2):
            board[row][col] = 'Q'
            cols[col] = True
            diag1[row + col] = True
            diag2[row - col + n - 1] = True
            if solve_n_queens_util(row + 1, n, board, cols, diag1, diag2):
                return True
            board[row][col] = '.'
            cols[col] = False
            diag1[row + col] = False
            diag2[row - col + n - 1] = False
    return False

def solve_n_queens(n):
    board = [['.' for _ in range(n)] for _ in range(n)]
    cols = [False] * n
    diag1 = [False] * (2 * n - 1)
    diag2 = [False] * (2 * n - 1)
    if solve_n_queens_util(0, n, board, cols, diag1, diag2):
        for row in board:
            print(' '.join(row))
    else:
        print("No solution exists.")
        
n = int(input("Enter the size of the board (n): "))
solve_n_queens(n)