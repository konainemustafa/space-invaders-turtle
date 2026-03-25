import turtle as tk

class OuterWall(tk.Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("green")
        self.penup()
        self.speed("fastest")  
        self.goto(-400, 300)
        self.pensize(10)
        self.pendown()



    def draw_rectangle(self):
        width = 800
        height = 600

        for _ in range(2):
            self.forward(width)
            self.right(90)
            self.forward(height)
            self.right(90)

