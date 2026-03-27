import turtle as t
t.speed(90)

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
    t.right(90)
    t.forward(side)
    t.right(135)
    t.forward((2 * side**2)**0.5)
    t.right(135)
    t.right(-alpha)
    t.up()
    t.end_fill()

def square1(x, y, side, color1, color2):
    """
    Draws a square 1
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param color1: color 1
    :param color2: color 2
    :return: None
    """
    triangle(x, y, side, 0, color1)
    triangle(x + side, y - side, side, 180, color2)

def square2(x, y, side, color1, color2):
    """
    Draws a square 2
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param color1: color 1
    :param color2: color 2
    :return: None
    """
    triangle(x, y, side, 90, color1)
    triangle(x - side, y - side, side, -90, color2)


def pic1(x, y, side, color1, color2, color3):
    """
    Draws a picture 1
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param color1: color 1
    :param color2: color 2
    :param color3: color 3
    :return: None
    """
    square1(x, y, side, color1, color2)
    square1(x + side, y - side, side, color1, color2)
    square1(x + 2 * side, y - 2 * side, side, color1, color2)

    square1(x, y - side, side, color2, color3)
    square1(x + side, y - 2 * side, side, color2, color3)

    square1(x, y - 2 * side, side, color3, color2)
    square1(x + 2 * side, y, side, color3, color2)

    square1(x + side, y, side, color2, color1)
    square1(x + 2 * side, y - side, side, color2, color1)

def pic2(x, y, side, color1, color2, color3):
    """
    Draws a picture 2
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param color1: color 1
    :param color2: color 2
    :param color3: color 3
    :return: None
    """
    square2(x, y, side, color2, color3)
    square2(x + 2 * side, y - 2 * side, side, color2, color3)

    square2(x + side, y, side, color1, color2)
    square2(x, y - side, side, color1, color2)

    square2(x + side, y - side, side, color2, color1)
    square2(x + 2 * side, y, side, color2, color1)
    square2(x, y - 2 * side, side, color2, color1)

    square2(x + side, y - 2 * side, side, color3, color2)
    square2(x + 2 * side, y - side, side, color3, color2)

def pic3(x, y, side, color1, color2, color3):
    """
    Draws a picture 3
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param color1: color 1
    :param color2: color 2
    :param color3: color 3
    :return: None
    """
    square1(x, y, side, color2, color1)
    square1(x + side, y - side, side, color2, color1)
    square1(x + 2 * side, y - 2 * side, side, color2, color1)

    square1(x, y - side, side, color1, color2)
    square1(x + side, y - 2 * side, side, color1, color2)

    square1(x, y - 2 * side, side, color2, color3)
    square1(x + 2 * side, y, side, color2, color3)

    square1(x + side, y, side, color3, color2)
    square1(x + 2 * side, y - side, side, color3, color2)

def pic4(x, y, side, color1, color2, color3):
    """
    Draws a picture 4
    :param x: x coordinate
    :param y: y coordinate
    :param side: side length
    :param color1: color 1
    :param color2: color 2
    :param color3: color 3
    :return: None
    """
    square2(x, y, side, color3, color2)
    square2(x + 2 * side, y - 2 * side, side, color3, color2)

    square2(x + side, y, side, color2, color3)
    square2(x, y - side, side, color2, color3)

    square2(x + side, y - side, side, color1, color2)
    square2(x + 2 * side, y, side, color1, color2)
    square2(x, y - 2 * side, side, color1, color2)

    square2(x + side, y - 2 * side, side, color2, color1)
    square2(x + 2 * side, y - side, side, color2, color1)

def pic():
    """
    Draws a result picture
    :return: None
    """
    pic1(0, 0, 20, 'dodgerblue4', 'darkslategray1', 'lightcyan1')
    pic2(80, 0, 20, 'dodgerblue4', 'darkslategray1', 'lightcyan1')
    pic3(60, -60, 20, 'dodgerblue4', 'darkslategray1', 'lightcyan1')
    pic4(20, -60, 20, 'dodgerblue4', 'darkslategray1', 'lightcyan1')
    t.done()

pic()