import pygame, random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self,x, y,radius) -> None:
        super().__init__(x,y,radius)

    def draw(self,screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += (self.velocity * dt)

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        first_asteroid = self.velocity.rotate(random_angle)
        second_asteroid = self.velocity.rotate(random_angle * -1)
        Asteroid.containers = self.containers
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_north = Asteroid(self.position[0], self.position[1], new_radius)
        new_asteroid_north.velocity = first_asteroid * 1.2
        new_asteroid_south = Asteroid(self.position[0], self.position[1], new_radius)
        new_asteroid_south.velocity = second_asteroid * 1.2



