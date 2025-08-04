import turtle #Used to create graphics and control turtle objects.
import random #Helps in moving the turtles randomly, the race is unprecdictable

screen = turtle.Screen()
screen.title("Turtle Race") #sets the window title
screen.bgcolor("lightblue") #For background color

finishLine = 200 #This section draws the vertical finish line at x=200
line = turtle.Turtle()
line.penup() #Draw lines when moving to the start point
line.goto(finishLine, 150)
line.pendown()
line.right(90)
line.forward(300)
line.hideturtle()

colors = ['red', 'green', 'blue', 'orange', 'purple'] #A list of colors for the turtles

turtles = [] #Empty list where we will store the turtle objects
start_y = 100 #controls the vertical position(Y-axis) of each trutle

for color in colors:
    t = turtle.Turtle(shape='turtle')
    t.color(color)
    t.penup()
    t.goto(-200, start_y) #Puts all turtles at the starting line on the left side.
    t.pendown()
    turtles.append(t) #Adds the turtle to the list so we can control them later
    start_y -=50 #Move each next turtle down by 50 pixels

winner = None #This is main race loop
while not winner:
    for t in turtles:
        t.forward(random.randint(1, 5))
        if t.xcor() >= finishLine: #check the current horizontal position of the turtle
            winner = t
            break

#Display the Winner
print(f"The Winner is the {winner.color()[0]} turtle!!")

screen.mainloop()  #Keeps the turtle graphics window open until you close it manually.