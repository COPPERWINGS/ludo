import tkinter as tk
import random
from tkinter import messagebox

class MiniLudo:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Ludo - Python")
        self.root.geometry("600x650")
        self.root.resizable(False, False)

        # Game State Variables
        self.turn = "Red"
        self.dice_value = 0
        self.has_rolled = False

        # Simplified track coordinates for moving pieces (X, Y grid positions out of 15x15)
        # Red path starts near top left, Green starts near bottom right
        self.red_path = [(1,6), (2,6), (3,6), (4,6), (5,6), (6,5), (6,4), (6,3), (6,2), (6,1), (6,0), 
                         (7,0), (8,0), (8,1), (8,2), (8,3), (8,4), (8,5), (9,6), (10,6), (11,6)]
        self.green_path = [(13,8), (12,8), (11,8), (10,8), (9,8), (8,9), (8,10), (8,11), (8,12), (8,13), (8,14), 
                           (7,14), (6,14), (6,13), (6,12), (6,11), (6,10), (6,9), (5,8), (4,8), (3,8)]

        # Piece Indices on their paths (-1 means in home yard base)
        self.red_pos = -1
        self.green_pos = -1

        # Build UI Elements
        self.create_board()
        self.create_controls()
        self.update_pieces_ui()

    def create_board(self):
        # Create a 15x15 Grid of Labels to act as the Ludo Board pixels
        self.cells = {}
        self.grid_frame = tk.Frame(self.root, bg="white", bd=2, relief="groove")
        self.grid_frame.pack(pady=20)

        for r in range(15):
            for c in range(15):
                # Determine colors for standard Ludo Zones
                if r < 6 and c < 6:
                    color = "#ff4d4d" # Red Home Base
                elif r > 8 and c > 8:
                    color = "#2ecc71" # Green Home Base
                elif r < 6 and c > 8:
                    color = "#f1c40f" # Yellow Zone (Decorative)
                elif r > 8 and c < 6:
                    color = "#3498db" # Blue Zone (Decorative)
                elif 6 <= r <= 8 and 6 <= c <= 8:
                    color = "#34495e" # Triangle Center Goal
                else:
                    color = "#ecf0f1" # Normal Path Track
                
                cell = tk.Label(self.grid_frame, width=3, height=1, bg=color, relief="solid", bd=1)
                cell.grid(row=r, column=c)
                self.cells[(r, c)] = cell

    def create_controls(self):
        # UI Control panel for rolling dice and showing status
        self.control_frame = tk.Frame(self.root)
        self.control_frame.pack(fill="x", padx=20)

        self.status_label = tk.Label(self.control_frame, text="Red's Turn! Roll the dice.", font=("Arial", 14, "bold"), fg="#ff4d4d")
        self.status_label.pack(side="left", padx=10)

        self.dice_label = tk.Label(self.control_frame, text="🎲", font=("Arial", 24))
        self.dice_label.pack(side="right", padx=10)

        self.roll_btn = tk.Button(self.control_frame, text="Roll Dice", font=("Arial", 12), command=self.roll_dice, bg="#2c3e50", fg="white")
        self.roll_btn.pack(side="right", padx=10)

    def roll_dice(self):
        if self.has_rolled:
            return

        self.dice_value = random.randint(1, 6)
        self.dice_label.config(text=f"🎲 {self.dice_value}")
        self.has_rolled = True

        # Process movement automatically for this mini version
        self.move_token()

    def move_token(self):
        if self.turn == "Red":
            if self.red_pos == -1:
                if self.dice_value == 6:
                    self.red_pos = 0  # Enter board if 6 is rolled
                    messagebox.showinfo("Ludo", "Red piece entered the track!")
            else:
                if self.red_pos + self.dice_value < len(self.red_path):
                    self.red_pos += self.dice_value
                elif self.red_pos + self.dice_value == len(self.red_path) - 1:
                    self.red_pos += self.dice_value
                    messagebox.showinfo("Victory", "Red token reached the center goal!")
                    self.reset_game()
                    return
        else: # Green's Turn
            if self.green_pos == -1:
                if self.dice_value == 6:
                    self.green_pos = 0  # Enter board if 6 is rolled
                    messagebox.showinfo("Ludo", "Green piece entered the track!")
            else:
                if self.green_pos + self.dice_value < len(self.green_path):
                    self.green_pos += self.dice_value
                elif self.green_pos + self.dice_value == len(self.green_path) - 1:
                    self.green_pos += self.dice_value
                    messagebox.showinfo("Victory", "Green token reached the center goal!")
                    self.reset_game()
                    return

        # Redraw positions on the board UI
        self.update_pieces_ui()
        
        # Switch turns if a 6 wasn't rolled
        if self.dice_value != 6 or (self.red_pos == -1 if self.turn == "Red" else self.green_pos == -1):
            self.turn = "Green" if self.turn == "Red" else "Red"
        
        # Update text prompt
        color = "#ff4d4d" if self.turn == "Red" else "#2ecc71"
        self.status_label.config(text=f"{self.turn}'s Turn! Roll the dice.", fg=color)
        self.has_rolled = False

    def update_pieces_ui(self):
        # Clear previous positions dynamically by rebuilding standard background colors
        for r in range(15):
            for c in range(15):
                if r < 6 and c < 6: color = "#ff4d4d"
                elif r > 8 and c > 8: color = "#2ecc71"
                elif r < 6 and c > 8: color = "#f1c40f"
                elif r > 8 and c < 6: color = "#3498db"
                elif 6 <= r <= 8 and 6 <= c <= 8: color = "#34495e"
                else: color = "#ecf0f1"
                self.cells[(r, c)].config(bg=color, text="")

        # Place Red Piece Token visually
        if self.red_pos == -1:
            self.cells[(2, 2)].config(bg="darkred", text="🔴", fg="white")
        else:
            r, c = self.red_path[self.red_pos]
            self.cells[(r, c)].config(bg="darkred", text="🔴", fg="white")

        # Place Green Piece Token visually
        if self.green_pos == -1:
            self.cells[(12, 12)].config(bg="darkgreen", text="🟢", fg="white")
        else:
            r, c = self.green_path[self.green_pos]
            self.cells[(r, c)].config(bg="darkgreen", text="🟢", fg="white")

    def reset_game(self):
        self.red_pos = -1
        self.green_pos = -1
        self.turn = "Red"
        self.has_rolled = False
        self.update_pieces_ui()
        self.status_label.config(text="Red's Turn! Roll the dice.", fg="#ff4d4d")

if __name__ == "__main__":
    root = tk.Tk()
    game = MiniLudo(root)
    root.mainloop()