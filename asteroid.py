# Imports
import random

import pygame

from circleshape import CircleShape

# Modules
from constants import *
from logger import log_event, log_state


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        # Variables
        random_angle = random.uniform(20, 50)
        multiplier = 1.2
        new_vector_1 = pygame.math.Vector2.rotate(self.velocity, random_angle)
        new_vector_2 = pygame.math.Vector2.rotate(self.velocity, -random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn new asteroids
        new_asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
        new_asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)

        # New asteroid movement
        new_asteroid2.velocity = new_vector_1 * multiplier
        new_asteroid1.velocity = new_vector_2 * multiplier
