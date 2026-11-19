import pygame
pygame.init()
my_font = pygame.font.Font("orange juice 2.0.ttf",100)
my_font2 = pygame.font.Font("orange juice 2.0.ttf",35)
# for first screen
text = my_font.render("Aiden's Game",True, (255,0,0))
text_rect = text.get_rect()
text_rect.center = (500,200)
text2 = my_font2.render("Press space bar to play", True, (255,0,0))
text2_rect = text2.get_rect()
text2_rect.center = (500,400)



def quit_game():
    pygame.quit()
    exit(0)