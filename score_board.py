import turtle as tk

class Scoreboard(tk.Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(0, 270)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=("Courier", 28, "normal"))

    def increase_score(self):
        self.score += 1
        self.update_score()
    def final(self):
        self.goto(0, 40)
        self.write("GAME OVER", align="center", font=("Courier", 40, "bold"))
        self.goto(0, -20)
        self.write(f"Final Score: {self.score}", align="center", font=("Courier", 20, "normal"))