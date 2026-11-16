import pygame
import math
import random
from time import sleep
pygame.init()
from make_backround import Backround
from archer import Archer
from arrow import Arrow
from zombie import Zombie
count = 1
# randomly decide backround music
backround_music= ('mario_music_1.mp3', 'pvz_music1.mp3','pvz2.mp3')
x = random.randint(0,2)
backround_music_play = pygame.mixer.Sound(backround_music[x])
pygame.mixer.Sound.play(backround_music_play)
death_sound = pygame.mixer.Sound('death_video.mp3')
clock = pygame.time.Clock()
screen = pygame.display.set_mode((960, 640))
screen.fill((184, 212, 224))
backround = Backround()
archer = Archer(900,6*64)
running = True
arrows = pygame.sprite.Group()
zombies = pygame.sprite.Group()
ARROW_SPEED = 20
zombie = Zombie(0,525)
zombies.add(zombie)
score = 0
while running:
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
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
    zombies.update()
    zombies.draw(screen)
    
    pygame.display.flip()
    
    for arrow in arrows:
        for zombie in zombies:
            if arrow.rect.colliderect(zombie.rect):
                score += 100
                zombie.kill()
                arrow.kill()
                if len(zombies) == 0:
                    count += 1
                    speed_count = 3
                    for i in range(count):
                        # need to make the zombies spawn on opposite side as archer
                        if archer.rect.x >= 500:
                            zombie = Zombie (random.randint(0,300), 500)
                            zombie.update()
                            zombies.add(zombie)
                            speed_count += 2
                            zombie.vx = random.randint(2,speed_count)
                        elif archer.rect.x < 500:
                            zombie = Zombie (random.randint(600,900), 500)
                            zombie.update()
                            speed_count += 2
                            zombie.vx = random.randint(2,speed_count)
                            zombies.add(zombie)
    for zombie in zombies:           
        
        if zombie.rect.collidepoint(archer.x, archer.y):
            backround_music_play.set_volume(0)
            pygame.mixer.Sound.play(death_sound)
            sleep(7)
            running = False
            print("you lose")
    
    
    score += 1
    
    clock.tick(60)
print(score)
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