import pygame
ARCHER_SPEED = 1
TL = 64
class Archer(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        self.image = pygame.image.load("archer.png")
        self.x = x
        self.y = y
        self.rect = self.image.get_rect(center = (x,y))
        self.vx = 0
        self.vy = 0
    def draw(self, screen):
        
         screen.blit(self.image, self.rect)
    def handle_event_move(self, event):
        if event.type == pygame.KEYDOWN:
            
                                
            
            if event.key==pygame.K_LEFT:
                self.vx -= ARCHER_SPEED
            if event.key==pygame.K_RIGHT:
                self.vx +=ARCHER_SPEED
    
    def update(self):
        if self.rect.bottom > 640:
            self.rect.bottom = 640
            self.vy = 0
        if self.rect.top < 0:
            self.rect.top = 0
            self.vy = 0
        if self.rect.right > 960:
            self.rect.right = 960
            self.vx = 0
        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = 0
        if self.rect.x > (9*64):
            self.rect.y = (6.5*64)
        if self.rect.x > 5*TL and self.rect.x < 9*64:
            m = self.rect.x - (5*64)
            self.rect.y = (-0.4*m) + (8*64)
        self.rect.x += self.vx
        
    
        
            
        