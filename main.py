import pygame
from player import Player
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import *

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    group_updateable = pygame.sprite.Group()
    group_drawable = pygame.sprite.Group()
    group_asteroids = pygame.sprite.Group()
    group_shots = pygame.sprite.Group()
    
    Player.containers = (group_drawable,group_updateable)
    Asteroid.containers = (group_drawable,group_updateable, group_asteroids)
    AsteroidField.containers = (group_updateable)
    Shot.containers = (group_drawable,group_updateable, group_shots)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    ast_field = AsteroidField()
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        group_updateable.update(dt)
        for ast in group_asteroids:
            if ast.col_det(player):
                print("Game over!")
                return
            for bul in group_shots:
                if ast.col_det(bul):
                    ast.split()
                    bul.kill()
        screen.fill(pygame.Color(0,0,0,255))
        #group_drawable.draw(screen)
        for obj in group_drawable:
            obj.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        

if __name__ == "__main__":
    main()
