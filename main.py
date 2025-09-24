import tkinter as tk
from tkinter import messagebox

# Initialize main window
root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("350x400")
root.resizable(False, False)

# Player turn (X always starts)
current_player = "X"
buttons = [[None for _ in range(3)] for _ in range(3)]

# Function to check winner
def check_winner():
    global current_player
    for row in range(3):
        if buttons[row][0]["text"] == buttons[row][1]["text"] == buttons[row][2]["text"] != "":
            return True
    for col in range(3):
        if buttons[0][col]["text"] == buttons[1][col]["text"] == buttons[2][col]["text"] != "":
            return True
    if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
        return True
    if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
        return True
    return False

# Function when a button is clicked
def button_click(row, col):
    global current_player
    if buttons[row][col]["text"] == "":
        buttons[row][col]["text"] = current_player
        buttons[row][col]["fg"] = "blue" if current_player == "X" else "red"

        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
            return

        # Check for draw
        if all(buttons[r][c]["text"] != "" for r in range(3) for c in range(3)):
            messagebox.showinfo("Game Over", "It's a Draw!")
            reset_game()
            return

        # Switch turn
        current_player = "O" if current_player == "X" else "X"
        label_turn.config(text=f"Player {current_player}'s Turn")

# Reset game
def reset_game():
    global current_player
    current_player = "X"
    for r in range(3):
        for c in range(3):
            buttons[r][c]["text"] = ""
    label_turn.config(text="Player X's Turn")

# Turn label
label_turn = tk.Label(root, text="Player X's Turn", font=("Arial", 16))
label_turn.pack(pady=10)

# Create button grid
frame = tk.Frame(root)
frame.pack()

for r in range(3):
    for c in range(3):
        btn = tk.Button(frame, text="", font=("Arial", 24), width=5, height=2,
                        command=lambda r=r, c=c: button_click(r, c))
        btn.grid(row=r, column=c)
        buttons[r][c] = btn

# Reset button
reset_btn = tk.Button(root, text="Reset Game", font=("Arial", 14), command=reset_game)
reset_btn.pack(pady=10)

root.mainloop()
