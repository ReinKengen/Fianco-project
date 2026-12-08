import random


class Board:
    def __init__(self):
        self.board = [
            ["b", "b", "b", "b", "b", "b", "b", "b", "b"],
            [".", "b", ".", ".", ".", ".", ".", "b", "."],
            [".", ".", "b", ".", ".", ".", "b", ".", "."],
            [".", ".", ".", "b", ".", "b", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", "w", ".", "w", ".", ".", "."],
            [".", ".", "w", ".", ".", ".", "w", ".", "."],
            [".", "w", ".", ".", ".", ".", ".", "w", "."],
            ["w", "w", "w", "w", "w", "w", "w", "w", "w"],
        ]
        self.hash_table = [
            [[random.getrandbits(64) for i in range(2)] for j in range(9)]
            for k in range(9)
        ]
        self.color_hash = random.getrandbits(64)
        self.hash = self.initialize_hash()

    def initialize_hash(self):
        h = 0
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == "w":
                    h ^= self.hash_table[i][j][0]
                elif self.board[i][j] == "b":
                    h ^= self.hash_table[i][j][1]
        return h

    def return_board(self):
        return self.board

    def get_capture_moves(self, color):
        valid_capture_moves = []
        direction = 1 if color == "b" else -1

        for x in range(9):
            for y in range(9):
                if self.board[x][y] == color:

                    capture_moves = [
                        (x + 2 * direction, y - 2, x + direction, y - 1),
                        (x + 2 * direction, y + 2, x + direction, y + 1),
                    ]

                    for move in capture_moves:
                        x2, y2, x3, y3 = move
                        if 0 <= x2 < 9 and 0 <= y2 < 9:
                            if self.board[x2][y2] == "." and self.board[x3][y3] not in [
                                color,
                                ".",
                            ]:
                                valid_capture_moves.append(((x, y), (x2, y2)))
        return valid_capture_moves

    def get_normal_moves(self, color):
        normal_moves = []
        direction = 1 if color == "b" else -1

        for x in range(9):
            for y in range(9):
                if self.board[x][y] == color:

                    moves = [
                        (x + direction, y),
                        (x, y - 1),
                        (x, y + 1),
                    ]

                    for move in moves:
                        x2, y2 = move
                        if 0 <= x2 < 9 and 0 <= y2 < 9:
                            if self.board[x2][y2] == ".":
                                normal_moves.append(((x, y), (x2, y2)))
        return normal_moves

    def get_valid_moves(self, color):
        # moves and whether it's capture or not
        valid_moves = [self.get_capture_moves(color), True]
        if len(valid_moves[0]) == 0:
            valid_moves = [self.get_normal_moves(color), False]

        return valid_moves

    def is_over(self):
        over = False
        if "w" in self.board[0] or "b" in self.board[8]:
            over = True
        return over

    def move_stone(self, from_pos, to_pos, cap, color):
        cnum = 0 if color == "b" else 1
        move = (from_pos, to_pos)
        x1, y1 = from_pos
        x2, y2 = to_pos
        self.board[x2][y2] = self.board[x1][y1]
        self.board[x1][y1] = "."
        self.hash ^= (
            self.hash_table[x1][y1][cnum]
            ^ self.hash_table[x2][y2][cnum]
            ^ self.color_hash
        )
        if cap:
            self.board[int((x1 + x2) / 2)][int((y1 + y2) / 2)] = "."
            self.hash ^= self.hash_table[int((x1 + x2) / 2)][int((y1 + y2) / 2)][
                cnum ^ 1
            ]

    def undo_move(self, from_pos, to_pos, cap, color):
        cnum = 0 if color == "b" else 1
        move = (from_pos, to_pos)
        x1, y1 = from_pos
        x2, y2 = to_pos
        self.board[x1][y1] = self.board[x2][y2]
        self.board[x2][y2] = "."
        self.hash ^= (
            self.hash_table[x1][y1][cnum]
            ^ self.hash_table[x2][y2][cnum]
            ^ self.color_hash
        )
        if cap:
            self.board[int((x1 + x2) / 2)][int((y1 + y2) / 2)] = self.get_opponent(
                color
            )
            self.hash ^= self.hash_table[int((x1 + x2) / 2)][int((y1 + y2) / 2)][
                cnum ^ 1
            ]

    def get_opponent(self, color):
        return "w" if color == "b" else "b"

    def print_board(self):
        chess_row = ("A", "B", "C", "D", "E", "F", "G", "H", "I")
        chess_column = (9, 8, 7, 6, 5, 4, 3, 2, 1)
        for index, row in enumerate(self.board):
            print(chess_column[index], " ".join(row))

        print("  " + " ".join(chess_row))

    def evaluate(self, color):
        # small random value
        score = random.randrange(-15, 15)
        for row in self.board:
            score += row.count("w") * 100 - row.count("b") * 100

        cover_multiplier = [10, 15, 20, 25, 30, 40]
        for i in range(2, 8):
            for j in range(9):
                if self.board[i][j] == "b":
                    score -= (self.covered("b", (i, j)) + 1) * cover_multiplier[i - 2]
        for i in range(1, 7):
            for j in range(9):
                if self.board[i][j] == "w":
                    score += (self.covered("w", (i, j)) + 1) * cover_multiplier[-i]

        breakthrough_multiplier = [100, 80, 60, 40, 20, 0, 0, 0, 0]
        for i in range(9):
            edge_multiplier = 5 if i == 0 or i == 8 else 1
            breakthrough_w, breakthrough_b = self.breakthrough(i)
            if breakthrough_w:
                score += breakthrough_multiplier[breakthrough_w] * edge_multiplier
            if breakthrough_b:
                score -= breakthrough_multiplier[breakthrough_b] * edge_multiplier

        if any(piece == "w" for piece in self.board[0]):
            score += 100000
        elif any(piece == "b" for piece in self.board[8]):
            score -= 100000
        if color == "b":
            score = -score
        return score

    def covered(self, color, coordinates):
        covered_multiplier = 0
        if coordinates[1] == 0 or coordinates[1] == 8:
            return 1
        if color == "b":
            if self.board[coordinates[0] - 1][coordinates[1] - 1] == "b":
                covered_multiplier += 1
            if self.board[coordinates[0] - 1][coordinates[1] + 1] == "b":
                covered_multiplier += 1
        elif color == "w":
            if self.board[coordinates[0] + 1][coordinates[1] - 1] == "w":
                covered_multiplier += 1
            if self.board[coordinates[0] + 1][coordinates[1] + 1] == "w":
                covered_multiplier += 1
        return covered_multiplier

    def breakthrough(self, column):
        broken = [None, None]
        broken_position = [None, None]
        for i in range(9):
            if self.board[i][column] == "b":
                broken[0] = False
            if self.board[-(i + 1)][column] == "w":
                broken[1] = False
            if self.board[i][column] == "w" and broken[0] == None:
                broken[0] = True
                broken_position[0] = i
            if self.board[-(i + 1)][column] == "b" and broken[0] == None:
                broken[1] = True
                broken_position[1] = i

        return broken_position
