import tkinter as tk

WIDTH = 480
HEIGHT = 320
RADIUS = 15
FRAME_DELAY = 20

root = tk.Tk()
root.title("Bouncing Ball")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white", highlightthickness=0)
canvas.pack(padx=10, pady=10)

ball = canvas.create_oval(0, 0, 0, 0, fill="#d85c41", outline="")

controls = tk.Frame(root)
controls.pack(pady=(0, 6))

status = tk.StringVar()
tk.Label(root, textvariable=status).pack(pady=(0, 8))

x, y = WIDTH / 2, HEIGHT / 2
dx, dy = 4.0, 3.0
running = False


def draw_ball():
    canvas.coords(ball, x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS)


def update_status():
    state = "Running" if running else "Paused"
    speed = (dx ** 2 + dy ** 2) ** 0.5
    status.set(f"{state} | Speed: {speed:.1f} px/frame")


def animate():
    global x, y, dx, dy

    if running:
        x += dx
        y += dy

        if x <= RADIUS or x >= WIDTH - RADIUS:
            x = max(RADIUS, min(WIDTH - RADIUS, x))
            dx = -dx

        if y <= RADIUS or y >= HEIGHT - RADIUS:
            y = max(RADIUS, min(HEIGHT - RADIUS, y))
            dy = -dy

        draw_ball()

    root.after(FRAME_DELAY, animate)


def start():
    global running
    running = True
    update_status()


def pause():
    global running
    running = False
    update_status()


def reset():
    global x, y, dx, dy, running
    x, y = WIDTH / 2, HEIGHT / 2
    dx, dy = 4.0, 3.0
    running = False
    draw_ball()
    update_status()


def change_speed(factor):
    global dx, dy

    speed = (dx ** 2 + dy ** 2) ** 0.5
    new_speed = max(1, min(18, speed * factor))
    dx *= new_speed / speed
    dy *= new_speed / speed
    update_status()


for text, command in (
    ("Start", start),
    ("Pause", pause),
    ("Reset", reset),
    ("Faster", lambda: change_speed(1.25)),
    ("Slower", lambda: change_speed(0.8)),
):
    tk.Button(controls, text=text, command=command).pack(side="left", padx=4)

reset()
root.after(FRAME_DELAY, animate)
root.mainloop()