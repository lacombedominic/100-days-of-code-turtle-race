import turtle
from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", prompt="Who do you think will win the race?: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
turtles = []
starting_positions = [(-230, -60), (-230, -40), (-230, -20), (-230, 0), (-230, 20), (-230, 40), (-230, 60)]

for color in colors:
    turtle = Turtle()
    turtle.color(color)


# tim = Turtle(shape="turtle")
# tim.penup()
# tim.goto(-230, -60)

# tyge = Turtle()
# tyge.penup()
# tyge.goto(-230, -40)
#
# eloi = Turtle()
# eloi.penup()
# eloi.goto(-230, -20)
#
# lug = Turtle()
# lug.penup()
# lug.goto(-230, 0)
#
# penelope = Turtle()
# penelope.penup()
# penelope.goto(-230, 20)
#
# truman = Turtle()
# truman.penup()
# truman.goto(-230, 40)
#
# vasanti = Turtle()
# vasanti.penup()
# vasanti.goto(-230, 60)

# This will be a turtle race, creating multiple Turtle objects, each has a different state in terms of color and speed.
# The speed of each turtle will be random and the starting point will be along different positions along the vertical axis.

# To start, a pop needs to appear asking the user who they think will win the race based on the color of the Turtle (rainbow colors).
# Turtles start in the middle then go and line up at the start (far left part of the screen).
# Each turtle makes random steps towards the finish line (right edge of the screen). First turtle to reach the far right wins.
# If we picked the wrong a turtle, a message will appear telling us we lost and which color turtle won and vice versa if you win.

screen.exitonclick()