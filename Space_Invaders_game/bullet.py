from turtle import Turtle


class Bullet(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=0.5, stretch_len=0.2)
        self.color("yellow")
        self.penup()
        self.hideturtle()
        self.is_fired = False

    def fire(self, player_x, player_y):
        if not self.is_fired:
            self.goto(player_x, player_y + 10)
            self.showturtle()
            self.is_fired = True

    def move(self):
        if self.is_fired:
            self.goto(self.xcor(), self.ycor() + 15)

            if self.ycor() > 280:
                self.hideturtle()
                self.is_fired = False

