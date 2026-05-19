import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)
        return self.position

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            split_direction = random.uniform(20, 50)
            direction_one = self.velocity.rotate(split_direction)
            direction_two = self.velocity.rotate(-split_direction)
            radius = self.radius - ASTEROID_MIN_RADIUS
            first_new = Asteroid(self.position.x, self.position.y, radius)
            second_new = Asteroid(self.position.x, self.position.y, radius)
            first_new.velocity = (direction_one * 1.2)
            second_new.velocity = (direction_two * 1.2)
