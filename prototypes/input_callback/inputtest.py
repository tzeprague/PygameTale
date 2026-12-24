import sys

import pygame

from game_files.game_scripts.core.input_controller import input_manager

pygame.init()


widthScreen, heightScreen = 1000, 750
screenWindow = pygame.display.set_mode((1000, 750))
pygame.display.set_caption("something")

running = True

while running:
    events = pygame.event.get()

    input_manager.update(events)

    for event in events:
        if event.type == pygame.QUIT:
            running = False

    screenWindow.fill((0, 0, 0))

    pygame.display.update()

pygame.quit()
sys.exit("fuck")
