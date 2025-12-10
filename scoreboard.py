from turtle import Turtle

ALIGN = "left"  # left-align is safer near screen edge
FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.penup()
        self.color("red")
        # Place near top-left corner with safe margin
        self.goto(-280, 260)
        self.update_scoreboard()

    def update_scoreboard(self):
        """Clear previous text and write current level."""
        self.clear()
        self.write(f"Level: {self.level}", align=ALIGN, font=FONT)

    def increase_level(self):
        """Increment level and update display."""
        self.level += 1
        self.update_scoreboard()

    def game_over(self):
        """Show GAME OVER text in center of screen."""
        self.goto(0, 0)
        self.color("red")
        self.write("GAME OVER", align="center", font=("Courier", 36, "bold"))
