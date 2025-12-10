from turtle import Turtle, Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.bgcolor("black")

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

def show_level_intro(level):
    intro = Turtle()
    intro.hideturtle()
    intro.penup()
    intro.color("yellow")
    intro.goto(0, 40)
    intro.write(f"LEVEL {level}", align="center", font=("Courier", 32, "bold"))
    screen.update()
    time.sleep(1)

    intro.goto(0, 0)
    intro.color("white")
    intro.write("READY...", align="center", font=("Courier", 26, "bold"))
    screen.update()
    time.sleep(1)

    intro.clear()
    intro.goto(0, -20)
    intro.write("GO!", align="center", font=("Courier", 30, "bold"))
    screen.update()
    time.sleep(0.8)

    intro.clear()
    screen.update()


# Show initial level intro
show_level_intro(scoreboard.level)

screen.listen()
screen.onkey(player.go_up, "Up")

game_is_on = True

while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.move_cars()

    # --- DETECT COLLISION WITH CAR ---
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            scoreboard.game_over()
            game_is_on = False

    # --- DETECT SUCCESSFUL CROSSING ---
    if player.is_at_finish_line():
        player.go_to_start()
        car_manager.level_up()
        scoreboard.increase_level()
        show_level_intro(scoreboard.level)

screen.exitonclick()
