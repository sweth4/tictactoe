import random


def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]


def print_board(board):
    print()
    for i, row in enumerate(board):
        print(" | ".join(row))
        if i < 2:
            print("-" * 9)
    print()


def check_winner(board, player):
    # Check rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False


def is_board_full(board):
    return all(board[r][c] != " " for r in range(3) for c in range(3))


def get_available_moves(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]


def minimax(board, is_maximizing):
    if check_winner(board, "O"):
        return 1
    if check_winner(board, "X"):
        return -1
    if is_board_full(board):
        return 0

    if is_maximizing:
        best = -float("inf")
        for r, c in get_available_moves(board):
            board[r][c] = "O"
            best = max(best, minimax(board, False))
            board[r][c] = " "
        return best
    else:
        best = float("inf")
        for r, c in get_available_moves(board):
            board[r][c] = "X"
            best = min(best, minimax(board, True))
            board[r][c] = " "
        return best


def computer_move(board):
    moves = get_available_moves(board)
    best_score = -float("inf")
    best_move = None
    for r, c in moves:
        board[r][c] = "O"
        score = minimax(board, False)
        board[r][c] = " "
        if score > best_score:
            best_score = score
            best_move = (r, c)
    return best_move


def get_player_move(board):
    while True:
        try:
            move = input("Enter your move (row col), e.g. '1 2': ").strip()
            row, col = map(int, move.split())
            row -= 1
            col -= 1
            if row not in range(3) or col not in range(3):
                print("Invalid input. Row and column must be between 1 and 3.")
            elif board[row][col] != " ":
                print("That cell is already taken. Choose another.")
            else:
                return row, col
        except (ValueError, IndexError):
            print("Invalid input. Please enter two numbers separated by a space, e.g. '1 2'.")


def play_game():
    print("=" * 35)
    print("   Welcome to Tic Tac Toe!")
    print("=" * 35)
    print("You are X. The computer is O.")
    print("Enter moves as 'row col' (1-indexed).")
    print("Board positions:")
    print(" 1 1 | 1 2 | 1 3")
    print("-" * 9)
    print(" 2 1 | 2 2 | 2 3")
    print("-" * 9)
    print(" 3 1 | 3 2 | 3 3")

    board = create_board()

    # Randomly decide who goes first
    player_first = random.choice([True, False])
    if player_first:
        print("\nYou go first!")
    else:
        print("\nComputer goes first!")

    current_turn = "player" if player_first else "computer"

    while True:
        print_board(board)

        if current_turn == "player":
            print("Your turn (X):")
            row, col = get_player_move(board)
            board[row][col] = "X"

            if check_winner(board, "X"):
                print_board(board)
                print("🎉 Congratulations! You win!")
                break
        else:
            print("Computer's turn (O)...")
            row, col = computer_move(board)
            board[row][col] = "O"
            print(f"Computer played: {row + 1} {col + 1}")

            if check_winner(board, "O"):
                print_board(board)
                print("💻 Computer wins! Better luck next time.")
                break

        if is_board_full(board):
            print_board(board)
            print("🤝 It's a draw!")
            break

        current_turn = "computer" if current_turn == "player" else "player"


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! Goodbye. 👋")
            break


if __name__ == "__main__":
    main()
