import tkinter as tk
from TicTacToe_28 import check_winner, is_full, best_move

BG="#1e1e2e"
CELL="#2a2a3d"
CELL_HOVER="#34344a"
O_COLOR="#4fc3f7"
X_COLOR="#ff6b6b"
WIN_COLOR="#2e7d32"
TEXT="#e0e0e0"


def winning_cells(board):
    lines=[]
    for i in range(3):
        lines.append([(i,0),(i,1),(i,2)])
        lines.append([(0,i),(1,i),(2,i)])
    lines.append([(0,0),(1,1),(2,2)])
    lines.append([(0,2),(1,1),(2,0)])
    for line in lines:
        a,b,c=line
        if board[a[0]][a[1]]==board[b[0]][b[1]]==board[c[0]][c[1]]!=" ":
            return line
    return []


class TicTacToeGUI:
    def __init__(self, root):
        self.root=root
        self.root.title("Tic-Tac-Toe AI (Minimax)")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.scores={"You":0, "AI":0, "Draws":0}
        self.pending=None

        title=tk.Label(root, text="Tic-Tac-Toe vs AI", font=("Segoe UI", 20, "bold"),
                       bg=BG, fg=TEXT)
        title.pack(pady=(15,2))

        subtitle=tk.Label(root, text="You are O  •  AI is X (Minimax)", font=("Segoe UI", 11),
                          bg=BG, fg="#9e9e9e")
        subtitle.pack()

        self.status=tk.Label(root, text="Your turn", font=("Segoe UI", 14, "bold"),
                             bg=BG, fg=O_COLOR)
        self.status.pack(pady=10)

        grid=tk.Frame(root, bg=BG)
        grid.pack(padx=20)

        self.buttons=[]
        for r in range(3):
            row=[]
            for c in range(3):
                btn=tk.Button(grid, text="", font=("Segoe UI", 32, "bold"), width=3, height=1,
                              bg=CELL, fg=TEXT, activebackground=CELL_HOVER, relief="flat",
                              bd=0, cursor="hand2",
                              command=lambda r=r, c=c: self.human_move(r, c))
                btn.grid(row=r, column=c, padx=4, pady=4, ipadx=8, ipady=8)
                row.append(btn)
            self.buttons.append(row)

        self.score_label=tk.Label(root, font=("Segoe UI", 12), bg=BG, fg=TEXT)
        self.score_label.pack(pady=(12,6))

        restart=tk.Button(root, text="New Game", font=("Segoe UI", 12, "bold"),
                          bg="#5c6bc0", fg="white", activebackground="#7986cb",
                          relief="flat", bd=0, padx=20, pady=6, cursor="hand2",
                          command=self.new_game)
        restart.pack(pady=(0,18))

        self.new_game()

    def new_game(self):
        self.board=[[" "," "," "],
                    [" "," "," "],
                    [" "," "," "]]
        if self.pending is not None:
            self.root.after_cancel(self.pending)
            self.pending=None
        self.game_over=False
        self.ai_thinking=False
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", bg=CELL, state="normal")
        self.status.config(text="Your turn", fg=O_COLOR)
        self.update_scores()

    def human_move(self, r, c):
        if self.game_over or self.ai_thinking:
            return
        if self.board[r][c]!=" ":
            self.status.config(text="Place is already taken", fg="#ffb74d")
            return
        self.place(r, c, "O")
        if self.check_end():
            return
        self.ai_thinking=True
        self.status.config(text="AI is thinking...", fg=X_COLOR)
        self.pending=self.root.after(400, self.ai_move)

    def ai_move(self):
        self.pending=None
        r, c = best_move(self.board)
        self.place(r, c, "X")
        self.ai_thinking=False
        if not self.check_end():
            self.status.config(text="Your turn", fg=O_COLOR)

    def place(self, r, c, player):
        self.board[r][c]=player
        color=O_COLOR if player=="O" else X_COLOR
        self.buttons[r][c].config(text=player, fg=color, disabledforeground=color)

    def check_end(self):
        winner=check_winner(self.board)
        if winner is not None:
            for (r,c) in winning_cells(self.board):
                self.buttons[r][c].config(bg=WIN_COLOR)
            if winner=="O":
                self.status.config(text="You win!", fg=O_COLOR)
                self.scores["You"]+=1
            else:
                self.status.config(text="AI wins!", fg=X_COLOR)
                self.scores["AI"]+=1
            self.finish()
            return True
        if is_full(self.board):
            self.status.config(text="It's a draw!", fg="#ffd54f")
            self.scores["Draws"]+=1
            self.finish()
            return True
        return False

    def finish(self):
        self.game_over=True
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(state="disabled")
        self.update_scores()

    def update_scores(self):
        self.score_label.config(
            text=f"You: {self.scores['You']}    AI: {self.scores['AI']}    Draws: {self.scores['Draws']}")


if __name__ == "__main__":
    root=tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()