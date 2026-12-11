#Jhulyana Timberlake
#12/7/26
#P4LAB1
#Use turtle and loops to draw a square


#Import the library
import turtle

#Create a turtle window and drawing object
win = turtle.Screen()
pen = turtle.Turtle()


#Set turtle options
pen.pensize(3)
pen.pencolor("green")
pen.shape("arrow")

#Code to draw the shapes
for side in range(4):
    pen.forward(200)
    pen.right(90)

#while loop that executes 3 times
sides = 3

while sides > 0:
    pen.forward(200)
    pen.left(120)
    sides = sides - 1

#Another while loop that executes 5 times
#So I can draw a square

for side in range(2):
    pen.forward(200)
    pen.right(90)

pen.forward(50)
pen.right(90)

#Making the door of the house
for side in range(2):
    pen.forward(100)
    pen.left(90)
pen.forward(100)
#Wait for user to close window
win.mainloop()