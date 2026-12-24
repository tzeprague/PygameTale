import sys

import pygame
import pygame.freetype
pygame.init()
pygame.font.init()
pygame.freetype.init()

widthScreen, heightScreen = 1000, 750
screenWindow = pygame.display.set_mode((1000, 750))
pygame.display.set_caption("something")


class TestText(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)

        self.font = pygame.freetype.Font(
            "pixel_sans.otf", 40
        )

        self.image = pygame.surface.Surface((1000, 100))

        self.rect = self.image.get_rect()

        self.font.render_to(self.image, (0, 0), "hi", fgcolor=(255, 255, 255))


test = TestText()
ha = pygame.sprite.Group()
ha.add(test)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screenWindow.fill((0, 0, 0))

    ha.update()
    ha.draw(screenWindow)

    pygame.display.update()

pygame.quit()
sys.exit("fuck")
