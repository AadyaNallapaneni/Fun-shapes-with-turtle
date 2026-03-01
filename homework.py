import turtle

turtle.Screen().bgcolor("lightpink")
turtle.title("Fun with shapes")

t = turtle.Turtle()
screen=turtle.Screen
t.speed('fastest')

def draw_color(color, fill):
    t.color(color)
    t.fillcolor(fill)
    t.begin_fill()

draw_color('brown', 'gold')
for i in range(4):
    t.forward(100)
    t.left(90)
t.end_fill()

t.penup()
t.goto(100, 150)
t.pendown()

draw_color('lightgreen', 'green')
t.circle(40)
t.end_fill()


t.penup()
t.goto(-200, 150)
t.pendown()

draw_color('blue', 'lightblue')
for _ in range(3):
    t.forward(100)
    t.left(120)
t.end_fill()
 
def draw_polygon(turtle_obj, sides, length):
    angle = 360 / sides
    for _ in range(sides):
        turtle_obj.forward(length)
        turtle_obj.right(angle)

t.penup()
t.goto(-200, -80)
t.pendown()

draw_color('red','red')
draw_polygon(t, 6, 50)
t.end_fill()

t.penup()
t.goto(-250, 80)
t.pendown()

draw_color('orange','orange')
draw_polygon(t, 8, 50)
t.end_fill()

def draw_rectangle(width, height, color, fill):
    t.color(color)
    t.fillcolor(fill)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()


t.penup()
t.goto(200, 100)
t.setheading(45)
t.pendown()
draw_rectangle(100, 60, "black", "gray")



