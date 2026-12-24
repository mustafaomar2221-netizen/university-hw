from turtle import Turtle


class Alien(Turtle):
    def __init__(self):
        super().__init__()
        self.all_aliens = []
        self.move_distance = 3
        self.create_fleet()

    def create_fleet(self):
        y_positions = [220, 180, 140]
        x_positions = [-250, -180, -110, -40, 30, 100, 170, 240]

        for y in y_positions:
            for x in x_positions:
                alien = Turtle("square")
                alien.color("red")
                alien.shapesize(stretch_wid=1, stretch_len=1.5)
                alien.penup()
                alien.goto(x, y)
                self.all_aliens.append(alien)

    def move_aliens(self):
        # Step 1: Check ALL aliens FIRST to see if ANY reached the edge
        bounce_and_drop = False
        for alien in self.all_aliens:
            if alien.xcor() > 360 or alien.xcor() < -360:
                bounce_and_drop = True
                break

        # Step 2: If an edge was hit, update direction and move everyone DOWN once
        if bounce_and_drop:
            self.move_distance *= -1
            for alien in self.all_aliens:
                alien.sety(alien.ycor() - 15)

        # Step 3: Move all aliens horizontally
        for alien in self.all_aliens:
            alien.setx(alien.xcor() + self.move_distance)



