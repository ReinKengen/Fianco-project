# Fianco AI

A Python implementation of the strategy board game **Fianco**, featuring AI opponents based on the Negamax algorithm with Alpha-Beta pruning.

This project was developed individually as part of an Artificial Intelligence course at Maastricht University.

## Features

- 9×9 game board with white and black pieces.
- Human vs AI game mode.
- AI vs AI game mode.
- Configurable search depth for each AI player.
- Negamax algorithm with Alpha-Beta pruning.
- Iterative deepening with a time limit.
- Transposition table to reuse previously evaluated positions.
- Zobrist hashing for efficient board-position identification.
- Position evaluation based on material, piece support, and breakthrough progress.
- Terminal-based interface with chess-style move notation.

## Fianco Rules

- White always moves first.
- Pieces can move forward or sideways, provided the destination square is empty.
- Captures are performed by moving two squares diagonally forward, jumping over an opponent's piece, provided the destination square is empty
- If a player is able to capture 1 or more pieces they are required to perform a capture move.
- A player wins once one of its pieces reaches the opponents side of the board or their opponent has no more valid moves.

## Project Structure

| File | Description |
|---|---|
| `Fianco.py` | Main entry point. Handles game-mode selection and user input. |
| `Fianco_games.py` | Contains the game loops for Human vs AI and AI vs AI. |
| `AlphaBeta.py` | Implements the Negamax AI engine used in Human vs AI games. |
| `AlphaBeta2.py` | Implements the Negamax AI engine used in AI vs AI games. |
| `Board.py` | Handles board representation, move generation, move execution, undoing moves, hashing, and position evaluation. |
| `Transposition_table.py` | Implements the transposition table used by the AI engines. |
| `Chess_notation.py` | Converts between internal board coordinates and chess-style move notation. |

## Requirements

- Python 3
- No third-party Python packages are required. The project uses Python's standard library.

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Run the following command:

   ```bash
   python Fianco.py
   ```

The program will display a menu with two game modes.

### 1. AI vs AI

Choose option `1` to let two AI players compete against each other.

You will be asked to enter the search depth for the white and black AI players, separated by a space.

For example:

```text
Enter the depth for white and black AI separated by a space: 4 5
```

This starts a game with the white AI searching to depth 4 and the black AI searching to depth 5.

### 2. Human vs AI

Choose option `2` to play against an AI opponent.

You will be asked to enter the AI's color (`w` for white or `b` for black) and its search depth, separated by a space.

For example:

```text
Enter the color for AI (w for white, b for black) and depth for the AI separated by a space: b 5
```

This starts a game where the AI plays as black with a search depth of 5.

## Move Notation

Moves are entered using the format:

```text
A2-A3
```

The first coordinate represents the starting position and the second coordinate represents the destination.

- Columns range from `A` to `I`.
- Rows range from `1` to `9`.

Enter `9999` during a human turn to exit the game.

## AI Search Algorithm

The AI uses **Negamax**, a variation of the Minimax algorithm for two-player zero-sum games. It recursively evaluates possible moves while alternating between maximizing and minimizing the evaluation score.

**Alpha-Beta pruning** improves search efficiency by eliminating branches that cannot influence the final decision.

The engines also use:

- **Iterative deepening:** gradually increases the search depth, retaining the best move found so far.
- **Transposition table:** stores previously evaluated board positions to avoid redundant calculations.
- **Zobrist hashing:** assigns hash values to board positions to make position lookup efficient.
- **Position evaluation:** considers material balance, piece support, and progress towards reaching the opponent's side.

The search depth can be configured when starting a game. Higher depths generally allow the AI to consider more future moves, but also increase computation time.

## Notes

This project was developed as an individual university programming project. The repository presents the implementation and its AI search techniques in a form that can be run from the terminal.

