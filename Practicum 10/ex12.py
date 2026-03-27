import turtle as t

t.speed(80)

def square(x, y, side,
           alpha, color):
    """
    Draws a square
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param alpha: corner
    :param color: color
    :return: None
    """
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    t.up()
    t.goto(x, y)
    t.down()
    t.right(alpha)
    t.forward(side)
    t.right(90)
    t.forward(side)
    t.right(90)
    t.forward(side)
    t.right(90)
    t.forward(side)
    t.right(90 - alpha)
    t.up()
    t.end_fill()

def triangle(x, y, side,
             alpha, color):
    """
    Draws a triangle
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param alpha: corner
    :param color: color
    :return: None
    """
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    t.up()
    t.goto(x, y)
    t.down()
    t.right(alpha)
    t.forward(side)
    t.right(120)
    t.forward(side)
    t.right(120)
    t.forward(side)
    t.right(120)
    t.right(-alpha)
    t.up()
    t.end_fill()

def circle(x, y, radius,
           alpha, color):
    """
    Draws a circle
    :param x: x coordinate
    :param y: y coordinate
    :param radius: radius
    :param alpha: corner
    :param color: color
    :return: None
    """
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    t.up()
    t.goto(x, y)
    t.down()
    t.right(alpha)
    t.circle(radius)
    t.right(-alpha)
    t.up()
    t.end_fill()

def expic(x, y):
    """
    Draws an original drawing
    :param x: x coordinate
    :param y: y coordinate
    :return: None
    """
    square(x, y, 80, 0, 'tan')
    circle(x + 40, y - 80, 40, 0, 'dimgrey')
    triangle(x, y, 40, 0, 'silver')
    triangle(x + 40, y, 40, 0, 'silver')
    triangle(x + 40, y - 80, 40, 180, 'mistyrose')
    triangle(x + 80, y - 80, 40, 180, 'mistyrose')

def pic(x, y):
    """
    Draws an ornamental drawing
    :param x: x coordinate
    :param y: y coordinate
    :return: None
    """
    expic(x, y)
    expic(x + 80, y)
    expic(x + 160, y)
    expic(x, y - 80)
    expic(x + 80, y - 80)
    expic(x + 160, y - 80)
    expic(x, y - 160)
    expic(x + 80, y - 160)
    expic(x + 160, y - 160)
    t.done()
pic(-100, 100)
