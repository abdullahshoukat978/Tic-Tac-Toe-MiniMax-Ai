def print_board(board):
    for k in range(len(board)):
        print(board[k][0]+"|"+ board[k][1]+"|"+board[k][2])
        print("_____")


def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    return None


def get_legal_moves(board):
    moves=[]
    for r in range(3):
        for c in range(3):
            if board[r][c]==" ":
                moves.append((r,c))
    return moves


def is_full(board):
    return len(get_legal_moves(board))==0


def get_human_move(board, currentplayer):
    while True:
        print(f"Player:{currentplayer}")
        try:
            row=int(input("Enter the Row(1-3):"))
            col=int(input("Enter the column(1-3):"))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if row<1 or row>3 or col<1 or col>3:
            print("Row and column must be between 1 and 3.")
            continue
        if board[row-1][col-1]!=" ":
            print("Place is already taken.")
            continue
        return (row-1, col-1)


def minimax(board, is_maximizing, depth):
    winner=check_winner(board)
    if winner=="X":
        return 10-depth
    if winner=="O":
        return depth-10
    if is_full(board):
        return 0

    if is_maximizing:
        best=float("-inf")
        for (r,c) in get_legal_moves(board):
            board[r][c]="X"
            score=minimax(board, False, depth+1)
            board[r][c]=" "
            best=max(best, score)
        return best
    else:
        best=float("inf")
        for (r,c) in get_legal_moves(board):
            board[r][c]="O"
            score=minimax(board, True, depth+1)
            board[r][c]=" "
            best=min(best, score)
        return best


def best_move(board):
    best_score=float("-inf")
    move=None
    for (r,c) in get_legal_moves(board):
        board[r][c]="X"
        score=minimax(board, False, 1)
        board[r][c]=" "
        if score>best_score:
            best_score=score
            move=(r,c)
    return move


def play_game():
    board=[[" "," "," "],
           [" "," "," "],
           [" "," "," "]]
    currentplayer="O"

    while True:
        print_board(board)
        if currentplayer=="O":
            row, col = get_human_move(board, currentplayer)
        else:
            row, col = best_move(board)
            print(f"AI plays row {row+1}, column {col+1}")
        board[row][col]=currentplayer

        winner=check_winner(board)
        if winner is not None:
            print_board(board)
            print(f"Player {winner} wins the match.")
            break
        if is_full(board):
            print_board(board)
            print("It's a draw.")
            break

        if(currentplayer=="O"):
            currentplayer="X"
        else:
            currentplayer="O"


if __name__ == "__main__":
    while True:
        play_game()
        choice=input("Do you want to play again? (y/n):").strip().lower()
        while choice!="y" and choice!="n":
            choice=input("Please enter y or n:").strip().lower()
        if choice=="n":
            print("Thanks for playing!")
            break