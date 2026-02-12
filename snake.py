import turtle
import time
import random

# Window setup
wn = turtle.Screen()
wn.title("Snake")
wn.bgcolor("darkolivegreen")
wn.setup(width=600, height=600)
wn.tracer(0)

# Snake head
head = turtle.Turtle()
head.shape("square")
head.color("red")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Segments list (still needed for snake body)
segments = []

# Score system
score = 0
high_score = 0

# Scoreboard
score_pen = turtle.Turtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.hideturtle()
score_pen.goto(0, 260)
score_pen.write("Score: 0  |  High Score: 0", align="center", font=("Courier", 24, "normal"))

def update_score():
    score_pen.clear()
    score_pen.write(
        f"Score: {score}  |  High Score: {high_score}",
        align="center",
        font=("Courier", 24, "normal")
    )

# Movement functions
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

# Move the snake
def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    elif head.direction == "down":
        head.sety(head.ycor() - 20)
    elif head.direction == "left":
        head.setx(head.xcor() - 20)
    elif head.direction == "right":
        head.setx(head.xcor() + 20)

# Main game loop using ontimer
def game_loop():
    global score, high_score
    wn.update()

    # Move tail segments
    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # Wall collision
    if abs(head.xcor()) > 290 or abs(head.ycor()) > 290:
        reset_game()

    # Self collision
    for segment in segments:
        if segment.distance(head) < 20:
            reset_game()
            break

    # Food collision
    if head.distance(food) < 20:
        # Move food
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        # Add new segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color(random.choice(["green", "darkgreen"]))
        new_segment.penup()

        if segments:
            new_segment.goto(segments[-1].xcor(), segments[-1].ycor())
        else:
            new_segment.goto(head.xcor(), head.ycor())

        segments.append(new_segment)

        # Increase score by 10
        score += 10

        # Update high score
        if score > high_score:
            high_score = score

        update_score()

    wn.ontimer(game_loop, 100)


def reset_game():
    global score
    time.sleep(1)
    head.goto(0, 0)
    head.direction = "stop"

    # Hide segments
    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()

    # Reset score
    score = 0
    update_score()

# Keyboard controls
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

# Start the game
game_loop()
wn.mainloop()