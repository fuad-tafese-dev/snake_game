# from turtle import Turtle
#
# STARTING_POSITION = [(0, 0),  (0, -20), (0, -40)]
#
#
# class Snake:
#     def __init__(self):
#         self.segments = []
#         self.position = 0
#         self.make_snake()
#         self.head = self.segments[0]
#
#     def make_snake(self):
#         for position in STARTING_POSITION:
#             self.add_segment(position)
#
#     def add_segment(self, n):
#         new_turtle = Turtle("square")
#         new_turtle.color("white")
#         new_turtle.penup()
#         new_turtle.goto(n)
#         self.segments.append(new_turtle)
#
#     def grow(self):
#         self.add_segment(self.segments[-1].position())
#
#     def move(self):
#         for i in range(len(self.segments) - 1, 0, -1):
#             self.segments[i].goto(self.segments[i - 1].position())
#         self.head.forward(20)
#
#     def up(self):
#         if self.head.heading() != 270:  # Prevent moving in the opposite direction
#             self.head.setheading(90)
#
#     def down(self):
#         if self.head.heading() != 90:  # Prevent moving in the opposite direction
#             self.head.setheading(270)
#
#     def left(self):
#         if self.head.heading() != 0:  # Prevent moving in the opposite direction
#             self.head.setheading(180)
#
#     def right(self):
#         if self.head.heading() != 180:  # Prevent moving in the opposite direction
#             self.head.setheading(0)

from turtle import Turtle


class Snake:
    def __init__(self):
        self.segments = []
        self.starting_x_position = 0
        self.create_snake_segment()
        self.head = self.segments[0]

    def create_snake_segment(self,):
        for _ in range(3):
            self.add_segment(cor_of_x=self.starting_x_position, cor_of_y=0)
            self.starting_x_position -= 20

    def add_segment(self, cor_of_x, cor_of_y):
        new_turtle = Turtle("square")
        new_turtle.color("white")
        new_turtle.penup()
        new_turtle.goto(x=cor_of_x, y=cor_of_y)
        self.segments.append(new_turtle)

    def grow(self):
        self.add_segment(cor_of_x=self.segments[-1].xcor(), cor_of_y=self.segments[-1].ycor())

    def move(self):
        for seg_no in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_no - 1].xcor()
            new_y = self.segments[seg_no - 1].ycor()
            self.segments[seg_no].goto(new_x, new_y)
        self.head.forward(20)

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.create_snake_segment()
        self.head = self.segments[0]