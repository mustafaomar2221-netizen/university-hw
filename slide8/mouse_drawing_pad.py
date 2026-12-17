import tkinter as tk

root = tk.Tk()
root.title("Mouse Drawing Pad")
root.geometry("540x410")

brush_size = 6
last_position = None
coordinates = tk.StringVar(value="Move the mouse inside the canvas.")

canvas = tk.Canvas(root, bg="white", highlightthickness=1)
canvas.pack(fill="both", expand=True, padx=10, pady=10)

controls = tk.Frame(root)
controls.pack(fill="x", padx=10, pady=(0, 10))


def show_coordinates(event):
    coordinates.set(f"X: {event.x} | Y: {event.y}")


def start_drawing(event):
    global last_position

    x, y = event.x, event.y
    radius = brush_size / 2
    canvas.create_oval(
        x - radius, y - radius, x + radius, y + radius,
        fill="#2457a7", outline="", tags="drawing",
    )
    last_position = (x, y)
    show_coordinates(event)


def draw(event):
    global last_position

    if last_position is None:
        start_drawing(event)
        return

    old_x, old_y = last_position
    canvas.create_line(
        old_x, old_y, event.x, event.y,
        fill="#2457a7", width=brush_size, capstyle=tk.ROUND, tags="drawing",
    )
    last_position = (event.x, event.y)
    show_coordinates(event)


def stop_drawing(event):
    global last_position
    last_position = None


canvas.bind("<Motion>", show_coordinates)
canvas.bind("<Button-1>", start_drawing)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop_drawing)

tk.Button(
    controls, text="Clear", command=lambda: canvas.delete("drawing")
).pack(side="left")

tk.Label(controls, textvariable=coordinates).pack(side="right")

root.mainloop()