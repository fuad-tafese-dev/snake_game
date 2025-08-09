import time
from turtle import Turtle, Screen
from snake import Snake
from food import Food
from score_bord import ScoreBord
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
snake = Snake()
food = Food()
score_bord = ScoreBord()
screen.listen()
screen.onkey(key="Up", fun=snake.up)
screen.onkey(key="Down", fun=snake.down)
screen.onkey(key="Left", fun=snake.left)
screen.onkey(key="Right", fun=snake.right)
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if food.distance(snake.head) < 18:
        snake.grow()
        food.regenerate()
        score_bord.increase_score()
    if snake.head.xcor() > 300 or snake.head.xcor() < -300 or snake.head.ycor() > 300 or snake.head.ycor() < -300:
        snake.reset()
        score_bord.refresh_score()

    for seg in range(len(snake.segments) - 1):
        if snake.head.distance(snake.segments[seg + 1]) < 10:
            snake.reset()
            score_bord.refresh_score()








screen.exitonclick()