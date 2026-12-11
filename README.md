# Tic-Tac-Toe AI (Minimax)

An unbeatable Tic-Tac-Toe AI written in Python. It uses the **Minimax algorithm** with depth-based scoring to choose its moves. You can play against it in the **terminal** or in a **Tkinter GUI**. The best you can get against it is a draw.

![GUI preview](gui_preview.png)

## Features

- Human (O) vs AI (X) on a 3 × 3 board
- AI uses Minimax to search the full game tree, so it never loses
- Faster wins are preferred and losses are delayed (depth-based scoring)
- Input validation in the CLI (letters, out-of-range numbers, occupied cells)
- GUI with a highlighted winning line, a score counter and a New Game button
- Play-again option in the CLI

## How to run

Requires **Python 3**. No extra packages are needed: Tkinter comes with the standard Python installer on Windows and macOS. On Linux you may need to install it (`sudo apt install python3-tk`).

```bash
git clone https://github.com/abdullahshoukat978/Tic-Tac-Toe-MiniMax-Ai.git
cd Tic-Tac-Toe-MiniMax-Ai

# GUI version
python tictactoe_gui.py

# Terminal version
python TicTacToe_28.py
```

In the terminal version, enter the row and column (1 to 3) for your move.

## How the AI works

The AI is never told rules like "block" or "take the centre". Before each move it:

1. **Tries every empty cell.**
2. **Imagines the rest of the game.** For each move, Minimax recursively plays out every possible continuation until the game ends.
3. **Scores the ending:**
   - AI wins: `10 - depth` (a win now scores higher than a win later)
   - Human wins: `depth - 10` (a loss later is less bad than a loss now)
   - Draw: `0`
4. **Passes scores back up the tree.** On the AI's turns it takes the **maximum**; on the human's turns it takes the **minimum**, assuming the human always plays their best move.
5. **Plays the move with the highest score.**

Blocking and good openings emerge from the scores alone. For example, if the human has two in a row, every move except the block leads to a loss at depth 2 (score −8), so the AI blocks.

`depth` counts how many moves ahead the imagined position is. Without it, all wins would score the same and the AI might delay an easy win.

### Performance

After the human's first move, the AI explores about **55,000–64,000** positions, which takes roughly **0.1 seconds**. Later moves are much faster because fewer cells are empty.

## Project structure

| File | Description |
|---|---|
| `TicTacToe_28.py` | Game logic (board, win/draw detection, Minimax) and the terminal game |
| `tictactoe_gui.py` | Tkinter GUI that imports the game logic from `TicTacToe_28.py` |

### Main functions

| Function | Purpose |
|---|---|
| `check_winner(board)` | Checks all 8 lines and returns `"X"`, `"O"` or `None` |
| `get_legal_moves(board)` | Returns a list of empty `(row, col)` cells |
| `is_full(board)` | Returns `True` when no empty cells are left |
| `minimax(board, is_maximizing, depth)` | Returns the score of a board assuming perfect play |
| `best_move(board)` | Tries every empty cell with Minimax and returns the best one |

## Limitations and possible improvements

- **Alpha-Beta pruning** would give the same moves with far fewer positions searched. It wasn't needed for a 3 × 3 board but would be essential for larger games.
- Full Minimax does not scale to bigger boards or games like chess, which need a depth limit and a heuristic evaluation function.
- Difficulty levels (e.g. occasional random moves) would make the AI beatable and more fun.
- The human is always O and moves first.

## About

Built as a Complex Engineering Problem for the **Artificial Intelligence (CYS-241L)** course at the **University of Engineering and Technology, Lahore**.

**Author:** M Abdullah Shoukat
