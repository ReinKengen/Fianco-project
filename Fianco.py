import Fianco_games as fc


# exit move: 9999
def main():
    print("Welcome to Fianco!")
    print("The game is played on an 9x9 board with two players: white and black.")
    print(
        "The goal is to reach the other side of the board or block your opponent from making any valid moves."
    )
    print(
        "Moves are entered in the format 'X0-X0', where X is a letter from A-I and 0 is a number from 1-9."
    )
    print("For example, 'A2-A3' moves a piece from A2 to A3.")
    print("To exit the game at any time, enter '9999'.")
    game_type = input("Enter 1 for AI vs AI, 2 for Human vs AI: ")
    if game_type not in ["1", "2"]:
        print("Invalid input. Please enter 1 or 2.")
        exit(0)
    if game_type == "1":
        try:
            depth1, depth2 = map(
                int,
                input(
                    "Enter the depth for white and black AI separated by a space: "
                ).split(),
            )
        except ValueError:
            print("Invalid input. Please enter two integers separated by a space.")
            exit(0)
        if depth1 < 1 or depth2 < 1:
            print("Invalid input. Depth must be a positive integer.")
            exit(0)
        fc.play_AIvsAI(depth1, depth2)
    elif game_type == "2":
        try:
            color, depth = input(
                "Enter the color for AI (w for white, b for black) and depth for the AI separated by a space: "
            ).split()
            depth = int(depth)
        except ValueError:
            print(
                "Invalid input. Please enter w or b for the color and an integer for the depth, separated by a space."
            )
            exit(0)
        if color not in ["w", "b"]:
            print("Invalid input. Please enter 'w' for white or 'b' for black.")
            exit(0)
        if depth < 1:
            print("Invalid input. Depth must be a positive integer.")
            exit(0)
        fc.play_humanvsAI(color, depth)


if __name__ == "__main__":
    main()
