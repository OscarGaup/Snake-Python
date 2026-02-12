import turtle
import time
import random
import json
import os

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
highscore_file = "highscores.snake.json"
highscore_list = []

# Load highscores from file
def load_highscores():
    global high_score, highscore_list
    if os.path.exists(highscore_file):
        try:
            with open(highscore_file, 'r') as f:
                highscore_list = json.load(f)
                if highscore_list:
                    # highscore_list is now a list of dicts with 'name' and 'score'
                    high_score = max(entry['score'] for entry in highscore_list)
        except:
            highscore_list = []
            high_score = 0
    else:
        highscore_list = []
        high_score = 0

# Save highscores to file
def save_highscores():
    global highscore_list
    # Add current score if it's greater than 0
    if score > 0:
        # Prompt for player name
        player_name = wn.textinput("Game Over", f"Your score: {score}\nEnter your name:")
        if player_name is None or player_name.strip() == "":
            player_name = "Anonymous"
        
        # Add score with name
        highscore_list.append({"name": player_name, "score": score})
        # Sort by score in descending order and keep top 10
        highscore_list = sorted(highscore_list, key=lambda x: x['score'], reverse=True)[:10]
    
    with open(highscore_file, 'w') as f:
        json.dump(highscore_list, f, indent=2)

# Scoreboard
score_pen = turtle.Turtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.hideturtle()
score_pen.goto(0, 260)

# Highscore display turtle
highscore_display = turtle.Turtle()
highscore_display.speed(0)
highscore_display.color("yellow")
highscore_display.penup()
highscore_display.hideturtle()

# Display top 10 highscores
def display_highscores():
    highscore_display.clear()
    highscore_display.goto(0, 200)
    highscore_display.write("TOP 10 HIGH SCORES", align="center", font=("Courier", 20, "bold"))
    
    y_pos = 150
    if highscore_list:
        for i, entry in enumerate(highscore_list[:10], 1):
            highscore_display.goto(0, y_pos)
            highscore_display.write(
                f"{i}. {entry['name']}: {entry['score']}",
                align="center",
                font=("Courier", 14, "normal")
            )
            y_pos -= 30
    else:
        highscore_display.goto(0, 100)
        highscore_display.write("No scores yet!", align="center", font=("Courier", 14, "normal"))
    
    highscore_display.goto(0, -250)
    highscore_display.write("Press SPACE to start", align="center", font=("Courier", 16, "normal"))
    wn.update()

# Hide highscore display
def hide_highscores():
    highscore_display.clear()
    wn.update()

# Load highscores at start
load_highscores()
score_pen.write("Score: 0  |  High Score: 0", align="center", font=("Courier", 24, "normal"))

# Game state
game_started = False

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
    
    if not game_started:
        return
    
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
        return

    # Self collision
    for segment in segments:
        if segment.distance(head) < 20:
            reset_game()
            return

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
    global score, high_score, game_started
    
    # Pause the game
    game_started = False
    
    # Save the current score to highscores
    save_highscores()
    
    # Update high_score from the saved list
    if highscore_list:
        high_score = max(entry['score'] for entry in highscore_list)
    
    # Reset game state
    head.goto(0, 0)
    head.direction = "stop"
    
    # Reset food position
    food.goto(0, 100)

    # Hide segments
    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()

    # Reset score
    score = 0
    update_score()
    
    # Show highscores again
    display_highscores()

# Start game function
def start_game():
    global game_started
    if not game_started:
        game_started = True
        hide_highscores()
        game_loop()

# Keyboard controls
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")
wn.onkeypress(start_game, "space")

# Show highscores at startup
display_highscores()

# Start the main loop
wn.mainloop()