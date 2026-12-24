from turtle import Turtle


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("triangle")
        self.color("green")
        self.penup()
        self.setheading(90)
        self.setposition(x=0,y=-250)


    def go_right(self):
       if self.xcor() < 360:
           new_x = self.xcor() + 20
           self.goto(new_x, self.ycor())

    def go_left(self):
        if self.xcor() > -360:
            new_x = self.xcor() - 20
            self.goto(new_x, self.ycor())
