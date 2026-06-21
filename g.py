import tkinter as tk
import random as ran

root = tk.Tk()
root.geometry("500x500")
root.title("game")

canvas = tk.Canvas(root, width=500, height=500, bg="black")
canvas.pack()

# 🐍 مار (لیست از تکه‌ها)
snake = []

player = canvas.create_rectangle(240, 240, 260, 260, fill="pink")
snake.append(player)

item = canvas.create_oval(200, 200, 220, 220, fill="yellow")

score = 0
text_score = canvas.create_text(50, 20, text="score:0", fill="white")

dx = 5
dy = 0

# ---------------- حرکت مار ----------------
def move():
    global dx, dy

    # حرکت بدن
    for i in range(len(snake)-1, 0, -1):
        coords = canvas.coords(snake[i-1])
        canvas.coords(
            snake[i],
            coords[0],
            coords[1],
            coords[2],
            coords[3]
        )

    # حرکت سر
    canvas.move(snake[0], dx, dy)

    check_collision()
    root.after(150, move)

# ---------------- کنترل ----------------
def left(event):
    global dx, dy
    dx = -10
    dy = 0

def right(event):
    global dx, dy
    dx = 10
    dy = 0

def up(event):
    global dx, dy
    dx = 0
    dy = -10

def down(event):
    global dx, dy
    dx = 0
    dy = 10

# ---------------- برخورد ----------------
def check_collision():
    global score

    head = canvas.coords(snake[0])
    food = canvas.coords(item)

    if (
        head[2] > food[0] and
        head[0] < food[2] and
        head[3] > food[1] and
        head[1] < food[3]
    ):
        score += 1
        canvas.itemconfig(text_score, text=f"score: {score}")

        # جابجایی غذا
        x = ran.randint(20, 480)
        y = ran.randint(20, 480)
        canvas.coords(item, x, y, x+20, y+20)

        # ➕ رشد مار (اینجا تغییر اصلیه)
        new_part = canvas.create_rectangle(0, 0, 10, 10, fill="pink")
        snake.append(new_part)

# ---------------- کیبورد ----------------
root.bind("<Right>", right)
root.bind("<Left>", left)
root.bind("<Up>", up)
root.bind("<Down>", down)

move()
root.mainloop()
