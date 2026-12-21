import sys

import pygame

# will contain other file imports


pygame.init()

# basic window set up

widthScreen, heightScreen = 1000, 750
screenWindow = pygame.display.set_mode((widthScreen, heightScreen))
pygame.display.set_caption("UNDERTALE")
icon_image = pygame.image.load(
    "game_files/assets/images/battle/soul/determination_soul.png"
)
pygame.display.set_icon(icon_image)

# basic game loop

running = True

while running:
    # gets event then checks if an event is active
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            # self explanatory
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F4:
                pygame.display.toggle_fullscreen()

    # clears the screen
    screenWindow.fill((0, 0, 0))

    pygame.display.update()

sys.exit("Program forcefully quit.")
