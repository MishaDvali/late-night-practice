"""A window you can draw on. It knows nothing about boids or any other project.

Coordinates are in pixels: (0, 0) is the top left corner, x grows to the right
and y grows down. Angles are in radians: 0 points right, and because y grows
down, a growing angle turns clockwise. So moving "forward" is always:

    x += cos(angle) * speed
    y += sin(angle) * speed
"""

from math import cos, pi, sin

import pygame

BACKGROUND = (15, 20, 40)
WHITE = (255, 255, 255)


class Window:
    def __init__(self, width=800, height=600, title="late-night-practice", fps=60):
        pygame.init()
        self.width = width
        self.height = height
        self.fps = fps
        self._screen = pygame.display.set_mode((width, height))
        self._clock = pygame.time.Clock()
        self._open = True
        pygame.display.set_caption(title)
        self._screen.fill(BACKGROUND)

    def is_open(self):
        """False once the user has closed the window or pressed Escape."""
        return self._open

    def draw_triangle(self, x, y, angle, size=10, color=WHITE):
        """Draw a triangle centred on (x, y) with its nose pointing along angle."""
        nose = (x + cos(angle) * size, y + sin(angle) * size)
        left = (x + cos(angle - 0.8 * pi) * size, y + sin(angle - 0.8 * pi) * size)
        right = (x + cos(angle + 0.8 * pi) * size, y + sin(angle + 0.8 * pi) * size)
        pygame.draw.polygon(self._screen, color, [nose, left, right])

    def draw_circle(self, x, y, radius, color=WHITE, outline=False):
        pygame.draw.circle(self._screen, color, (x, y), radius, 1 if outline else 0)

    def show(self):
        """Show everything drawn since the last call, then start a blank frame.

        Also waits just long enough to keep the speed at `fps` frames a second.
        """
        pygame.display.flip()
        self._clock.tick(self.fps)
        self._screen.fill(BACKGROUND)

        for event in pygame.event.get():
            escape = event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            if event.type == pygame.QUIT or escape:
                self._open = False
        if not self._open:
            pygame.quit()
