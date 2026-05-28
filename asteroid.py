import random
from logger import log_event
from constants import *
import pygame
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        asteroid_prime_velocity = self.velocity.rotate(angle)
        asteroid_subprime_velocity = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_prime = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid_subprime = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid_prime.velocity = asteroid_prime_velocity * 1.2
        asteroid_subprime.velocity = asteroid_subprime_velocity * 1.2
