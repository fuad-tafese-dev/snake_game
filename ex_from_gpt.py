import turtle

# Create the screen
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.tracer(0)  # Turn off automatic screen updates for smoother animation

# Create three turtle objects
turtle_1 = turtle.Turtle(shape="square")
turtle_2 = turtle.Turtle(shape="square")
turtle_3 = turtle.Turtle(shape="square")

# Set the initial positions for the three turtles
turtle_1.penup()
turtle_1.goto(-100, 0)  # Position turtle_1 to the left

turtle_2.penup()
turtle_2.goto(-120, 0)  # Position turtle_2 a bit behind turtle_1

turtle_3.penup()
turtle_3.goto(-140, 0)  # Position turtle_3 a bit behind turtle_2

# Initialize direction
direction = "Right"


# Define functions for keypress actions
def move_forward():
    global direction
    if direction != "Down":  # Prevent turning if moving down
        direction = "Up"


def move_backward():
    global direction
    if direction != "Up":  # Prevent turning if moving up
        direction = "Down"


def turn_left():
    global direction
    if direction != "Right":  # Prevent turning if moving right
        direction = "Left"


def turn_right():
    global direction
    if direction != "Left":  # Prevent turning if moving left
        direction = "Right"


# Function to move the turtles like a snake
def move_turtles():
    global direction
    if turtle_1.xcor() > 400:
        turtle_1.goto(-400, 0)

    # Set heading based on direction
    if direction == "Up":
        turtle_1.setheading(90)
    elif direction == "Down":
        turtle_1.setheading(270)
    elif direction == "Left":
        turtle_1.setheading(180)
    elif direction == "Right":
        turtle_1.setheading(0)

    # Move turtle_3 to the position of turtle_2
    turtle_3.goto(turtle_2.position())
    turtle_3.setheading(turtle_2.heading())

    # Move turtle_2 to the position of turtle_1
    turtle_2.goto(turtle_1.position())
    turtle_2.setheading(turtle_1.heading())

    # Move turtle_1 forward
    turtle_1.forward(20)

    # Schedule the next movement
    screen.update()  # Update the screen after each movement
    screen.ontimer(move_turtles, 100)  # Adjust the timing (in milliseconds) as needed


# Bind functions to arrow key presses
screen.listen()
screen.onkey(move_forward, "Up")  # Press Up arrow to move forward
screen.onkey(move_backward, "Down")  # Press Down arrow to move backward
screen.onkey(turn_left, "Left")  # Press Left arrow to turn left
screen.onkey(turn_right, "Right")  # Press Right arrow to turn right

# Start the movement
move_turtles()

# Keep the window open until clicked
screen.exitonclick()
