from boids.fish import Fish


class TankFish:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.fishes = [Fish(width / 2, height / 2, other_fishes=[])]

    # todo for Liuba: update, and generating more fish
