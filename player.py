import turtle as tk

bullets = []  

class Player(tk.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.goto(0, -280)
        self.can_fire=True
        self.cooldown = 800

    def move_left(self):
        x = self.xcor()
        if x - 20 > -390:     
            self.goto(x - 20, self.ycor())

    def move_right(self):
        x = self.xcor()
        if x + 20 < 390:     
            self.goto(x + 20, self.ycor())

    def fire_bullet(self):
        if not self.can_fire:       # ✅ ADD THIS CHECK
            return                  # ✅
        bullet = Bullet(self.xcor(), self.ycor() + 50)
        bullets.append(bullet)
        self.can_fire = False       # ✅ block firing
        tk.ontimer(self.reset_fire, self.cooldown)

    def reset_fire(self):           # ✅ ADD THIS WHOLE METHOD
        self.can_fire = True

class Bullet(tk.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("square")
        self.color("red")
        self.shapesize(stretch_wid=0.8, stretch_len=0.2)
        self.penup()
        self.speed("fastest")
        self.goto(x, y)