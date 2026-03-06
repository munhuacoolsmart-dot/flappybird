import turtle
import random
import time
import os

# --- 1. FILE SYSTEM ---
SCORE_FILE = "flappy_highscore.txt"
def load_highscore():
    if os.path.exists(SCORE_FILE):
        with open(SCORE_FILE, "r") as f:
            try: return int(f.read())
            except: return 0
    return 0

# --- 2. SETUP ---
screen = turtle.Screen()
screen.title("Flappy Overdrive: Collector's Edition")
screen.bgcolor("#000814")
screen.setup(width=500, height=700)
screen.tracer(0)

# Bird & Particles
bird = turtle.Turtle()
bird.shape("triangle")
bird.color("#00f5d4")
bird.penup()
bird.goto(-100, 0)

# The Gold Coin (The New Feature)
coin = turtle.Turtle()
coin.shape("circle")
coin.color("#ffd700") # Gold
coin.penup()
coin.hideturtle()
coin_active = True

# --- 3. PARALLAX ASSETS ---
stars = [turtle.Turtle() for _ in range(20)]
for s in stars:
    s.shape("circle"); s.shapesize(0.1, 0.1); s.color("white"); s.penup()
    s.goto(random.randint(-250, 250), random.randint(-350, 350))

# --- 4. 3D PIPE SYSTEM ---
pipes = []
def draw_3d_pipe(t, x, height, gap):
    t.clear()
    t.penup(); t.goto(x-30, -350); t.begin_fill(); t.color("#0077ff")
    [t.forward(i) or t.left(90) for i in [60, height, 60, height]]; t.end_fill()
    t.goto(x+5, -350); t.color("#00d4ff"); t.begin_fill()
    [t.forward(i) or t.left(90) for i in [10, height, 10, height]]; t.end_fill()
    t.goto(x-30, 350); t.begin_fill(); t.color("#0077ff")
    [t.forward(i) or t.right(90) for i in [60, 700-(height+gap+350)+350, 60, 700-(height+gap+350)+350]]; t.end_fill()

for i in range(2): # 2 pipes for better spacing
    p = turtle.Turtle(); p.hideturtle(); p.penup()
    p.x_pos = 400 + (i * 300); p.height = random.randint(100, 350); pipes.append(p)

# --- 5. CONTROLS ---
velocity = 0
gravity = -0.18
high_score = load_highscore()

def flap():
    global velocity
    velocity = 5
    bird.shapesize(1.6, 1.6)

screen.listen()
screen.onkeypress(flap, "space")

# --- 6. MAIN LOOP ---
score = 0
game_on = True
coin_spin = 1.0

while game_on:
    velocity += gravity
    bird.sety(bird.ycor() + velocity)
    
    # Bird Animation
    sz = bird.shapesize()[0]
    if sz > 1.0: bird.shapesize(sz - 0.08, sz - 0.08)
    bird.setheading(velocity * 7)

    # Parallax Background
    for s in stars:
        s.setx(s.xcor() - 0.2)
        if s.xcor() < -260: s.setx(260)

    # Pipe & Coin Logic
    for p in pipes:
        p.x_pos -= 4
        draw_3d_pipe(p, p.x_pos, p.height, 160)
        
        # Spawn Coin in the first pipe's gap
        if pipes.index(p) == 0 and coin_active:
            coin.showturtle()
            coin.goto(p.x_pos, p.height - 350 + 80) # Middle of 160 gap
            # 3D Spin Effect
            coin_spin = math.sin(time.time() * 10)
            coin.shapesize(1, abs(coin_spin))

        if p.x_pos < -300:
            p.x_pos = 450; p.height = random.randint(100, 350); 
            score += 1
            coin_active = True # Reset coin for next pipe

        # Collision with Pipe
        if abs(bird.xcor() - p.x_pos) < 35:
            if bird.ycor() < (p.height - 350) or bird.ycor() > (p.height + 160 - 350):
                game_on = False

    # Collision with Coin
    if bird.distance(coin) < 30 and coin_active:
        score += 5
        coin_active = False
        coin.hideturtle()
        screen.bgcolor("#001a33") # Quick pulse effect
    else:
        screen.bgcolor("#000814")

    if bird.ycor() > 350 or bird.ycor() < -350: game_on = False
    screen.update()
    time.sleep(0.01)

# --- 7. GAME OVER ---
if score > high_score:
    with open(SCORE_FILE, "w") as f: f.write(str(score))
    msg = f"NEW RECORD: {score}!"
else:
    msg = f"SCORE: {score}\nBEST: {high_score}"

bird.color("#ff0055")
bird.write(f"SYSTEM OVERHEAT\n{msg}", align="center", font=("Courier", 20, "bold"))
screen.update()
screen.exitonclick()