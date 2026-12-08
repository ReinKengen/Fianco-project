# Fianco AI Engine

A Python implementation of an AI opponent for **Fianco**, a two-player strategy board game.

This was developed as an individual programming project for a course in the Master's programme in Artificial Intelligence at Maastricht University.

## Features

- A 9×9 board representation and move generation for Fianco.
- Capture moves and normal moves, with capture moves taking priority.
- A human-versus-AI game playable in the terminal.
- A Negamax search with Alpha-Beta pruning.
- Iterative deepening with a time limit.
- A transposition table to reuse previously evaluated positions.
- Zobrist hashing to identify board positions efficiently.
- A position-evaluation function considering material, piece support, and breakthrough progress.

## Project structure

| File | Description |
|---|---|
| `Fianco.py` | Entry point; starts a human-versus-AI game. |
| `Fianco_games.py` | Runs the game loop and handles human input. |
| `AlphaBeta.py` | Implements `NegamaxAlphaBetaEngine`, including Negamax, Alpha-Beta pruning, iterative deepening, and transposition-table lookups. |
| `Board.py` | Board representation, move generation, move/undo logic, position hashing, and evaluation. |
| `Transposition_table.py` | Simple transposition-table implementation. |
| `Chess_notation.py` | Converts between board coordinates and user-facing move notation. |

## Requirements

- Python 3
- No third-party Python packages are required by the source files; the project uses Python's standard library.

## Run the game

1. Download or clone this repository.
2. Open a terminal in the project directory.
3. Run:

   ```bash
   python Fianco.py
   ```

The game starts with the AI playing as black (`b`). The human player enters moves in the form `E2-E3`, using columns `A`–`I` and rows `1`–`9`.

Enter `9999` to exit the game.

## Search algorithm

The AI uses **Negamax**, a formulation of Minimax for two-player zero-sum games. At each node it evaluates legal moves by recursively searching the resulting position and negating the opponent's score.

**Alpha-Beta pruning** reduces the search tree by stopping the exploration of a branch when it cannot improve the current result. The engine also uses iterative deepening, increasing the search depth one level at a time, and a transposition table to reuse stored search results. Zobrist hashing provides a compact key for board positions.

## Notes

This repository presents the project in its original course-project form. The implementation has not been independently benchmarked or comprehensively tested as a polished production game. Some implementation details and performance characteristics may therefore benefit from further review.

## Author

Rein Kengen
