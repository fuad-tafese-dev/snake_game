# from turtle import Turtle
# import random
#
#
# class Food(Turtle):
#     def __init__(self):
#         super().__init__()
#         self.shape("circle")
#         self.color("blue")
#         self.penup()
#         self.speed("fastest")
#         self.shapesize(0.5)
#         self.refresh()
#
#     def refresh(self):
#         x = random.randint(-280, 280)
#         y = random.randint(-280, 280)
#         self.goto(x, y)

from turtle import Turtle
import random


class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("circle")
        self.shapesize(0.5)
        self.color("blue")
        self.speed(0)
        self.regenerate()

    def regenerate(self):
        self.goto(x=random.randint(-280, 280), y=random.randint(-280, 280))






