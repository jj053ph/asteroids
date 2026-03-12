from circleshape import *

from constants import *


class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    
    
    def update(self, dt):
        self.move(dt)


    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        self.position += (self.velocity * dt)