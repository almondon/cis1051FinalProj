#dr rosen pic
import turtle
t = turtle.Turtle()

from PIL import Image, ImageFilter

def getCoords(x,y):
    print(int(x),int(y))

def tracing(img,scale = 1):
    img = img.convert('L') # convert to greyscale, then can take edges
    img = img.filter(ImageFilter.FIND_EDGES) #finds edges, where neighboring pixels have high diff in brightness
    width, height = img.size

    screen = turtle.Screen()
    screen.setup(width*scale+40, height*scale+40)
    screen.setworldcoordinates(0,height,width,0)
    screen.onclick(getCoords)
    screen.tracer(10)#keeping at this speed bc i like to see it develop

    t.speed(1)
    t.penup()
    t.hideturtle()

    for row in range(height-1):
        for col in range(width-1):
            current = img.getpixel((col,row))
            right = img.getpixel((col+1, row))
            below=img.getpixel((col,row+1))

            horizontal = abs(current-right)
            vertical = abs(current-below)

            if horizontal> 57 or vertical >57:
                t.goto(col,row)
                t.dot(scale, 'black')
    screen.update()

img = Image.open('/Users/allisonmonroe/Downloads/dr rosen.jpg')
img.thumbnail((400,400))
tracing(img,2)# makes it twice as large!


turtle.done()


b = turtle.Turtle()
def shading(points, color):
    b.fillcolor(color)
    b.begin_fill()

    b.penup()
    b.goto(points[0])
    b.pendown()

    for point in points[1:]:
        b.goto(point)
    b.goto(points[0])
    b.end_fill()

collar1 = [(139,237),(160,267),(195,179)]

shading(collar1,'blue')
