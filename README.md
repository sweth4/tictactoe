# Tic Tac Toe — Python CLI Game

A classic Tic Tac Toe game playable in your terminal. You play as **X** against an unbeatable computer opponent (**O**) powered by the Minimax algorithm.

---

## Requirements

- Python 3.6 or higher
- No external dependencies — uses only the Python standard library

---

## How to Run

1. Open a terminal and navigate to the `copilot-src` directory:

   ```bash
   cd ~/copilot-src
   ```

2. Run the game:

   ```bash
   python3 tictactoe.py
   ```

---

## How to Play

- The board is a 3×3 grid. Each cell is identified by **row** and **column** numbers (both 1–3):

  ```
  1 1 | 1 2 | 1 3
  ---------
  2 1 | 2 2 | 2 3
  ---------
  3 1 | 3 2 | 3 3
  ```

- When it's your turn, enter your move as two numbers separated by a space, for example:

  ```
  Enter your move (row col), e.g. '1 2': 2 2
  ```

  This places your **X** in the center of the board.

- The game randomly decides who goes first each round.

- After each game ends (win, loss, or draw), you'll be prompted to play again.

---

## Program Overview

| File | Description |
|------|-------------|
| `tictactoe.py` | Main game file — all logic lives here |

### Key Components

| Function | Description |
|----------|-------------|
| `create_board()` | Initializes an empty 3×3 board |
| `print_board()` | Renders the current board to the terminal |
| `check_winner()` | Checks rows, columns, and diagonals for a winner |
| `is_board_full()` | Detects a draw condition |
| `minimax()` | Recursive AI algorithm that evaluates all possible future moves |
| `computer_move()` | Uses Minimax to select the optimal move for the computer |
| `get_player_move()` | Prompts and validates the human player's input |
| `play_game()` | Orchestrates a single game session |
| `main()` | Entry point; handles the play-again loop |

### AI Strategy

The computer uses the **Minimax algorithm** — a decision-tree search that explores every possible game state to find the move with the best guaranteed outcome. This makes the computer **unbeatable**: the best result a human player can achieve is a draw with perfect play.

---

## Example Session

```
===================================
   Welcome to Tic Tac Toe!
===================================
You are X. The computer is O.

You go first!

   |   |  
---------
   |   |  
---------
   |   |  

Your turn (X):
Enter your move (row col), e.g. '1 2': 2 2
```
