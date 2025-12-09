from turtle import Turtle


STARTING_POSITION = (0,-280)
MOVE_DISTANCE = 10
TOP_LIMIT= 280
BOTTOM_LIMIT = -280

class Player(Turtle):
    def __init__(self, ):
        super().__init__()
        self.shape("turtle")
        self.color("white")
        self.penup()
        self.goto(STARTING_POSITION)
        self.setheading(90)

    def go_up(self):
        new_y = self.ycor() + MOVE_DISTANCE
        if new_y < TOP_LIMIT:
            self.goto(self.xcor(),new_y)

    def go_down(self):
        new_y = self.ycor() - MOVE_DISTANCE
        if new_y > BOTTOM_LIMIT:
            self.goto(self.xcor(),new_y)

    def go_to_start(self):
        self.goto(STARTING_POSITION)

    def has_reached_finish(self):
        return self.ycor() > TOP_LIMIT
