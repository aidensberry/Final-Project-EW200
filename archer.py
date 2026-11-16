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
                if self.vx > 0:
                    self.vx = 1
                if self.vx > -5:
                    self.vx -= ARCHER_SPEED
                self.image = pygame.image.load("archer_left.png")
                self.image.set_colorkey((255,0,255))
            if event.key==pygame.K_RIGHT:
                if self.vx < 0:
                    self.vx = -1
                if self.vx < 5:
                    self.vx +=ARCHER_SPEED
                self.image = pygame.image.load("archer.png")
    def update(self):
        #if archer hits left or right it stops
        if self.rect.right > 960:
            self.rect.right = 960
            self.vx = 0
        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = 0
        #keeps it on track
        if self.vy == 0:
            if self.rect.x > (9*64):
                self.rect.y = (6.5*64)
                
            if self.rect.x > 5*TL and self.rect.x < 9*64:
                m = self.rect.x - (5*64)
                self.rect.y = (-0.4*m) + (8*64)
                self.vy = 0
        #if jumping make him come down
        if self.vy > 0:
            self.vy -= .1
        #jump logic for right flat part
        if self.rect.y < (5*64) and self.rect.x > (9*64):
            self.vy += -.1
        if self.vy < 0 and self.rect.y > (6.5*64):
            if self.rect.x > (9*64):
                self.vy = 0
                self.rect.y = 6.5 *64
        #jump logic for stairs
        if self.vy > 0 and self.rect.x > 5*TL and self.rect.x < 9*64:
            self.vy += -.1
        if self.vy < 0 and self.rect.x > 5*TL and self.rect.x < 9*64:
            self.vy += -.1
        j = self.rect.x - (5*64)
        k = (-0.4*j) + (8*64)
        if self.rect.x > 5*TL and self.rect.x < 9*64 and self.rect.y > k:
            
            self.vy = 0
            self.rect.y = k
        #logic for left flat part jump
        if self.rect.x < 5*64 and self.vy > 0:
            self.vy += -.1
        if self.rect.x < 5*64 and self.vy < 0:
            self.vy += -.1
        if self.rect.x < 5*64 and self.rect.y > 510:
            self.vy = 0
            self.rect.y = 510
            
        self.rect.x += self.vx
        self.rect.y -= self.vy
        self.x = self.rect.x + 45
        self.y = self.rect.y - 40
    def get_x(self):
        return self.rect.x
    def get_y(self):
        return self.rect.y
    
    def jump(self):
        self.vy = 9
        
        
            
        