
import math

board = [" "] * 9

# Display board
def display():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--+---+--")


# Check winner
def winner():
    win = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in win:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None


# Heuristic function
def heuristic():
    w = winner()

    if w == "X":
        return 10

    elif w == "O":
        return -10

    return 0


# Minimax algorithm
def minimax(is_ai):

    score = heuristic()

    if score != 0:
        return score

    if " " not in board:
        return 0

    if is_ai:
        best = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = max(best, minimax(False))
                board[i] = " "

        return best

    else:
        best = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = min(best, minimax(True))
                board[i] = " "

        return best


# AI move
def ai_move():

    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":

            board[i] = "X"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = "X"


# Main game
def play():

    print("TIC TAC TOE")
    print("You = O")
    print("Computer = X")

    while True:

        display()

        pos = int(input("Enter position (0-8): "))

        if pos < 0 or pos > 8 or board[pos] != " ":
            print("Invalid position!")
            continue

        board[pos] = "O"

        if winner() == "O":
            display()
            print("You Win!")
            break

        if " " not in board:
            display()
            print("Game Draw!")
            break

        ai_move()

        if winner() == "X":
            display()
            print("Computer Wins!")
            break

        if " " not in board:
            display()
            print("Game Draw!")
            break


play()
