import turtle

screen = turtle.Screen()
screen.bgcolor('lightpink')

my_loli= turtle.Turtle()
my_loli.shape('turtle')
my_loli.speed(0)

def up():
    my_loli.setheading(90)
    my_loli.forward(20)
def down():
    my_loli.setheading(270)
    my_loli.forward(20)
def left():
    my_loli.setheading(180)
    my_loli.forward(20)
def right():
    my_loli.setheading(0)
    my_loli.forward(20)
def jump():
    my_loli.forward(50)
def clear_screen():
    my_loli.clear()
def color_red():
    my_loli.pencolor('red')
def color_blue():
    my_loli.pencolor('blue')
def color_green():
    my_loli.pencolor('purple')
def pen_up():
    my_loli.penup()
def pen_down():
    my_loli.pendown()

screen.listen()
screen.onkey(up, 'w')
screen.onkey(down, 's')
screen.onkey(left, 'a')
screen.onkey(right, 'd')
screen.onkey(jump, 'space')
screen.onkey(clear_screen, 'c')
screen.onkey(color_red, '1')
screen.onkey(color_blue, '2')
screen.onkey(color_green, '3')
screen.onkey(pen_up, 'e') 
screen.onkey(pen_down, 'r')
screen.mainloop()