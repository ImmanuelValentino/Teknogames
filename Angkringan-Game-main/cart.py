import random

import pygame

from settings import GROUND_Y

WOOD = [(168, 118, 74), (122, 82, 52), (92, 60, 40), (166, 60, 46)]  # planks, and the red of the awning

_smoke_images = {}


class Cart:
    """The angkringan each level is fought over. It is painted into the
    background; this is its health and the stretch of the lane in front of it
    where ghosts stand to break it. If it falls, the level is lost."""
    max_hp = 300

    def __init__(self, center_x, width, roof_y):
        self.rect = pygame.Rect(0, 0, width, 120)
        self.rect.midbottom = (center_x, GROUND_Y)
        self.roof_y = roof_y  # top of the painted cart, for what is drawn above it
        self.hp = self.max_hp
        self.last_hit_time = None
        self.last_smoke_time = 0

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        self.last_hit_time = pygame.time.get_ticks()

    def repair(self, amount):
        self.hp = min(self.max_hp, self.hp + amount)

    def is_standing(self):
        return self.hp > 0

    def just_hit(self):
        return self.last_hit_time is not None and pygame.time.get_ticks() - self.last_hit_time < 200

    def splinters(self, x, count=4):
        """Bits of wood knocked off where a ghost hits it at x."""
        away = 1 if x >= self.rect.centerx else -1
        return [Splinter(x, GROUND_Y - random.uniform(30, 90), away) for _ in range(count)]

    def wreck(self):
        """The burst of planks and smoke when it finally gives way."""
        def anywhere():
            return random.uniform(self.rect.left, self.rect.right), random.uniform(self.roof_y, GROUND_Y - 20)
        return ([Splinter(*anywhere(), random.choice((-1, 1)), plank=True) for _ in range(45)]
                + [Smoke(*anywhere()) for _ in range(14)])

    def smoke(self):
        """Smoke rising from it this frame: none while it is sound, thicker the worse off it is."""
        health = self.hp / self.max_hp
        if health > 0.5:
            return []
        now = pygame.time.get_ticks()
        if now - self.last_smoke_time < (40 if health <= 0 else 110 if health <= 0.25 else 280):
            return []
        self.last_smoke_time = now
        x = self.rect.centerx + random.uniform(-0.4, 0.4) * self.rect.width
        return [Smoke(x, self.roof_y + random.uniform(0, 50))]


class Splinter(pygame.sprite.Sprite):
    def __init__(self, x, y, away, plank=False):
        super().__init__()
        self.lifetime = 1000 if plank else 550
        size = (random.choice((8, 11, 15)), random.choice((3, 4))) if plank else (random.choice((3, 4, 6)), random.choice((2, 3)))
        self.image = pygame.Surface(size)
        self.image.fill(random.choice(WOOD))
        self.rect = self.image.get_rect(center=(x, y))
        self.x, self.y = float(x), float(y)
        self.vx = away * random.uniform(0.8, 4)
        self.vy = -random.uniform(2, 6)
        self.start = pygame.time.get_ticks()

    def update(self, dt):
        self.vy += 0.4
        self.x += self.vx
        self.y += self.vy
        self.rect.center = (self.x, self.y)
        if pygame.time.get_ticks() - self.start > self.lifetime:
            self.kill()


class Smoke(pygame.sprite.Sprite):
    lifetime = 1400

    def __init__(self, x, y):
        super().__init__()
        radius = random.choice((14, 20, 26))
        if radius not in _smoke_images:
            puff = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            for r in range(radius, 0, -2):
                pygame.draw.circle(puff, (176, 170, 166, int(150 * (1 - r / radius)) + 30), (radius, radius), r)
            _smoke_images[radius] = puff
        self.puff = _smoke_images[radius]
        self.image = self.puff
        self.rect = self.image.get_rect(center=(x, y))
        self.x, self.y = float(x), float(y)
        self.drift = random.uniform(-0.3, 0.5)
        self.start = pygame.time.get_ticks()

    def update(self, dt):
        left = 1 - (pygame.time.get_ticks() - self.start) / self.lifetime
        if left <= 0:
            self.kill()
            return
        self.x += self.drift
        self.y -= 0.9
        self.rect.center = (self.x, self.y)
        self.image = self.puff.copy()
        self.image.set_alpha(int(255 * left))
