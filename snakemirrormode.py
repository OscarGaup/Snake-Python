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
head.goto(-50, 0)
head.direction = "stop"

# Snake head 2
head2 = turtle.Turtle()
head2.shape("square")
head2.color("red")
head2.penup()
head2.goto(50, 0)
head2.direction = "stop"

# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Segments list (still needed for snake body)
segments = []
segments2 = []

# Score system
score1 = 0
score2 = 0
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
        f"Score: {score1 + score2}  |  High Score: {high_score}",
        align="center",
        font=("Courier", 24, "normal")
    )

# Movement functions
def go_up():
    # Right snake goes UP
    if head2.direction != "down":
        head2.direction = "up"
    # Left snake goes DOWN (mirror)
    if head.direction != "up":
        head.direction = "down"

def go_down():
    # Right snake goes DOWN
    if head2.direction != "up":
        head2.direction = "down"
    # Left snake goes UP (mirror)
    if head.direction != "down":
        head.direction = "up"

def go_left():
    # Right snake goes LEFT
    if head2.direction != "right":
        head2.direction = "left"
    # Left snake goes RIGHT (mirror)
    if head.direction != "left":
        head.direction = "right"

def go_right():
    # Right snake goes RIGHT
    if head2.direction != "left":
        head2.direction = "right"
    # Left snake goes LEFT (mirror)
    if head.direction != "right":
        head.direction = "left"

# Move the snake
def move2():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    elif head.direction == "down":
        head.sety(head.ycor() - 20)
    elif head.direction == "left":
        head.setx(head.xcor() - 20)
    elif head.direction == "right":
        head.setx(head.xcor() + 20)

        # Movement functions 2
def go_up2():
    if head2.direction != "down":
        head2.direction = "up"

def go_down2():
    if head2.direction != "up":
        head2.direction = "down"

def go_left2():
    if head2.direction != "right":
        head2.direction = "left"

def go_right2():
    if head2.direction != "left":
        head2.direction = "right"

# Move the snake 2
def move():
    if head2.direction == "up":
        head2.sety(head2.ycor() + 20)
    elif head2.direction == "down":
        head2.sety(head2.ycor() - 20)
    elif head2.direction == "left":
        head2.setx(head2.xcor() - 20)
    elif head2.direction == "right":
        head2.setx(head2.xcor() + 20)


