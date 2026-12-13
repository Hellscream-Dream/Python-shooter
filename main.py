from settings import *
from sys import exit

from random import randint

from groups import AllSprites
from sprites import *
from player import Player




class Game():
    def __init__(self):
        pygame.init()
        self.display_screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Pythor shooter")
        self.clock = pygame.time.Clock()
        self.running = True

        # groups
        self.all_sprites = AllSprites()
        self.collision_sprites = pygame.sprite.Group()

        # sprites
        self.player = Player((500, 300), self.all_sprites, self.collision_sprites)

        for i in range(6):
            obj = Sprites(pygame.Surface((randint(40, 60), randint(60, 80))), (randint(0, 1280), randint(0, 720)), (self.all_sprites, self.collision_sprites))

                        
                        

        

    def run(self):
        while self.running:
            # dt
            dt = self.clock.tick(60) / 1000 

            # event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                

                    

            # draw
            self.display_screen.fill('black') 
            self.all_sprites.draw(self.player.rect.center)

            

            # update
            self.all_sprites.update(dt)

            pygame.display.update()
        pygame.quit()
if __name__ == "__main__":
    game = Game()
    game.run()

