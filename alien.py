import turtle as tk
import random
import random


alien_bullets = []
COLORS = ["red", "cyan", "magenta", "orange", "lime", "yellow", "white"] 
class Alien(tk.Turtle):
    def __init__(self, x, y , color):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.color(color)
        self.penup()
        self.goto(x, y)

class AlienArmy:
    def __init__(self):
        self.aliens = []
        self.direction = 1   # 1 = right, -1 = left
        self.step = 10       # horizontal step
        self.start_y = 250   # top row starting y
        self.start_positions = []  # store initial positions for reset

    def create_aliens(self):
        start_x = -200
        start_y = self.start_y
        x = start_x
        y = start_y
        row_colors = random.sample(COLORS, 3)
        for i in range(30):
            row_index = 1//10
            color = row_colors[row_index]
            alien = Alien(x, y , color)
            alien.start_x = x    
            alien.start_y = y
            self.aliens.append(alien)
            self.start_positions.append((x, y))  # save original coordinates
            x += 40
            if (i + 1) % 10 == 0:
                x = start_x
                y -= 40

    def move_aliens(self):
        edge_hit = False
        # Check if any alien hits horizontal edge
        for alien in self.aliens:
            new_x = alien.xcor() + self.step * self.direction
            if new_x > 350 or new_x < -350:
                edge_hit = True
                break

        # Move all aliens horizontally
        for alien in self.aliens:
            alien.setx(alien.xcor() + self.step * self.direction)

        if edge_hit:
            self.direction *= -1
            move_down = 20

            # Find bottom-most alien y
            bottom_y = min(alien.ycor() for alien in self.aliens)

            if bottom_y - move_down >= 100:
                # Move down normally
                for alien in self.aliens:
                    alien.sety(alien.ycor() - move_down)
            else:
                # Reset all aliens to their original positions
                for alien in self.aliens:         # ✅
                    alien.goto(alien.start_x, alien.start_y)
    def fire_bullet(self):
        if self.aliens:
            shooter = random.choice(self.aliens)
            bullet = AlienBullet(shooter.xcor(), shooter.ycor())
            alien_bullets.append(bullet)
class AlienBullet(tk.Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("square")
        self.color("yellow")
        self.shapesize(stretch_wid=0.8, stretch_len=0.2)
        self.penup()
        self.goto(x, y)

    def move(self):
        self.sety(self.ycor() - 10) 
