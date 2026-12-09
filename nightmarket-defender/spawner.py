import random

import pygame

from enemies import Pocong, Kuntilanak, NenekGayung, Genderuwo
from settings import SCREEN_WIDTH, GROUND_Y

# Each level: its name, its background image in assets/images, and its waves.
# "weather": what blows in ahead of every wave (a style from weather.py), if anything.
# "cart": where the angkringan stands in that background: the x of its middle,
# the width of its front, and the y of its roof (see tools/build_background.py).
# Each wave: how many enemies to spawn, from which pool, and the spawn interval.
LEVELS = [
    {
        "name": "Pinggir Jalan Kota",
        "background": "background_level1",
        "cart": (610, 240, 235),
        "weather": "dust",
        "waves": [
            {"count": 5, "pool": [Pocong], "interval": 1400},
            {"count": 7, "pool": [Pocong], "interval": 1200},
            {"count": 9, "pool": [Pocong], "interval": 1000},
        ],
    },
    {
        "name": "Hutan Beringin",
        "background": "background_level2",
        "cart": (600, 240, 235),
        "weather": "cold",
        "waves": [
            {"count": 6, "pool": [Pocong, Kuntilanak], "interval": 1300},
            {"count": 8, "pool": [Pocong, Kuntilanak], "interval": 1100},
            {"count": 10, "pool": [Pocong, Kuntilanak], "interval": 950},
        ],
    },
    {
        "name": "Gang Belakang Pasar",
        "background": "background_level3",
        "cart": (420, 220, 250),
        "weather": "drizzle",
        "waves": [
            {"count": 7, "pool": [Pocong, Kuntilanak, NenekGayung], "interval": 1200},
            {"count": 9, "pool": [Pocong, Kuntilanak, NenekGayung], "interval": 1000},
            {"count": 12, "pool": [Pocong, Kuntilanak, NenekGayung], "interval": 900},
        ],
    },
    {
        "name": "Gapura Fajar",
        "background": "background_level4",
        "cart": (622, 240, 234),
        "weather": "whirlwind",
        "waves": [
            {"count": 8, "pool": [Pocong, Kuntilanak, NenekGayung], "interval": 1100},
            {"count": 10, "pool": [Pocong, Kuntilanak, NenekGayung], "interval": 950},
            # the final boss comes alone
            {"count": 1, "pool": [Genderuwo], "interval": 1500},
        ],
    },
]


class Spawner:
    def __init__(self, waves, cart):
        self.waves = waves
        self.cart = cart
        self.wave_index = 0
        self.spawned_in_wave = 0
        # like every later wave, the first one sends its first enemy one
        # interval after it starts
        self.last_spawn_time = pygame.time.get_ticks()
        self.wave_cleared_pause = 2000
        self.wave_clear_time = None
        self.finished = False

    def current_wave(self):
        return self.waves[self.wave_index]

    def is_wave_spawn_done(self):
        return self.spawned_in_wave >= self.current_wave()["count"]

    def update(self, enemies_group):
        if self.finished:
            return None

        now = pygame.time.get_ticks()
        wave = self.current_wave()

        if not self.is_wave_spawn_done():
            if now - self.last_spawn_time >= wave["interval"]:
                self.last_spawn_time = now
                self.spawned_in_wave += 1
                enemy_cls = random.choice(wave["pool"])
                # they come out of the dark at either end of the lane
                x = random.choice((-20, SCREEN_WIDTH + 20))
                enemy = enemy_cls(x, GROUND_Y)
                # cart-seekers spread out along its front rather than piling up
                enemy.cart_reach = random.uniform(0.2, 0.5) * self.cart.rect.width
                enemies_group.add(enemy)
            return None

        # All enemies for this wave spawned — wait until the group is empty.
        if len(enemies_group) == 0:
            if self.wave_clear_time is None:
                self.wave_clear_time = now
            elif now - self.wave_clear_time >= self.wave_cleared_pause:
                self.wave_clear_time = None
                if self.wave_index + 1 < len(self.waves):
                    self.wave_index += 1
                    self.spawned_in_wave = 0
                    self.last_spawn_time = now
                else:
                    self.finished = True
                    return "level_cleared"
        return None
