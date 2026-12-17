import tkinter as tk


class InteractiveAnimation:
    WIDTH = 500
    HEIGHT = 340
    PLAYER_SIZE = 28
    PLAYER_STEP = 12
    BALL_RADIUS = 12

    def __init__(self, root):
        self.root = root
        root.title("Interactive Animation")
        root.resizable(False, False)

        canvas_frame = tk.Frame(root)
        canvas_frame.pack(padx=10, pady=10)

        self.canvas = tk.Canvas(
            canvas_frame, width=self.WIDTH, height=self.HEIGHT,
            bg="white", highlightthickness=0,
        )
        self.canvas.pack()

        controls = tk.Frame(root)
        controls.pack(pady=(0, 6))

        for text, command in (
            ("Start", self.start),
            ("Pause", self.pause),
            ("Reset", self.reset),
        ):
            tk.Button(controls, text=text, command=command).pack(side="left", padx=5)

        status_frame = tk.Frame(root)
        status_frame.pack(fill="x", padx=10, pady=(0, 10))

        self.status = tk.StringVar()
        tk.Label(status_frame, textvariable=self.status).pack(anchor="w")
        tk.Label(
            status_frame, text="Arrow keys: Move player | Click or drag: Move target"
        ).pack(anchor="w")

        self.target = self.canvas.create_oval(
            0, 0, 0, 0, fill="#f4d35e", outline="", state="hidden"
        )
        self.player = self.canvas.create_rectangle(0, 0, 0, 0, fill="#2457a7", outline="")
        self.ball = self.canvas.create_oval(0, 0, 0, 0, fill="#d85c41", outline="")

        self.directions = {
            "Left": (-self.PLAYER_STEP, 0),
            "Right": (self.PLAYER_STEP, 0),
            "Up": (0, -self.PLAYER_STEP),
            "Down": (0, self.PLAYER_STEP),
        }

        for key in self.directions:
            root.bind(f"<{key}>", self.move_player)

        self.canvas.bind("<Button-1>", self.set_target)
        self.canvas.bind("<B1-Motion>", self.set_target)

        self.reset()
        root.after(20, self.animate)

    def draw_player(self):
        self.canvas.coords(
            self.player, self.player_x, self.player_y,
            self.player_x + self.PLAYER_SIZE, self.player_y + self.PLAYER_SIZE,
        )

    def draw_ball(self):
        radius = self.BALL_RADIUS
        self.canvas.coords(
            self.ball, self.ball_x - radius, self.ball_y - radius,
            self.ball_x + radius, self.ball_y + radius,
        )

    def move_player(self, event):
        dx, dy = self.directions[event.keysym]
        self.player_x = max(0, min(self.WIDTH - self.PLAYER_SIZE, self.player_x + dx))
        self.player_y = max(0, min(self.HEIGHT - self.PLAYER_SIZE, self.player_y + dy))
        self.draw_player()
        self.update_status()

    def set_target(self, event):
        radius = 10
        x = max(radius, min(self.WIDTH - radius, event.x))
        y = max(radius, min(self.HEIGHT - radius, event.y))

        self.canvas.focus_set()
        self.canvas.coords(self.target, x - radius, y - radius, x + radius, y + radius)
        self.canvas.itemconfigure(self.target, state="normal")
        self.target_position = (x, y)
        self.update_status()

    def animate(self):
        if self.running:
            radius = self.BALL_RADIUS
            self.ball_x += self.dx
            self.ball_y += self.dy

            if self.ball_x <= radius or self.ball_x >= self.WIDTH - radius:
                self.ball_x = max(radius, min(self.WIDTH - radius, self.ball_x))
                self.dx = -self.dx

            if self.ball_y <= radius or self.ball_y >= self.HEIGHT - radius:
                self.ball_y = max(radius, min(self.HEIGHT - radius, self.ball_y))
                self.dy = -self.dy

            self.draw_ball()

        self.root.after(20, self.animate)

    def update_status(self):
        state = "Running" if self.running else "Paused"
        speed = (self.dx ** 2 + self.dy ** 2) ** 0.5

        target_info = "—"
        if self.target_position is not None:
            x, y = self.target_position
            target_info = f"({x}, {y})"

        self.status.set(
            f"{state} | Player: ({self.player_x}, {self.player_y}) | "
            f"Target: {target_info} | Ball: {speed:.1f} px/frame"
        )

    def start(self):
        self.running = True
        self.canvas.focus_set()
        self.update_status()

    def pause(self):
        self.running = False
        self.canvas.focus_set()
        self.update_status()

    def reset(self):
        self.running = False
        self.player_x, self.player_y = 25, 25
        self.ball_x, self.ball_y = self.WIDTH // 2, self.HEIGHT // 2
        self.dx, self.dy = 4, 3
        self.target_position = None

        self.canvas.itemconfigure(self.target, state="hidden")
        self.draw_player()
        self.draw_ball()
        self.canvas.focus_set()
        self.update_status()


if __name__ == "__main__":
    root = tk.Tk()
    app = InteractiveAnimation(root)
    root.mainloop()