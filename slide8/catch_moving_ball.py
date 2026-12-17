import random
import tkinter as tk

WIDTH = 500
HEIGHT = 340
RADIUS = 18

root = tk.Tk()
root.title("Catch the Moving Ball")
root.resizable(False, False)

score = 0
score_text = tk.StringVar(value="Score: 0")
tk.Label(root, textvariable=score_text, font=("Arial", 15, "bold")).pack(pady=8)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white", highlightthickness=0)
canvas.pack(padx=10, pady=(0, 10))

x, y = WIDTH / 2, HEIGHT / 2
dx, dy = 4.0, 3.0

ball = canvas.create_oval(
    x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS,
    fill="#d85c41", outline="", tags="ball",
)


def draw_ball():
    canvas.coords(ball, x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS)


def animate():
    global x, y, dx, dy

    x += dx
    y += dy

    if x <= RADIUS or x >= WIDTH - RADIUS:
        x = max(RADIUS, min(WIDTH - RADIUS, x))
        dx = -dx

    if y <= RADIUS or y >= HEIGHT - RADIUS:
        y = max(RADIUS, min(HEIGHT - RADIUS, y))
        dy = -dy

    draw_ball()
    root.after(20, animate)


def catch_ball(event):
    global score, x, y, dx, dy

    score += 1
    score_text.set(f"Score: {score}")

    # توپ به نیمهٔ مقابل محل کلیک می‌رود تا از زیر ماوس دور شود.
    if event.x < WIDTH / 2:
        x = random.randint(WIDTH // 2 + 2 * RADIUS, WIDTH - RADIUS)
    else:
        x = random.randint(RADIUS, WIDTH // 2 - 2 * RADIUS)

    y = random.randint(RADIUS, HEIGHT - RADIUS)

    if score % 3 == 0:
        speed = (dx ** 2 + dy ** 2) ** 0.5
        factor = min(1.15, 18 / speed)
        dx *= factor
        dy *= factor

    draw_ball()


canvas.tag_bind("ball", "<Button-1>", catch_ball)
root.after(20, animate)
root.mainloop()