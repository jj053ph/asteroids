from circleshape import *

from constants import *

from logger import *

import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    
    def update(self, dt):
        self.move(dt)


    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        
        angle = random.uniform(20,50)
        first_rotated_vector = self.position.rotate(angle)
        second_rotated_vector = self.position.rotate(-angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_rad)
        asteroid1.velocity = first_rotated_vector * 1.2

        asteroid2 = Asteroid(self.position.x, self.position.y, new_rad)
        asteroid2.velocity = second_rotated_vector * 1.2