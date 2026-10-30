import pygame
from make_backround import make_backround
screen = pygame.display.set_mode((960, 640))


running = True
while running:
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
    make_backround(screen)
    pygame.display.flip()

pygame.quit()