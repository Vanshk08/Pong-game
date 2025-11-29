from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time

from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
ball = Ball()
scoreboard = Scoreboard()
screen.tracer(0)
r_paddle = Paddle((380,0))
l_paddle = Paddle((-380,0))

screen.listen()
screen.onkeypress(r_paddle.paddle_up, "Up")
screen.onkeypress(r_paddle.paddle_down, "Down")
screen.onkeypress(l_paddle.paddle_up, "w")
screen.onkeypress(l_paddle.paddle_down, "s")


game_on = True
while game_on:
    screen.update()
    time.sleep(0.01)
    ball.move_ball()


    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()


    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    if ball.xcor() > 380:
        ball.goto(0,0)
        ball.bounce_x()
        scoreboard.r_score += 1
        scoreboard.update_score()


    if ball.xcor() < -380:
        ball.goto(0,0)
        ball.bounce_x()
        scoreboard.l_score += 1
        scoreboard.update_score()





screen.exitonclick()
