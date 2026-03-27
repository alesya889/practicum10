import turtle
import random
screen = turtle.Screen()
screen.setup(900, 600)
screen.bgcolor('midnightblue')
t = turtle.Turtle()
t.speed(20000)

def stars(c):
    """
    Draws stars
    :param c: quantity of stars
    :return: None
    """
    for _ in range(c):
        x = random.randint(-450, 450)
        y = random.randint(-300, 300)
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.dot(random.randint(1, 3), 'white')

def windows(fx, fy, width, height):
    """
    Draws windows
    :param fx: first coordinate x
    :param fy: first coordinate y
    :param width: width
    :param height: height
    :return: None
    """
    windowsize = 10
    indent = 20

    for x in range(fx + indent, fx + width - indent, 25):
        for y in range(fy + indent, fy + height - indent, 30):
            if random.random() > 0.4:
                t.penup()
                t.goto(x, y)
                t.pendown()
                t.fillcolor(random.choice(['gold', 'darkslategray3',
                                           'goldenrod1', 'khaki2']))
                t.begin_fill()
                for _ in range(4):
                    t.forward(windowsize)
                    t.left(90)
                t.end_fill()

def building(x, y, width, height, color):
    """
    Draws building
    :param x: x coordinate
    :param y: y coordinate
    :param width: width
    :param height: height
    :param color: color
    :return: None
    """
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.color(color)
    t.begin_fill()

    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()
    windows(x, y, width, height)

def pic1():
    """
    Draws pic1
    :return:
    """
    stars(80)
    startx = -450
    while startx < 450:
        b_width = random.randint(60, 90)
        b_height = random.randint(300, 540)
        building(startx, -300, b_width, b_height, '#01153E')
        startx += b_width

def pic2():
    """
    Draws pic2
    :return: None
    """
    startx = -450
    while startx < 450:
        b_width = random.randint(60, 120)
        b_height = random.randint(150, 450)
        building(startx, -300, b_width, b_height, 'black')
        startx += b_width

pic1()
pic2()
screen.mainloop()