# Main game loop using ontimer
def game_loop():
    global score1, score2, high_score
    wn.update()

    # Move tail segments
    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move2()


  # Move tail segments 2
    for i in range(len(segments2) - 1, 0, -1):
        x = segments2[i - 1].xcor()
        y = segments2[i - 1].ycor()
        segments2[i].goto(x, y)

    if len(segments2) > 0:
        segments2[0].goto(head2.xcor(), head2.ycor())

    move()

    # Wall collision
    if abs(head.xcor()) > 290 or abs(head.ycor()) > 290:
        reset_both()

    # Self collision
    for segment in segments:
        if segment.distance(head) < 20:
            reset_both()
            break
    # Snake 1 hits snake 2
    for segment2 in segments2:
        if segment2.distance(head) < 20:
            reset_both()
            break


    # Food collision (snake 1)
    if head.distance(food) < 20:
        # Move food
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        # --- Grow snake 1 ---
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color(random.choice(["green", "darkgreen"]))
        new_segment.penup()

        if segments:
            new_segment.goto(segments[-1].xcor(), segments[-1].ycor())
        else:
            # first segment: place behind head1
            if head.direction == "up":
                new_segment.goto(head.xcor(), head.ycor() - 20)
            elif head.direction == "down":
                new_segment.goto(head.xcor(), head.ycor() + 20)
            elif head.direction == "left":
                new_segment.goto(head.xcor() + 20, head.ycor())
            elif head.direction == "right":
                new_segment.goto(head.xcor() - 20, head.ycor())

        segments.append(new_segment)

        # --- Mirror growth for snake 2 ---
        new_segment2 = turtle.Turtle()
        new_segment2.speed(0)
        new_segment2.shape("square")
        new_segment2.color(random.choice(["green", "darkgreen"]))
        new_segment2.penup()

        if segments2:
            new_segment2.goto(segments2[-1].xcor(), segments2[-1].ycor())
        else:
            # first segment: place behind head2
            if head2.direction == "up":
                new_segment2.goto(head2.xcor(), head2.ycor() - 20)
            elif head2.direction == "down":
                new_segment2.goto(head2.xcor(), head2.ycor() + 20)
            elif head2.direction == "left":
                new_segment2.goto(head2.xcor() + 20, head2.ycor())
            elif head2.direction == "right":
                new_segment2.goto(head2.xcor() - 20, head2.ycor())

        segments2.append(new_segment2)

        score1 += 10
        if score1 + score2 > high_score:
            high_score = score1 + score2
        update_score()

 # Wall collision 2
    if abs(head2.xcor()) > 290 or abs(head2.ycor()) > 290:
        reset_both()

    # Self collision 2
    for segment2 in segments2:
        if segment2.distance(head2) < 20:
            reset_both()
            break
    # Snake 2 hits snake 1
    for segment in segments:
        if segment.distance(head2) < 20:
            reset_both()
            break


    # Food collision (snake 2)
    if head2.distance(food) < 20:
        # Move food
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        # --- Grow snake 2 ---
        new_segment2 = turtle.Turtle()
        new_segment2.speed(0)
        new_segment2.shape("square")
        new_segment2.color(random.choice(["green", "darkgreen"]))
        new_segment2.penup()

        if segments2:
            new_segment2.goto(segments2[-1].xcor(), segments2[-1].ycor())
        else:
            # first segment: place behind head2
            if head2.direction == "up":
                new_segment2.goto(head2.xcor(), head2.ycor() - 20)
            elif head2.direction == "down":
                new_segment2.goto(head2.xcor(), head2.ycor() + 20)
            elif head2.direction == "left":
                new_segment2.goto(head2.xcor() + 20, head2.ycor())
            elif head2.direction == "right":
                new_segment2.goto(head2.xcor() - 20, head2.ycor())

        segments2.append(new_segment2)

        # --- Mirror growth for snake 1 ---
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color(random.choice(["green", "darkgreen"]))
        new_segment.penup()

        if segments:
            new_segment.goto(segments[-1].xcor(), segments[-1].ycor())
        else:
            # first segment: place behind head1
            if head.direction == "up":
                new_segment.goto(head.xcor(), head.ycor() - 20)
            elif head.direction == "down":
                new_segment.goto(head.xcor(), head.ycor() + 20)
            elif head.direction == "left":
                new_segment.goto(head.xcor() + 20, head.ycor())
            elif head.direction == "right":
                new_segment.goto(head.xcor() - 20, head.ycor())

        segments.append(new_segment)

        score2 += 10
        if score1 + score2 > high_score:
            high_score = score1 + score2

    update_score()

    wn.ontimer(game_loop, 100)

def reset_both():
    global score1, score2
    time.sleep(1)

    # Reset snake 1
    head.goto(-50, 0)
    head.direction = "stop"
    for s in segments:
        s.goto(1000, 1000)
    segments.clear()

    # Reset snake 2
    head2.goto(50, 0)
    head2.direction = "stop"
    for s2 in segments2:
        s2.goto(1000, 1000)
    segments2.clear()

    # Reset scores
    score1 = 0
    score2 = 0
    update_score()


def reset_game2():
    global score2
    time.sleep(1)
    head2.goto(50, 0)
    head2.direction = "stop"

    # Hide segments
    for segment2 in segments2:
        segment2.goto(1000, 1000)

    segments2.clear()
    head2.goto(50, 0)
    head2.direction = "stop"



    # Reset score
    score2 = 0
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