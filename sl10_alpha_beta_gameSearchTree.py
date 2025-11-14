import math

def print_board(board):
    for row in board:
        print(' '.join(row))
    print()

def is_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)): return True
        if all(board[j][i] == player for j in range(3)): return True
    if all(board[i][i] == player for i in range(3)): return True
    if all(board[i][2 - i] == player for i in range(3)): return True
    return False

def is_board_full(board):
    return all(cell != '.' for row in board for cell in row)

def evaluate(board):
    if is_winner(board, 'X'): return 10
    if is_winner(board, 'O'): return -10
    return 0

def alpha_beta(board, depth, alpha, beta, maximizing):
    score = evaluate(board)
    if score == 10 or score == -10 or is_board_full(board):
        return score

    if maximizing:
        max_eval = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '.':
                    board[i][j] = 'X'
                    eval = alpha_beta(board, depth + 1, alpha, beta, False)
                    board[i][j] = '.'
                    max_eval = max(max_eval, eval)
                    alpha = max(alpha, eval)
                    if beta <= alpha:
                        break
        return max_eval
    else:
        min_eval = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '.':
                    board[i][j] = 'O'
                    eval = alpha_beta(board, depth + 1, alpha, beta, True)
                    board[i][j] = '.'
                    min_eval = min(min_eval, eval)
                    beta = min(beta, eval)
                    if beta <= alpha:
                        break
        return min_eval

def find_best_move(board):
    best_val = -math.inf
    best_move = (-1, -1)
    for i in range(3):
        for j in range(3):
            if board[i][j] == '.':
                board[i][j] = 'X'
                move_val = alpha_beta(board, 0, -math.inf, math.inf, False)
                board[i][j] = '.'
                if move_val > best_val:
                    best_move = (i, j)
                    best_val = move_val
    return best_move

board = [['.' for _ in range(3)] for _ in range(3)]

print("You are O. AI is X. Enter your move as row and column (0-2).")

while True:
    print_board(board)
    if is_winner(board, 'X'):
        print("AI wins!")
        break
    if is_winner(board, 'O'):
        print("You win!")
        break
    if is_board_full(board):
        print("It's a draw!")
        break

    while True:
        try:
            r, c = map(int, input("Your move (row col): ").split())
            if 0 <= r <= 2 and 0 <= c <= 2 and board[r][c] == '.':
                board[r][c] = 'O'
                break
            else:
                print("Invalid move, try again.")
        except:
            print("Enter two numbers between 0 and 2 separated by space.")

    if is_winner(board, 'O') or is_board_full(board):
        continue

    r, c = find_best_move(board)
    board[r][c] = 'X'