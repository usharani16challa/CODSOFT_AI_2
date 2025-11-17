import math

# Print the Tic Tac Toe Board
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

# Check if there is a winner
def check_winner(board):
    # Rows, columns and diagonals
    win_patterns = [
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]],
    ]
    if ["X", "X", "X"] in win_patterns:
        return "X"
    elif ["O", "O", "O"] in win_patterns:
        return "O"
    return None

# Check if there are empty spaces
def is_moves_left(board):
    for row in board:
        if " " in row:
            return True
    return False

# Minimax Algorithm
def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == "X":
        return -10
    elif winner == "O":
        return 10
    elif not is_moves_left(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = " "
                    best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = " "
                    best_score = min(best_score, score)
        return best_score

# Find the best move for AI
def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, 0, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move

# Main Game Loop
def play_game():
    board = [[" " for _ in range(3)] for _ in range(3)]
    print("Welcome to Tic-Tac-Toe! You are X, AI is O.")
    print_board(board)

    while True:
        # Player Move
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))
        if board[row][col] != " ":
            print("Cell already taken! Try again.")
            continue
        board[row][col] = "X"
        print_board(board)

        if check_winner(board):
            print("You win! 🎉")
            break
        if not is_moves_left(board):
            print("It's a draw! 🤝")
            break

        # AI Move
        print("AI is thinking...")
        move = best_move(board)
        board[move[0]][move[1]] = "O"
        print_board(board)

        if check_winner(board):
            print("AI wins! 🤖🏆")
            break
        if not is_moves_left(board):
            print("It's a draw! 🤝")
            break

# Run the game
play_game()