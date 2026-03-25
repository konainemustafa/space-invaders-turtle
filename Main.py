import turtle as tk
from player import Player , Bullet , bullets
from alien import AlienArmy , alien_bullets
from outer_wall import OuterWall
from score_board import Scoreboard




walls = OuterWall()
player=Player()
aliens = AlienArmy()
scoreboard = Scoreboard()

screen=tk.Screen()
screen.setup(width=800 , height=600)
screen.bgcolor("black")
screen.title("Space Invaders")
screen.tracer(0)
walls.draw_rectangle()
screen.listen()
screen.onkeypress(player.move_left , "Left")
screen.onkeypress(player.move_right , "Right")
screen.onkeypress(player.fire_bullet, "space")

aliens.create_aliens()  

def move_bullets():
    for bullet in bullets[:]:
        bullet.sety(bullet.ycor() + 5)  # smaller step for slower bullets
        if bullet.ycor() > 300:
            bullet.hideturtle()
            bullets.remove(bullet)
    screen.ontimer(move_bullets, 50)  # call again after 50 ms

def move_all_aliens():
    aliens.move_aliens()
    screen.ontimer(move_all_aliens, 300)  # move every 300 ms

def move_alien_bullets():
    for bullet in alien_bullets[:]:
        bullet.sety(bullet.ycor() - 5)

        if bullet.ycor() < -300:
            bullet.hideturtle()
            alien_bullets.remove(bullet)

    screen.ontimer(move_alien_bullets, 50)

def aliens_fire():
    aliens.fire_bullet()
    screen.ontimer(aliens_fire, 500) 

move_bullets()
move_all_aliens()
move_alien_bullets()
aliens_fire()

game_on=True
while game_on:
    screen.update()
    for bullet in bullets[:]:
        for alien in aliens.aliens[:]:
            if bullet.distance(alien) < 20:
                alien.hideturtle()
                aliens.aliens.remove(alien)

                bullet.hideturtle()
                bullets.remove(bullet)
                scoreboard.increase_score()
                
    for ab in alien_bullets[:]:
        if ab.distance(player) < 20:
            player.hideturtle()
            alien_bullets.remove(ab)
            game_on = False   
            scoreboard.final()
            break
       


    

    





screen.exitonclick()