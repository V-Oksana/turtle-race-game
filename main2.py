from turtle import Turtle, Screen
import random

s = Screen()
s.setup(500, 400)
is_race_on = False


user_bet = s.textinput("Make your bet!", "Choose a turtle: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
all_turtles = []

x = -230
y = -125

for color in colors:
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(color)
    new_turtle.penup()
    new_turtle.goto(x, y)
    y += 50
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in all_turtles:

        random_distance = random.randint(0, 10)
        turtle.forward(random_distance)

        if turtle.xcor() > 230:
            is_race_on = False
            winner = turtle.pencolor()

            if winner == user_bet:
                print(f"You won! The {winner} turtle won the race!")
            else:
                print(f"You lost! The winner is {winner} turtle.")





s.exitonclick()