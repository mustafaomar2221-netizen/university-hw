
import tkinter as tk

root = tk.Tk()
root.title("Mouse Event Tracker")
root.geometry("540x380")

coordinates = tk.StringVar(value="X: — | Y: —")
click_status = tk.StringVar(value="No click yet")
double_clicks = tk.IntVar(value=0)
mouse_status = tk.StringVar(value="Mouse is outside the area.")

tk.Label(root, text="Mouse Event Tracker", font=("Arial", 16, "bold")).pack(pady=8)

tracking_area = tk.Frame(root, bg="#dceafa", height=200)
tracking_area.pack(fill="both", expand=True, padx=15, pady=8)

tk.Label(root, textvariable=coordinates).pack()
tk.Label(root, textvariable=click_status).pack()
tk.Label(root, textvariable=double_clicks).pack()
tk.Label(root, textvariable=mouse_status).pack(pady=(0, 10))


def show_coordinates(event):
    coordinates.set(f"X: {event.x} | Y: {event.y}")


def left_click(event):
    click_status.set("Left Click")


def double_click(event):
    double_clicks.set(double_clicks.get() + 1)
    click_status.set(f"Double clicks: {double_clicks.get()}")


def mouse_enter(event):
    mouse_status.set("Mouse entered the area.")


def mouse_leave(event):
    mouse_status.set("Mouse left the area.")
    coordinates.set("X: — | Y: —")


tracking_area.bind("<Motion>", show_coordinates)
tracking_area.bind("<Button-1>", left_click)
tracking_area.bind("<Double-Button-1>", double_click)
tracking_area.bind("<Enter>", mouse_enter)
tracking_area.bind("<Leave>", mouse_leave)

root.mainloop()