# Built-in Imports
import pygame
import sys

# Module Imports
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    print(f"☆*: .｡. o(≧▽≦)o .｡.:*☆")
    print("")
    print(f"╰(*°▽°*)╯q(≧▽≦q)(～￣▽￣)～o(≧口≦)o(╬▔皿▔)╯")
    print("")
    print(f"( ˘︹˘ )(⊙x⊙;)（︶^︶）┻━┻ ︵ヽ(`Д´)ﾉ︵ ┻━┻")

    # Initial Variables
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    # Player Varialbe
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()

    while True:
        # Initialize log
        log_state()

        # Checks for game exit
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Game Exited")
                return

        # Color screen
        screen.fill("black")

        # Update groups
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for object in drawable:
            object.draw(screen)

        # Shoot Asteroids
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # Floop the pig
        pygame.display.flip()
        # Tick rate
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
