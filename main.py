#Natalie Keeler
#KirbyGame
# Colab base edited to include black background, white score tracker and diagonal movement

from random import randint

from pgzero.actor import Actor

WIDITH = 400
HEIGHT = 400
score = 0
game_over = False
kirby = Actor("kirby")
kirby.position = (100, 100)
coin = Actor("coin")
coin.position = (200, 200)

def draw():
    screen.fill("black")
    kirby.draw()
    coin.draw()
    screen.draw.text("Score: " + str(score), color="white", topleft=(10, 10))

    if game_over:
        screen.fill("pink")
        screen.draw.text("Final Score: " + str(score), topleft=(10, 10), fontsize=60)

def place_coin():
    coin.x = randint(0, WIDITH - 20)
    coin.y = randint(0, HEIGHT - 20)



def time_up():
    global game_over
    game_over = True

def update():
    global score
    if keyboard.left:
        kirby.x = kirby.x - 2
    elif keyboard.right:
        kirby.x = kirby.x + 2
    if keyboard.up:
        kirby.y = kirby.y - 2
    elif keyboard.down:
        kirby.y = kirby.y + 2

    coin_collected = kirby.colliderect(coin)

    if coin_collected:
        score = score + 10
        place_coin()

clock.schedule(time_up, 20.0)
# how do i place multiple??? tried and failed
place_coin()