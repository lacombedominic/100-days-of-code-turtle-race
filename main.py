from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", prompt="Who do you think will win the race?: ").lower()
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
turtles = []
starting_positions = [(-230, -60), (-230, -40), (-230, -20), (-230, 0), (-230, 20), (-230, 40)]

for color, start in zip(colors, starting_positions):
    t = Turtle()
    t.shape("turtle")
    t.color(color)
    t.penup()
    t.goto(start)
    turtles.append(t)

race_active = True

while race_active:
    for turtle in turtles:
        turtle.forward(random.randint(0, 10))
        if turtle.xcor() > 230:
            race_active = False

# This will be a turtle race, creating multiple Turtle objects, each has a different state in terms of color and speed.
# The speed of each turtle will be random and the starting point will be along different positions along the vertical axis.

# To start, a pop needs to appear asking the user who they think will win the race based on the color of the Turtle (rainbow colors).
# Turtles start in the middle then go and line up at the start (far left part of the screen).
# Each turtle makes random steps towards the finish line (right edge of the screen). First turtle to reach the far right wins.
# If we picked the wrong a turtle, a message will appear telling us we lost and which color turtle won and vice versa if you win.

screen.exitonclick()