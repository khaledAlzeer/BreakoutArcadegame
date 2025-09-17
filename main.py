import turtle
import random
import time

# -------------------------------
# Screen setup
# -------------------------------
wn = turtle.Screen()
wn.title("Breakout Arcade")
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.tracer(0)

# -------------------------------
# Start Screen
# -------------------------------
start_pen = turtle.Turtle()
start_pen.speed(0)
start_pen.color("white")
start_pen.penup()
start_pen.hideturtle()
start_pen.goto(0, 0)
start_pen.write("BREAKOUT ARCADE\n\nPress SPACE to Start", align="center", font=("Courier", 24, "bold"))

game_started = False
def start_game():
    global game_started
    game_started = True
    start_pen.clear()

wn.listen()
wn.onkeypress(start_game, "space")
while not game_started:
    wn.update()

# -------------------------------
# Paddle
# -------------------------------
paddle = turtle.Turtle()
paddle.speed(0)
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=1, stretch_len=5)
paddle.penup()
paddle.goto(0, -250)

# -------------------------------
# Paddle movement (smooth)
# -------------------------------
paddle_speed = 6
move_left = False
move_right = False

def move_paddle():
    x = paddle.xcor()
    if move_left:
        x -= paddle_speed
    if move_right:
        x += paddle_speed
    if x < -350: x = -350
    if x > 350: x = 350
    paddle.setx(x)
    wn.ontimer(move_paddle, 20)

def paddle_left_press():
    global move_left
    move_left = True

def paddle_left_release():
    global move_left
    move_left = False

def paddle_right_press():
    global move_right
    move_right = True

def paddle_right_release():
    global move_right
    move_right = False

wn.listen()
wn.onkeypress(paddle_left_press, "Left")
wn.onkeyrelease(paddle_left_release, "Left")
wn.onkeypress(paddle_right_press, "Right")
wn.onkeyrelease(paddle_right_release, "Right")
move_paddle()

# -------------------------------
# Ball
# -------------------------------
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("red")
ball.penup()
ball.goto(0, -200)
ball.dx = 2
ball.dy = 2

# -------------------------------
# Bricks
# -------------------------------
bricks = []
colors = ["red", "orange", "yellow", "green", "blue"]
rows = 5
for i in range(rows):
    for j in range(-350, 400, 70):
        brick = turtle.Turtle()
        brick.speed(0)
        brick.shape("square")
        brick.color(colors[i % len(colors)])
        brick.shapesize(stretch_wid=1, stretch_len=3)
        brick.penup()
        brick.goto(j, 250 - i*30)
        bricks.append(brick)

# -------------------------------
# Score and Lives
# -------------------------------
score = 0
lives = 3
high_score = 0

score_pen = turtle.Turtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.hideturtle()
score_pen.goto(-350, 260)

def update_score():
    score_pen.clear()
    score_pen.write(f"Score: {score}  Lives: {lives}  High Score: {high_score}", align="left", font=("Courier", 16, "normal"))

update_score()

# -------------------------------
# Power-up
# -------------------------------
power_up_active = False
power_up_timer = 0

def activate_power_up():
    global power_up_active, power_up_timer
    paddle.shapesize(stretch_wid=1, stretch_len=8)
    power_up_active = True
    power_up_timer = time.time()

# -------------------------------
# Main game loop
# -------------------------------
level_speed_increase = 0.3

while True:
    wn.update()
    # Move ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Border collision
    if ball.xcor() > 390:
        ball.setx(390)
        ball.dx *= -1
    if ball.xcor() < -390:
        ball.setx(-390)
        ball.dx *= -1
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1
    if ball.ycor() < -290:
        lives -= 1
        ball.goto(0, -200)
        ball.dx = random.choice([-2, 2])
        ball.dy = 2
        paddle.shapesize(stretch_wid=1, stretch_len=5)
        power_up_active = False
        update_score()
        if lives == 0:
            score_pen.goto(0, 0)
            score_pen.write("GAME OVER", align="center", font=("Courier", 36, "bold"))
            break

    # Paddle collision
    if (ball.ycor() > -260 and ball.ycor() < -240) and (ball.xcor() > paddle.xcor() - 50 and ball.xcor() < paddle.xcor() + 50):
        ball.sety(-240)
        ball.dy *= -1

    # Brick collision
    for brick in bricks:
        if (ball.ycor() < brick.ycor() + 15 and ball.ycor() > brick.ycor() - 15) and \
           (ball.xcor() < brick.xcor() + 35 and ball.xcor() > brick.xcor() - 35):
            ball.dy *= -1
            brick.goto(1000, 1000)
            bricks.remove(brick)
            score += 10
            if random.randint(1, 10) == 1:
                activate_power_up()
            update_score()
            ball.dx += level_speed_increase if ball.dx > 0 else -level_speed_increase
            ball.dy += level_speed_increase if ball.dy > 0 else -level_speed_increase
            break

    # Power-up duration
    if power_up_active and time.time() - power_up_timer > 5:
        paddle.shapesize(stretch_wid=1, stretch_len=5)
        power_up_active = False

    # Update high score
    if score > high_score:
        high_score = score
        update_score()

    # Win condition
    if not bricks:
        score_pen.goto(0, 0)
        score_pen.write("YOU WIN!", align="center", font=("Courier", 36, "bold"))
        break
