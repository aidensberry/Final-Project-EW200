import pygame
from make_backround import Backround
from archer import Archer
clock = pygame.time.Clock()
screen = pygame.display.set_mode((960, 640))
screen.fill((184, 212, 224))
backround = Backround()
archer = Archer(0,8.5 * 64)
running = True

while running:
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
        archer.handle_event_move(event)
    backround.draw_backround(screen)
    archer.update()
    archer.draw(screen)
    pygame.display.flip()
    
    clock.tick(60)

pygame.quit()

"""
Next steps:
make archer rotate!!
make him shoot arrows
add grandmas and zombies


if possible:
    make archer be able to jump


lastly:
    add backround music
    add loading screen
    add sound effects - chomp for when zombie eats, mad when grandma gets hit
"""