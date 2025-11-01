import turtle
t = turtle.Turtle()
t.color("blue")

s = turtle.Screen()
s.bgcolor("lightblue")
s.setup(400,400)

t.pendown()

for i in range(3):
    t.forward(100)
    t.right(120)
turtle.done()