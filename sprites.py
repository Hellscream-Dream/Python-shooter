from settings import *

class Sprites(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.image.fill('green')
        self.rect = self.image.get_frect(topleft = pos)

class CollisionSprites(pygame.sprite.Group):
    def __init__(self):
        super().__init__()