import pygame
ARROW_SPPED = 1
class Arrow(pygame.sprite.Sprite):
    def __init__(self, position, vx, vy):
        super().__init__()
        self.orig_image = pygame.image.load("arrow.png")
        self.orig_image.set_colorkey((255,0,255))
        self.image = self.orig_image #unrotated image
        self.rect = self.image.get_rect(center = position)
        self.vx = vx
        self.vy = vy
        self.x = self.rect.centerx
        self.y = self.rect.centery
    def draw(self, screen):
        screen.blit(self.image, self.rect)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            
            
            degrees = self.get_angle(event.pos)
            rad_angle = math.radians(degrees)
            self.vy = ARROW_SPEED * math.sin(rad_angle) * -1
            self.vx = ARROW_SPEED * math.cos(rad_angle)
            self.image = pygame.transform.rotate(self.orig_image, degrees)
    def get_angle(self, mouse_position):
        player_x = self.rect.centerx
        player_y = self.rect.centery
        cursor_x = mouse_position[0]
        cursor_y = mouse_position[1]
        delta_y = player_y - cursor_y
        delta_x = cursor_x - player_x
        rad_angle = math.atan2(delta_y, delta_x)
        degrees = math.degrees(rad_angle)
        return degrees
    def update(self):
        self.vy += .5
        self.x += self.vx
        self.y += self.vy
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)
    
        
        
