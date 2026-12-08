# Created by AI
class ChessNotationConverter:
    def __init__(self):
        self.file_to_col = {
            "A": 0,
            "B": 1,
            "C": 2,
            "D": 3,
            "E": 4,
            "F": 5,
            "G": 6,
            "H": 7,
            "I": 8,
        }
        self.col_to_file = {v: k for k, v in self.file_to_col.items()}
        self.row_to_rank = {
            0: "9",
            1: "8",
            2: "7",
            3: "6",
            4: "5",
            5: "4",
            6: "3",
            7: "2",
            8: "1",
        }
        self.rank_to_row = {v: k for k, v in self.row_to_rank.items()}

    def to_board_coords(self, chess_notation):
        """Convert chess notation (e.g., 'e4') to board coordinates (row, col)"""
        if len(chess_notation) != 2:
            raise ValueError("Invalid chess notation")
        file, rank = chess_notation[0], chess_notation[1]
        if file not in self.file_to_col or rank not in self.rank_to_row:
            raise ValueError("Invalid chess notation")
        return self.rank_to_row[rank], self.file_to_col[file]

    def to_chess_notation(self, row, col):
        """Convert board coordinates (row, col) to chess notation (e.g., 'e4')"""
        if row not in self.row_to_rank or col not in self.col_to_file:
            raise ValueError("Invalid board coordinates")
        return self.col_to_file[col] + self.row_to_rank[row]

    def move_to_chess_notation(self, move):
        """Convert a move ((from_row, from_col), (to_row, to_col)) to chess notation"""
        from_pos, to_pos = move
        return f"{self.to_chess_notation(*from_pos)}-{self.to_chess_notation(*to_pos)}"

    def chess_notation_to_move(self, notation):
        """Convert a chess notation move (e.g., 'e2-e4') to ((from_row, from_col), (to_row, to_col))"""
        from_notation, to_notation = notation.split("-")
        return (self.to_board_coords(from_notation), self.to_board_coords(to_notation))
