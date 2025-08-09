# from turtle import Turtle
# from food import Food
#
#
# class ScoreBord(Turtle):
#     def __init__(self):
#         super().__init__()
#         self.hideturtle()
#         self.penup()
#         self.color("white")
#         self.goto(x=0, y=280)
#         self.pendown()
#         self.scores = 0
#         self.increase_score()
#
#     def increase_score(self):
#         self.clear()
#         self.write(f"Score:  {self.scores}", align="center", font=("Arial", 14, "bold"))
#         self.scores += 1
#
#     def game_over(self):
#         self.goto(x=0, y=0)
#         self.write("GAME OVER", align="center", font=("Arial", 20, "bold"))
with open("data.txt") as file:
    score = file.read()
HIGH_SCORE = int(score)
from turtle import Turtle


class ScoreBord(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.speed(0)
        self.high_score = HIGH_SCORE
        self.score = 0
        self.goto(x=-10, y=275)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(arg=f"Score {self.score} High_Score {self.high_score}", align="center", font=("Courier", 16, "normal"))

    def increase_score(self):
        self.score += 1
        self.update_score()

    def refresh_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", mode="w") as file:
                file.write(f"{self.high_score}")

        self.score = 0
        self.update_score()





