import math
import random

import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_Y

# "dust": Level 1's warm gust of dust and sandy soil, ahead of the Pocong
GRAINS_PER_FRAME = 8    # at full strength
PUFFS_PER_FRAME = 0.6
SAND = [(232, 210, 168), (214, 184, 132), (188, 152, 100), (150, 114, 74)]

# "cold": Level 2's chill wind full of petals and night leaves, ahead of the Kuntilanak
PETALS_PER_FRAME = 2.2
STREAKS_PER_FRAME = 1.2
PETALS = [(240, 238, 246), (244, 214, 226), (226, 214, 244)]   # white, pale pink, lilac
LEAVES = [(58, 98, 76), (74, 124, 112), (38, 70, 62)]           # greens gone dark at night
FROST = (196, 220, 255)

# "drizzle": Level 3's thick fog, thin rain and flung water, ahead of Nenek Gayung
DROPS_PER_FRAME = 5
FOG_PER_FRAME = 0.35
SPLASHES_PER_FRAME = 0.1
RAIN = (190, 212, 238)
WATER = [(214, 236, 255), (150, 200, 240), (96, 160, 220)]
FOG = (190, 200, 212)
FOG_FRAMES = 110        # how long one bank of fog takes to thicken and thin again

# "whirlwind": Level 4's small twisters in a storm of leaves and snapped twigs,
# ahead of the Genderuwo
STORM_LEAVES_PER_FRAME = 4.5
TWIGS_PER_FRAME = 0.6
SECOND_TWISTER_MS = 1300    # the first twister comes at once, the second after this
STORM_LEAVES = [(74, 110, 60), (110, 128, 58), (138, 104, 52), (58, 86, 56)]   # green to dry brown
BARK = [(92, 64, 44), (120, 88, 58), (64, 46, 34)]
FUNNEL = (196, 184, 156)

# style: sound effect, colour the whole scene is tinted while it lasts and how
# strongly, and how long it lasts in ms
STYLES = {
    "dust": ("wind.wav", (170, 140, 96), 44, 2600),
    "cold": ("cold_wind.wav", (110, 150, 215), 40, 2600),
    "drizzle": ("drizzle.wav", (150, 165, 182), 70, 3800),
    "whirlwind": ("whirlwind.wav", (128, 116, 84), 38, 3800),
}

_images = {}


def _grain_image(length, height, color, alpha):
    """A streak of sand or a bead of water: a few pixels of flat colour, like the pixel art."""
    key = ("grain", length, height, color, alpha)
    if key not in _images:
        image = pygame.Surface((length, height), pygame.SRCALPHA)
        image.fill((*color, alpha))
        _images[key] = (image,)
    return _images[key]


def _puff_image(radius):
    """A soft cloud of dust rolling along the ground."""
    key = ("puff", radius)
    if key not in _images:
        image = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        for r in range(radius, 0, -2):
            alpha = int(80 * (1 - r / radius))
            pygame.draw.circle(image, (*SAND[1], alpha), (radius, radius), r)
        _images[key] = (image,)
    return _images[key]


