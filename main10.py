import turtle

t = turtle.Turtle()
t.speed(0)

# малюємо центр сонця
t.color("orange")
t.begin_fill()
t.circle(50)
t.end_fill()

# малюємо промені
t.penup()
t.goto(0,0)
t.pendown()

for i in range(12):
    t.penup()
    t.goto(0,0)
    t.forward(50)
    t.pendown()
    t.forward(60)
    t.backward(60)
    t.right(30)

turtle.done()