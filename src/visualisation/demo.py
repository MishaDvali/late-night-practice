"""Shows how to use Window. Run from the src folder: python -m visualisation.demo"""

from math import cos, pi, sin
from random import uniform

from visualisation import Window


class Wanderer:
    """Swims forward and turns a little at random. Not a boid, just an example."""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = uniform(0, 2 * pi)

    def move(self, width, height):
        self.angle += uniform(-0.1, 0.1)
        self.x = (self.x + cos(self.angle) * 2) % width
        self.y = (self.y + sin(self.angle) * 2) % height


def main():
    window = Window(title="Visualisation demo")
    wanderers = [
        Wanderer(uniform(0, window.width), uniform(0, window.height))
        for _ in range(50)
    ]

    while window.is_open():
        for wanderer in wanderers:
            wanderer.move(window.width, window.height)
            window.draw_triangle(wanderer.x, wanderer.y, wanderer.angle)

        first = wanderers[0]
        window.draw_circle(first.x, first.y, 50, color=(90, 180, 255), outline=True)
        window.show()


if __name__ == "__main__":
    main()