def _tumbling_images(kind, length, color):
    """A petal, leaf or twig seen at eight angles, to cycle through as it tumbles."""
    key = (kind, length, color)
    if key not in _images:
        flat = pygame.Surface((length, length // 2 + 1), pygame.SRCALPHA)
        if kind == "twig":
            # a snapped stick with the stub of a side shoot
            middle = flat.get_height() // 2
            pygame.draw.line(flat, color, (0, middle), (length - 1, middle), 2)
            pygame.draw.line(flat, color, (length * 3 // 5, middle), (length * 3 // 5 + 3, 0))
        else:
            pygame.draw.ellipse(flat, color, flat.get_rect())
        if kind == "leaf":
            # a darker midrib and a pointed tip
            dark = tuple(c * 2 // 3 for c in color)
            pygame.draw.line(flat, dark, (1, flat.get_height() // 2), (length - 2, flat.get_height() // 2))
            flat.set_at((0, 0), (0, 0, 0, 0))
            flat.set_at((0, flat.get_height() - 1), (0, 0, 0, 0))
        _images[key] = tuple(pygame.transform.rotate(flat, angle) for angle in range(0, 360, 45))
    return _images[key]


def _fog_images(radius):
    """A wide bank of fog, as frames that thicken and then thin out again."""
    key = ("fog", radius)
    if key not in _images:
        width, height = radius * 3, radius
        bank = pygame.Surface((width, height), pygame.SRCALPHA)
        for step in range(12, 0, -1):
            alpha = int(66 * (1 - step / 12))
            w, h = width * step // 12, height * step // 12
            pygame.draw.ellipse(bank, (*FOG, alpha), ((width - w) // 2, (height - h) // 2, w, h))
        frames = []
        for level in (0.15, 0.35, 0.6, 0.85, 1, 1, 1, 1, 0.85, 0.6, 0.35, 0.15):
            frame = bank.copy()
            frame.fill((255, 255, 255, int(255 * level)), special_flags=pygame.BLEND_RGBA_MULT)
            frames.append(frame)
        _images[key] = tuple(frames)
    return _images[key]


def _ring_image(radius, alpha):
    """One slice of a twister's funnel, seen from the side."""
    key = ("ring", radius, alpha)
    if key not in _images:
        image = pygame.Surface((radius * 2, radius // 2 + 3), pygame.SRCALPHA)
        pygame.draw.ellipse(image, (*FUNNEL, alpha // 2), image.get_rect())
        pygame.draw.ellipse(image, (*FUNNEL, alpha), image.get_rect(), 2)
        _images[key] = image
    return _images[key]


def _drop_image(length, alpha):
    """A raindrop: a short stroke leaning the way the drizzle drifts."""
    key = ("drop", length, alpha)
    if key not in _images:
        image = pygame.Surface((4, length), pygame.SRCALPHA)
        pygame.draw.line(image, (*RAIN, alpha), (3, 0), (0, length - 1))
        _images[key] = (image,)
    return _images[key]


def _ripple_images():
    """Where water hits the ground: a ring that spreads and fades."""
    key = "ripple"
    if key not in _images:
        frames = []
        for width, alpha in ((6, 220), (10, 180), (14, 130), (18, 80), (20, 40)):
            frame = pygame.Surface((20, 16), pygame.SRCALPHA)
            pygame.draw.ellipse(frame, (*WATER[0], alpha), ((20 - width) // 2, 10, width, max(3, width // 3)), 1)
            frames.append(frame)
        _images[key] = tuple(frames)
    return _images[key]


class Mote:
    __slots__ = ("x", "y", "vx", "vy", "sway", "frames", "turn", "spin", "gravity", "floor", "fades")

    def __init__(self, x, y, vx, vy, frames, spin=0.0, sways=True, gravity=0.0, floor=None, fades=False):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.sway = random.uniform(0, math.tau) if sways else None  # None flies straight
        self.frames = frames
        self.turn = 0.0 if fades else random.uniform(0, len(frames))
        self.spin = spin        # animation frames per game frame
        self.gravity = gravity
        self.floor = floor      # y at which falling water lands and leaves a ripple
        self.fades = fades      # plays its frames once, then is gone


class Twister:
    """A small whirlwind crossing the lane: a snaking funnel of dusty air with
    leaves and twigs circling up it."""
    HEIGHT = 200
    FOOT, TOP = 7, 56   # the funnel's radius at the ground and at its top
    RINGS = 26

    def __init__(self):
        self.x = SCREEN_WIDTH + 70
        self.speed = random.uniform(4.2, 5.6)
        self.age = random.uniform(0, 100)
        # each piece of debris: its images, where in the climb it starts, how far out it rides
        self.debris = []
        for _ in range(40):
            if random.random() < 0.7:
                frames = _tumbling_images("leaf", random.choice((8, 10, 13)), random.choice(STORM_LEAVES))
            else:
                frames = _tumbling_images("twig", random.choice((9, 12)), random.choice(BARK))
            self.debris.append((frames, random.random(), random.uniform(0.8, 1.25)))

    def update(self):
        self.x -= self.speed
        self.age += 1

    def gone(self):
        return self.x < -90

    def spine(self, climb):
        """Where the funnel's centre is, and how wide it is, at climb 0 (ground) .. 1 (top)."""
        lean = math.sin(self.age * 0.18 + climb * 7) * (4 + climb * 12)
        return self.x + lean, self.FOOT + (self.TOP - self.FOOT) * climb ** 1.4

    def draw(self, surface):
        ground = GROUND_Y + 6
        for i in range(self.RINGS):
            climb = i / (self.RINGS - 1)
            x, radius = self.spine(climb)
            ring = _ring_image(int(radius), 150 - i * 4)
            surface.blit(ring, (x - radius, ground - self.HEIGHT * climb - ring.get_height() // 2))
        for frames, start, reach in self.debris:
            climb = (self.age * 0.011 + start) % 1
            x, radius = self.spine(climb)
            angle = self.age * 0.33 + start * 40
            image = frames[int(self.age * 0.4 + start * 8) % len(frames)]
            surface.blit(image, (x + math.cos(angle) * radius * reach,
                                 ground - self.HEIGHT * climb + math.sin(angle) * radius * 0.25))


class Weather:
    """What blows in across the lane just before a wave of ghosts arrives:
    the sign that they are coming."""

    def __init__(self):
        self.motes = []
        self.twisters = []
        self.twisters_sent = 0
        self.style = "dust"
        self.elapsed = None  # ms into the current spell, None when calm
        self.haze = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)

    def start(self, style):
        """Begin a spell of weather; returns the sound effect that goes with it."""
        self.style = style
        self.elapsed = 0
        self.twisters_sent = 0
        return STYLES[style][0]

    def clear(self):
        self.motes = []
        self.twisters = []
        self.elapsed = None

    def strength(self):
        """0..1: swells quickly, holds, then dies down."""
        if self.elapsed is None:
            return 0
        progress = self.elapsed / STYLES[self.style][3]
        return max(0, min(1, progress / 0.15, (1 - progress) / 0.3))

    def update(self, dt):
        if self.elapsed is not None:
            self.elapsed += dt
            if self.elapsed >= STYLES[self.style][3]:
                self.elapsed = None
        strength = self.strength()
        if strength:
            {"dust": self.blow_dust, "cold": self.blow_cold,
             "drizzle": self.drizzle, "whirlwind": self.whirl}[self.style](strength)
        for twister in self.twisters:
            twister.update()
        self.twisters = [twister for twister in self.twisters if not twister.gone()]

        staying = []
        for mote in self.motes:
            mote.vy += mote.gravity
            mote.x += mote.vx
            mote.y += mote.vy
            if mote.sway is not None:
                mote.y += math.sin(mote.x / 45 + mote.sway) * 0.5
            mote.turn += mote.spin
            if mote.floor is not None and mote.y >= mote.floor:
                staying.append(Mote(mote.x - 10, mote.floor - 12, 0, 0, _ripple_images(),
                                    spin=0.3, sways=False, fades=True))
            elif (mote.x > -130 and mote.y < SCREEN_HEIGHT + 60
                  and not (mote.fades and mote.turn >= len(mote.frames))):
                staying.append(mote)
        self.motes = staying

    def blow_dust(self, strength):
        for _ in range(int(strength * GRAINS_PER_FRAME + random.random())):
            # most of the sand is kicked up low, near the ground
            y = random.triangular(GROUND_Y - 200, GROUND_Y + 40, GROUND_Y - 6)
            size = random.choice((2, 2, 3, 3, 4))
            frames = _grain_image(size * random.choice((1, 2, 4)), size,
                                  random.choice(SAND), random.choice((150, 200, 240)))
            self.motes.append(Mote(SCREEN_WIDTH + random.uniform(0, 60), y,
                                   -random.uniform(7, 15), random.uniform(-0.6, 0.3), frames))
        if random.random() < strength * PUFFS_PER_FRAME:
            radius = random.choice((22, 32, 46))
            y = GROUND_Y - radius + random.uniform(-30, 16)
            self.motes.append(Mote(SCREEN_WIDTH + radius, y, -random.uniform(4, 7), 0, _puff_image(radius)))

    def blow_cold(self, strength):
        for _ in range(int(strength * PETALS_PER_FRAME + random.random())):
            # torn from the trees: they come in at every height, sinking as they race across
            if random.random() < 0.55:
                frames = _tumbling_images("petal", random.choice((7, 9, 11)), random.choice(PETALS))
            else:
                frames = _tumbling_images("leaf", random.choice((10, 13, 16)), random.choice(LEAVES))
            self.motes.append(Mote(SCREEN_WIDTH + random.uniform(0, 80), random.uniform(40, GROUND_Y + 20),
                                   -random.uniform(13, 22), random.uniform(0.2, 1.8),
                                   frames, spin=random.uniform(0.15, 0.45)))
        for _ in range(int(strength * STREAKS_PER_FRAME + random.random())):
            # the wind itself: thin pale lines, faster than anything it carries
            frames = _grain_image(random.choice((50, 80, 120)), random.choice((1, 2)),
                                  FROST, random.choice((40, 70, 100)))
            self.motes.append(Mote(SCREEN_WIDTH + random.uniform(0, 120), random.uniform(70, SCREEN_HEIGHT - 20),
                                   -random.uniform(26, 36), 0, frames))

    def drizzle(self, strength):
        for _ in range(int(strength * DROPS_PER_FRAME + random.random())):
            # thin rain over the whole lane, each drop ending in a ripple
            frames = _drop_image(random.choice((8, 11, 14)), random.choice((110, 150, 190)))
            self.motes.append(Mote(random.uniform(0, SCREEN_WIDTH + 120), -20,
                                   -random.uniform(2, 3.5), random.uniform(13, 18), frames, sways=False,
                                   floor=random.uniform(GROUND_Y - 24, SCREEN_HEIGHT - 6)))
        if random.random() < strength * FOG_PER_FRAME:
            # banks of fog well up anywhere, thickest low down, and creep the way the ghosts will come
            radius = random.choice((70, 100, 130))
            frames = _fog_images(radius)
            y = random.triangular(120, GROUND_Y + 30, GROUND_Y - 30) - radius // 2
            self.motes.append(Mote(random.uniform(-100, SCREEN_WIDTH - 100), y, -random.uniform(1.2, 2.6), 0,
                                   frames, spin=len(frames) / FOG_FRAMES, sways=False, fades=True))
        if random.random() < strength * SPLASHES_PER_FRAME:
            # a dipperful of water: flung in low from the right, or bursting up from a puddle
            flung = random.random() < 0.6
            x = SCREEN_WIDTH + 10 if flung else random.uniform(80, SCREEN_WIDTH - 80)
            y = GROUND_Y - (random.uniform(30, 70) if flung else 4)
            for _ in range(random.randint(16, 26)):
                size = random.choice((2, 3, 4, 4, 5))
                vx = -random.uniform(5, 12) if flung else random.uniform(-3.5, 3.5)
                self.motes.append(Mote(x, y, vx, -random.uniform(2.5, 7.5),
                                       _grain_image(size, size, random.choice(WATER), random.choice((190, 235))),
                                       sways=False, gravity=0.4, floor=GROUND_Y + random.uniform(-6, 26)))

    def whirl(self, strength):
        if self.twisters_sent < 1 + (self.elapsed > SECOND_TWISTER_MS):
            self.twisters_sent += 1
            self.twisters.append(Twister())
        for _ in range(int(strength * STORM_LEAVES_PER_FRAME + random.random())):
            # leaves stripped off in handfuls, thrown about at every height
            frames = _tumbling_images("leaf", random.choice((8, 10, 13, 16)), random.choice(STORM_LEAVES))
            self.motes.append(Mote(SCREEN_WIDTH + random.uniform(0, 90), random.uniform(20, GROUND_Y + 24),
                                   -random.uniform(9, 19), random.uniform(-1.5, 2.2),
                                   frames, spin=random.uniform(0.2, 0.5)))
        if random.random() < strength * TWIGS_PER_FRAME:
            # snapped twigs are heavier: they arc down as they go
            frames = _tumbling_images("twig", random.choice((10, 14, 18)), random.choice(BARK))
            self.motes.append(Mote(SCREEN_WIDTH + random.uniform(0, 60), random.uniform(80, GROUND_Y - 40),
                                   -random.uniform(8, 15), -random.uniform(0, 3), frames,
                                   spin=random.uniform(0.15, 0.4), sways=False, gravity=0.1))

    def draw(self, surface):
        strength = self.strength()
        if strength:
            _, tint, alpha, _ = STYLES[self.style]
            self.haze.fill((*tint, int(alpha * strength)))
            surface.blit(self.haze, (0, 0))
        for twister in self.twisters:
            twister.draw(surface)
        for mote in self.motes:
            surface.blit(mote.frames[int(mote.turn) % len(mote.frames)], (mote.x, mote.y))
