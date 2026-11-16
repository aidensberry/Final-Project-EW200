import pygame
import random
ZOMBIE_SPEED = 3
TL = 64
class Zombie(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("zombie.png")
        self.rect = self.image.get_rect(center = (x,y))
        self.vx = ZOMBIE_SPEED
    def draw(self,screen):
        screen.blit(self.image, self.rect)
    
    def update(self):
        if self.rect.right > 960:
            self.rect.right = 960
            self.vx = self.vx *-1
        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = self.vx * -1
        if self.rect.x > (9*64):
            self.rect.y = (5.8*64)
        if self.rect.x > 5*TL and self.rect.x < 8.1*64:
            m = self.rect.x - (5*64)
            self.rect.y = (-0.4*m) + (7*64)
        self.rect.x += self.vx
        
        