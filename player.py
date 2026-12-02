from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        self.image = pygame.Surface((30, 70))
        self.image.fill('blue')
        self.rect = self.image.get_frect(center = pos)

        self.speed = 350
        self.direction = pygame.Vector2(0,0)

    def player_input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = keys[pygame.K_d] - keys[pygame.K_a]
        self.direction.y = keys[pygame.K_s] - keys[pygame.K_w]
        self.direction = self.direction.normalize() if self.direction else self.direction

    def move(self, dt):
        self.rect.center += self.direction * self.speed * dt


    def update(self, dt):
        self.player_input()
        self.move(dt)
