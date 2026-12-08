from itertools import cycle
import copy
from Chess_notation import ChessNotationConverter
from AlphaBeta import NegamaxAlphaBetaEngine
from sys import exit


def play_humanvsAI(AIcolor):
    converter = ChessNotationConverter()
    engine = NegamaxAlphaBetaEngine(AIcolor)
    colors = cycle([["w", 0], ["b", 8]])
    print("The game starts here")
    while True:
        color = next(colors)
        print(f" it's {color[0]}s turn to move")
        engine.board.print_board()
        valid_moves = engine.board.get_valid_moves(color[0])
        chess_valid_moves = []
        for i in range(len(valid_moves[0])):
            chess_valid_moves.append(
                converter.move_to_chess_notation(valid_moves[0][i])
            )
        print("The following moves are valid: ", chess_valid_moves)

        if color[0] == AIcolor:
            if len(valid_moves[0]) == 1:
                move = valid_moves[0][0]
            else:
                move = engine.iterative_deepening()

        else:
            while True:
                try:
                    move = input("Enter your move: ")
                    if move == "9999":
                        print("Exited game manually")
                        exit(0)
                    move = converter.chess_notation_to_move(move.upper())
                    if move not in valid_moves[0]:
                        print(
                            "This move is not valid, Pick one of the following moves:"
                        )
                        print(chess_valid_moves)
                    else:
                        break
                except ValueError:
                    print("Invalid input. Please enter your move in X0-X0 notation.")
        print(converter.move_to_chess_notation(move))
        from_pos, to_pos = move
        engine.board.move_stone(from_pos, to_pos, valid_moves[1], color[0])
        if move[1][0] == color[1]:
            print(f"{color[0]} won the game")
            break
