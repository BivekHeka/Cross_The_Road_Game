from turtle import Turtle , Screen
from player import Player
from car_manager import Car_manager
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=800 , height= 600)
screen.bgcolor("black")
screen.tracer(0)

player = Player()
car_manager = Car_manager()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(player.go_up, "Up")
screen.onkey(player.go_down,"Down")

# car_manager.create_car()   # sometimes create new car
# car_manager.move_cars()    # move all existing cars


game_is_on = True

while game_is_on:
    time.sleep(0.1)
    screen.update()

    # for car in car_manager.all_cars:
    #     if player.distance(car) < 20:
    #         scoreboard.game_over()
    #         game_is_on = False

    #     if player.has_reached_finish():
    #         player.go_to_start()
    #         car_manager.level_up_speed()
    #         scoreboard.increase_level()

screen.exitonclick()