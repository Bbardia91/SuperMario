import sys
import pgzero
import pgzrun
import random
import pygame
from pgzero.actor import Actor
from pgzero.keyboard import keyboard
from pgzero.loaders import sounds


def correct_location(actor):
    if actor.x > WIDTH + actor.width//2:
        actor.x = -actor.width//2
    if actor.x < -actor.width // 2:
        actor.x = WIDTH + actor.width//2
    if actor.y > HEIGHT + actor.height // 2:
        actor.y = -actor.height // 2
    if actor.y < -actor.height // 2:
        actor.y = HEIGHT + actor.height // 2



def random_location(actor):
    actor.x = random.randint(0, WIDTH)
    actor.y = random.randint(0, HEIGHT)
def on_key_down():
    global status
    if keyboard.space:
        status = "play"
    if keyboard.f:
        mod.screen.surface = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
    if keyboard.n:
        mod.screen.surface = pygame.display.set_mode((WIDTH, HEIGHT))
    if keyboard.escape:
        status = "end"
def draw():
    if status == "play":
        mod.screen.blit("background.jpg",(0,0))
        mario.draw()
        luigi.draw()
        enemy.draw()
        coin.draw()
        mod.screen.draw.text("mario score:"+str(mario.score),(1100,10),color="yellow",fontsize=35)
        mod.screen.draw.text("luigi score:"+str(luigi.score), (10, 10), color="yellow", fontsize=35)
        mod.screen.draw.text("time:" + str(int(timer)), (550, 10), color="yellow", fontsize=35)
    elif status == "luigi_win":
        mod.screen.blit("luigi_win", (0, 0))
    elif status == "mario_win":
        mod.screen.blit("mario_win", (0, 0))
    elif status == "home":
        mod.screen.blit("home", (0, 0))
        box1 = pygame.Rect((0, 0), (600, 70))
        box1.center = (WIDTH // 2, int(HEIGHT * 0.9))
        mod.screen.draw.filled_rect(box1, (255, 255, 0))
        mod.screen.draw.text("Press Space Key To Start", center=(WIDTH // 2, int(HEIGHT * 0.9)),
                             color="blue", fontsize=70, shadow=(1, 1))
        box2 = pygame.Rect((0, 0), (600, 50))
        box2.center = (WIDTH // 2, int(HEIGHT * 0.98))
        mod.screen.draw.filled_rect(box2, (0, 255, 0))
        mod.screen.draw.text("f: FullScreen n: NormalMode Esc: Exit", center=(WIDTH // 2, int(HEIGHT * 0.98)),
                             color="black", fontsize=40)
    elif status == "time_out":
        mod.screen.fill((131,252,2))
        mod.screen.draw.text("Time Out", center=(WIDTH // 2, HEIGHT // 2), color="blue", fontsize=170 ,shadow=(1, 1))
    elif status == "end":
        mod.screen.blit("end", (0, 0))
def update():
    global status,timer
    if status == "play":
        timer -= 1/60
    if timer <= 0:
        status = "time_out"
    if status == "play":
        # mario section
        if keyboard.right:
            mario.x += mario.speed
            mario.image = "mario_right"

        if keyboard.left:
            mario.x -= mario.speed
            mario.image = "mario_left"

        if keyboard.down:
            mario.y += mario.speed

        if keyboard.up:
            mario.y -= mario.speed


        if mario.colliderect(coin):
            random_location(coin)
            sounds.jiring.play()
            mario.score += 10
        if mario.score >= 100:
            status = "mario_win"
        correct_location(mario)

        # luigi section
        if keyboard.d:
            luigi.x += luigi.speed
            luigi.image = "luigi_right"

        if keyboard.a:
            luigi.x -= luigi.speed
            luigi.image = "luigi_left"

        if keyboard.s:
            luigi.y += luigi.speed

        if keyboard.w:
            luigi.y -= luigi.speed

        if luigi.colliderect(coin):
            random_location(coin)
            sounds.jiring.play()
            luigi.score += 10
        if luigi.score >= 100:
            status = "luigi_win"
        correct_location(luigi)
        #enemy section
        enemy.x += 4
        enemy.y -= 5
        correct_location(enemy)
        if enemy.colliderect(luigi):
            random_location(luigi)
            luigi.score = 0
        correct_location(enemy)
        if enemy.colliderect(mario):
            random_location(mario)
            mario.score = 0



WIDTH=1280
HEIGHT=720

mod = sys.modules["__main__"]
status = "home"
timer = 100
mario = Actor("mario_right")
random_location(mario)
mario.speed = 5
mario.score = 0

luigi = Actor("luigi_right")
random_location(luigi)
luigi.speed = 50
luigi.score = 0

enemy = Actor("enemy_right")
random_location(enemy)

coin = Actor("coin")
random_location(coin)

pgzrun.go()
