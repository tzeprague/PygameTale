import sys
import time
import pygame

from game_files.game_scripts.core.game import update_game

pygame.init()

widthScreen, heightScreen = 1000, 750
screenWindow = pygame.display.set_mode((widthScreen, heightScreen))
pygame.display.set_caption("UNDERTALE")
clock = pygame.time.Clock()
icon_image = pygame.image.load("game_files/assets/images/battle/soul/determination_soul.png")
pygame.display.set_icon(icon_image)

targetFPS = 60
FPS = 60

current_frame = time.time()
previous_frame = 0
dt = current_frame - previous_frame

running = True

while running:
    events = pygame.event.get()
    # gets event then checks if an event is active
    for event in events:
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F4:
                pygame.display.toggle_fullscreen()

    # clears the screen
    screenWindow.fill((0, 0, 0))

    current_frame = time.time()
    dt = (current_frame - previous_frame) * targetFPS
    previous_frame = current_frame

    update_game(window=screenWindow, dt=dt, events=events)

    clock.tick(FPS)
    pygame.display.update()

pygame.quit()
sys.exit("Program forcefully quit.")
