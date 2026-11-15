import pygame
import math
from make_backround import Backround
from archer import Archer
from arrow import Arrow
from zombie import Zombie
clock = pygame.time.Clock()
screen = pygame.display.set_mode((960, 640))
screen.fill((184, 212, 224))
backround = Backround()
archer = Archer(900,6*64)
running = True
arrows = pygame.sprite.Group()
ARROW_SPEED = 20
zombie = Zombie(0,525)
while running:
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            print("LAUNCH")
            x = archer.get_x()
            y = archer.get_y()
            cursor_x, cursor_y = pygame.mouse.get_pos()
            angle = math.atan2(y - cursor_y, x - cursor_x)
                
            angle_deg = (angle *180)/math.pi
            
            vx = math.cos(angle)*ARROW_SPEED * -1
                
            vy = -1 * math.sin(angle)*ARROW_SPEED 
            
            arrow = Arrow((x,y), vx, vy)
            arrows.add(arrow)
        archer.handle_event_move(event)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if archer.vy == 0:
                    archer.jump()
                
                
    backround.draw_backround(screen)
    archer.update()
    archer.draw(screen)
    arrows.update()
    arrows.draw(screen)
    zombie.update()
    zombie.draw(screen)
    pygame.display.flip()
    
    for arrow in arrows:
        if arrow.rect.colliderect(zombie.rect):
            running = False
            print("you win")
    if archer.rect.colliderect(zombie.rect):
        running = False
        print("you lose")
    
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