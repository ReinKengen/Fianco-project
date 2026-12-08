import math
from copy import deepcopy
import random
from Transposition_table import TranspositionTable
from Board import Board
import time


class NegamaxAlphaBetaEngine:
    def __init__(self, color, max_depth=10):
        self.board = Board()
        self.color = color
        self.max_depth = max_depth
        self.transposition_table = TranspositionTable(2**29)

    def iterative_deepening(self):
        start_time = time.time()
        time_limit = 5

        for depth in range(1, self.max_depth + 1):
            score, move = self.negamax(self.color, depth, -math.inf, math.inf)
            best_score = score
            best_move = move

            if best_score > 50000:
                break

            if time.time() - start_time > time_limit:
                break
        return best_move

    def negamax(self, color, depth, alpha, beta):

        best = [-math.inf, None]
        if depth == 0 or self.board.is_over():
            return [self.board.evaluate(color), None]

        moves = self.board.get_valid_moves(color)

        old_alpha = alpha
        board_hash = self.board.hash
        table_entry = self.transposition_table.retrieve(board_hash)
        table_move = None
        # best move, best value, flag, depth
        if table_entry and table_entry[3] >= depth and table_entry[0] in moves[0]:
            if table_entry[2] == "EXACT" and table_entry[0]:
                return [table_entry[1], table_entry[0]]
            elif table_entry[2] == "LOWER":
                alpha = max(alpha, table_entry[1])
                table_move = table_entry[0]
            elif table_entry[2] == "UPPER":
                beta = min(beta, table_entry[1])
                table_move = table_entry[0]
            if alpha >= beta:
                return [table_entry[1], table_entry[0]]
        if table_move:
            moves[0].remove(table_move)
            moves[0].insert(0, table_move)
        if len(moves[0]) == 1:
            depth += 1

        for move in moves[0]:
            self.board.move_stone(move[0], move[1], moves[1], color)
            value = -(self.negamax(self.get_opponent(color), depth - 1, -beta, -alpha))[
                0
            ]
            self.board.undo_move(move[0], move[1], moves[1], color)

            if value > best[0]:
                best[0] = value
                best[1] = move
            if best[0] > alpha:
                alpha = best[0]
            if alpha >= beta:
                break
        if not table_entry or table_entry[3] <= depth:
            flag = "EXACT"
            if best[0] <= old_alpha:
                flag = "UPPER"
            elif best[0] >= beta:
                flag = "LOWER"
            # best move, best value, flag, depth
            TT_data = [best[1], best[0], flag, depth]
            self.transposition_table.store(board_hash, TT_data)
        return best

    def get_opponent(self, color):
        return "w" if color == "b" else "b"
