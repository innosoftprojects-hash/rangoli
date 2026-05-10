import turtle

# Setup
screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink"]

# Function to draw petals
def draw_flower(radius, angle, petals):
    for i in range(petals):
        pen.color(colors[i % len(colors)])
        for _ in range(2):
            pen.circle(radius, angle)
            pen.left(180 - angle)
        pen.left(360 / petals)

# Draw multiple layers (big rangoli)
sizes = [60, 100, 140, 180]

for size in sizes:
    draw_flower(size, 60, 36)

# Outer big circle
pen.penup()
pen.goto(0, -220)
pen.pendown()
pen.color("white")
pen.circle(220)

# Center circle
pen.penup()
pen.goto(0, -30)
pen.pendown()
pen.color("gold")
pen.begin_fill()
pen.circle(30)
pen.end_fill()

pen.hideturtle()
turtle.done()
