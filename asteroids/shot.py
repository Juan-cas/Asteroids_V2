import circleshape
from constants import SHOT_RADIUS, LINE_WIDTH
import pygame
from circleshape import CircleShape


class Shot(CircleShape):
    def __init__(self, x: float, y: float):
        super().__init__(x,y,SHOT_RADIUS)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    def update(self, dt) -> None:
        self.position += (self.velocity * dt)
