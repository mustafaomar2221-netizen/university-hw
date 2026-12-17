import tkinter as tk

WIDTH = 480
HEIGHT = 320
SIZE = 32
STEP = 12

root = tk.Tk()
root.title("Keyboard-Controlled Player")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white", highlightthickness=0)
canvas.pack(padx=10, pady=10)

player = canvas.create_rectangle(0, 0, SIZE, SIZE, fill="#2457a7", outline="")
coordinates = tk.StringVar()

tk.Label(root, text="Arrow keys: Move | R: Reset").pack()
tk.Label(root, textvariable=coordinates).pack(pady=8)

directions = {
    "Left": (-STEP, 0),
    "Right": (STEP, 0),
    "Up": (0, -STEP),
    "Down": (0, STEP),
}


def place_player(x, y):
    x = max(0, min(WIDTH - SIZE, x))
    y = max(0, min(HEIGHT - SIZE, y))

    canvas.coords(player, x, y, x + SIZE, y + SIZE)
    coordinates.set(f"Player x: {x:.0f} | y: {y:.0f}")


def reset_player(event=None):
    place_player((WIDTH - SIZE) / 2, (HEIGHT - SIZE) / 2)


def move_player(event):
    dx, dy = directions[event.keysym]
    x, y, _, _ = canvas.coords(player)
    place_player(x + dx, y + dy)


for key in directions:
    root.bind(f"<{key}>", move_player)

root.bind("<KeyPress-r>", reset_player)
root.bind("<KeyPress-R>", reset_player)

reset_player()
root.mainloop()