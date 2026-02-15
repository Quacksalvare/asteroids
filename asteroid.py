import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        log_event("asteroid_split")
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        split_angle = random.uniform(20, 50)
        child_one_vector = self.velocity.rotate(split_angle)
        child_two_vector = self.velocity.rotate(-split_angle)
        child_radius = self.radius - ASTEROID_MIN_RADIUS
        child_one = Asteroid(self.position.x, self.position.y, child_radius)
        child_one.velocity = child_one_vector * 1.2
        child_two = Asteroid(self.position.x, self.position.y, child_radius)
        child_two.velocity = child_two_vector * 1.2

                    