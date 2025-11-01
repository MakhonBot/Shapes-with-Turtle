import turtle
t = turtle.Turtle()
t.color("pink")

s = turtle.Screen()
s.bgcolor("lightblue")
s.setup(400,400)

t.pendown()

for i in range(4):
    t.forward(100)
    t.left(90)

turtle.done()