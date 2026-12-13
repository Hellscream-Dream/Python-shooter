from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, collision_sprites):
        super().__init__(groups)
        self.image = pygame.Surface((30, 70))
        self.image.fill('blue')
        self.rect = self.image.get_frect(center = pos)
        self.hitbox = self.rect.inflate(0, -10)

        self.speed = 350
        self.direction = pygame.Vector2(1,0)

        self.is_dashing = False
        self.dash_time = 0
        self.dash_duration = 1000
        

        self.collision_sprites = collision_sprites

    def player_input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = keys[pygame.K_d] - keys[pygame.K_a]
        self.direction.y = keys[pygame.K_s] - keys[pygame.K_w]
        self.direction = self.direction.normalize() if self.direction else self.direction

        # dash
        if not self.is_dashing and keys[pygame.K_SPACE]:
            self.is_dashing = True
            self.dash()


    def move(self, dt):                    
        self.rect.center = self.hitbox.center
        self.hitbox.x += self.direction.x * self.speed * dt
        self.collision('horizontal')
        self.hitbox.y += self.direction.y * self.speed * dt
        self.collision('vertical')
        self.rect.center = self.hitbox.center

    def dash_timer(self):
        if self.is_dashing:
            current_time = pygame.time.get_ticks()
            if current_time - self.dash_time >= self.dash_duration:
                self.is_dashing = False
                self.dash_time = 0
                print('dash end')

    def dash(self):
        if self.is_dashing:
            self.hitbox.center += self.direction * 200
            self.rect.center = self.hitbox.center
            
            if not self.dash_time:
                self.dash_time = pygame.time.get_ticks()


    def collision(self, direction):
        for sprites in self.collision_sprites:
            if sprites.rect.colliderect(self.hitbox):
                if direction == 'horizontal':
                    if self.direction.x >= 0: self.hitbox.right = sprites.rect.left
                    elif self.direction.x < 0: self.hitbox.left = sprites.rect.right
                else:
                    if self.direction.y >= 0: self.hitbox.bottom = sprites.rect.top
                    elif self.direction.y < 0: self.hitbox.top = sprites.rect.bottom


    def update(self, dt):
        self.player_input()
        self.move(dt)

        if self.is_dashing:
            self.dash_timer()

        
