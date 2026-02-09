import tkinter as tk
import random
import os

# ---------------- CONFIG ----------------
WIDTH = 500
HEIGHT = 500
CELL_SIZE = 20
SPEED = 200
TOP_BORDER = 30   # Space reserved for score
HIGH_SCORE_FILE = "high_score.txt"
# ----------------------------------------


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake Game - Tkinter")

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.root.bind("<KeyPress>", self.change_direction)

        self.load_high_score()
        self.reset_game()

    def load_high_score(self):
        self.high_score = 0
        if os.path.exists(HIGH_SCORE_FILE):
            try:
                with open(HIGH_SCORE_FILE, "r") as f:
                    self.high_score = int(f.read().strip())
            except ValueError:
                self.high_score = 0

    def save_high_score(self):
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(self.high_score))

    def reset_game(self):
        self.canvas.delete("all")
        self.running = True
        self.score = 0
        self.direction = "Right"

        # Score text
        self.score_text = self.canvas.create_text(
            10, 10, anchor="w",
            fill="white", text="Score: 0",
            font=("Arial", 12, "bold")
        )

        # High Score text
        self.high_score_text = self.canvas.create_text(
            WIDTH - 10, 10, anchor="e",
            fill="yellow", text=f"High Score: {self.high_score}",
            font=("Arial", 12, "bold")
        )

        # ---------- TOP BORDER ----------
        self.canvas.create_rectangle(
            0,
            TOP_BORDER,
            WIDTH,
            TOP_BORDER + 2,
            fill="white",
            outline=""
        )

        # Initial snake
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.snake_rects = []

        for x, y in self.snake:
            rect = self.canvas.create_rectangle(
                x, y, x + CELL_SIZE, y + CELL_SIZE,
                fill="green", outline=""
            )
            self.snake_rects.append(rect)

        self.spawn_food()
        self.move_snake()

    def spawn_food(self):
        while True:
            x = random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
            y = random.randint(
                TOP_BORDER // CELL_SIZE,
                (HEIGHT - CELL_SIZE) // CELL_SIZE
            ) * CELL_SIZE
            if (x, y) not in self.snake:
                break

        self.food = (x, y)
        self.food_rect = self.canvas.create_rectangle(
            x, y, x + CELL_SIZE, y + CELL_SIZE,
            fill="red", outline=""
        )

    def change_direction(self, event):
        key = event.keysym
        opposite = {
            "Up": "Down",
            "Down": "Up",
            "Left": "Right",
            "Right": "Left"
        }

        if key in opposite and opposite[key] != self.direction:
            self.direction = key

        if not self.running and key.lower() == "r":
            self.reset_game()

    def move_snake(self):
        if not self.running:
            return

        head_x, head_y = self.snake[0]

        if self.direction == "Up":
            new_head = (head_x, head_y - CELL_SIZE)
        elif self.direction == "Down":
            new_head = (head_x, head_y + CELL_SIZE)
        elif self.direction == "Left":
            new_head = (head_x - CELL_SIZE, head_y)
        else:
            new_head = (head_x + CELL_SIZE, head_y)

        # ---------- COLLISION ----------
        if (
            new_head[0] < 0
            or new_head[0] >= WIDTH
            or new_head[1] < TOP_BORDER
            or new_head[1] >= HEIGHT
            or new_head in self.snake
        ):
            self.game_over()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.canvas.itemconfig(
                self.score_text, text=f"Score: {self.score}"
            )
            self.canvas.delete(self.food_rect)
            self.spawn_food()
        else:
            self.snake.pop()
            self.canvas.delete(self.snake_rects.pop())

        rect = self.canvas.create_rectangle(
            new_head[0], new_head[1],
            new_head[0] + CELL_SIZE, new_head[1] + CELL_SIZE,
            fill="green", outline=""
        )
        self.snake_rects.insert(0, rect)

        self.root.after(SPEED, self.move_snake)

    def game_over(self):
        self.running = False

        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
            self.canvas.itemconfig(
                self.high_score_text, text=f"High Score: {self.high_score}"
            )

        self.canvas.create_text(
            WIDTH // 2, HEIGHT // 2,
            fill="white",
            font=("Arial", 24, "bold"),
            text="GAME OVER"
        )
        self.canvas.create_text(
            WIDTH // 2, HEIGHT // 2 + 40,
            fill="white",
            font=("Arial", 14),
            text="Press R to Restart"
        )


# ---------- RUN ----------
if __name__ == "__main__":
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()
