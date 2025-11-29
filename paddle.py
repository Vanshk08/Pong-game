from turtle import Turtle, Screen
screen = Screen()
paddle = Turtle()
class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=0.1)
        self.penup()
        self.goto(position)


    def paddle_up(self):
        new_y = self.ycor() + 10
        self.goto(self.xcor(), new_y)


    def paddle_down(self):
        new_y = self.ycor() - 10
        self.goto(self.xcor(), new_y)




