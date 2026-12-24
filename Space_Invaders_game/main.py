import time
from turtle import Screen
from player import Player
from bullet import Bullet
from alien import Alien
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Space Invaders")
screen.tracer(0)

player = Player()
bullet = Bullet()
alien = Alien()
scoreboard = Scoreboard()

# --- Key State Tracking ---
is_space_pressed = False


def space_pressed():
    global is_space_pressed
    is_space_pressed = True


def space_released():
    global is_space_pressed
    is_space_pressed = False


screen.listen()
screen.onkeypress(player.go_left, "Left")
screen.onkeypress(player.go_right, "Right")

# Bind both press and release events for the Spacebar
screen.onkeypress(space_pressed, "space")
screen.onkeyrelease(space_released, "space")

game_is_on = True

while game_is_on:
    time.sleep(0.01)
    screen.update()

    # Continuously fire as long as Spacebar is held down
    if is_space_pressed:
        bullet.fire(player.xcor(), player.ycor())

    bullet.move()
    alien.move_aliens()

    # 1. Bullet vs Alien Collision
    if bullet.is_fired:
        for single_alien in alien.all_aliens[:]:
            if bullet.distance(single_alien) < 25:
                single_alien.hideturtle()
                alien.all_aliens.remove(single_alien)

                bullet.hideturtle()
                bullet.goto(0, -1000)
                bullet.is_fired = False

                scoreboard.increase_score()
                break

    # 2. Check Win Condition
    if len(alien.all_aliens) == 0:
        bullet.hideturtle()
        bullet.is_fired = False
        screen.update()
        scoreboard.you_win()
        game_is_on = False

    # 3. Check Loss Condition
    for single_alien in alien.all_aliens:
        if single_alien.distance(player) < 20 or single_alien.ycor() < -230:
            scoreboard.game_over()
            game_is_on = False

screen.mainloop()