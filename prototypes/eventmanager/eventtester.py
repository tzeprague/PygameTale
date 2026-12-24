import sys

import pygame

from layer1.layer2.object2 import switch

pygame.init()

widthScreen, heightScreen = 1000, 750
screenWindow = pygame.display.set_mode((1000, 750))
pygame.display.set_caption("something")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                switch.click()
            if event.key == pygame.K_z:
                switch.clickbutworse()

    screenWindow.fill((0, 0, 0))

    pygame.display.update()

pygame.quit()
sys.exit("end")
