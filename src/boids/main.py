"""Run from the src folder: python -m boids.main"""

from boids.tank_fish import TankFish
from visualisation import Window


def main():
    window = Window(title="Boids")
    tank = TankFish(window.width, window.height)

    while window.is_open():
        # call tank.update() here once it exists
        for fish in tank.fishes:
            window.draw_triangle(fish.x, fish.y, angle=0)
        window.show()


if __name__ == "__main__":
    main()
