import pygame
import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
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
        __temp = random.uniform(20,50)
        __temp2 = self.velocity.rotate(__temp)
        __temp3 = self.velocity.rotate(-__temp)
        __new_radius = self.radius - ASTEROID_MIN_RADIUS
        i = Asteroid(self.position.x,self.position.y, self.radius)
        j = Asteroid(self.position.x,self.position.y, self.radius)
        i.velocity = __temp2 * 1.2
        j.velocity = __temp3 * 1.2
        i.radius = __new_radius
        j.radius = __new_radius
