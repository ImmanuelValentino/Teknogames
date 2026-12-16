"""Story intro: three fading panels built from the game's own backdrops and sprites,
so the art matches the levels, heroes and ghosts."""
import math

import pygame

import audio
import ui
from settings import SCREEN_WIDTH, SCREEN_HEIGHT
from sprites import load_background, load_frames

SLIDES = [
    "One quiet night at the local night market, the glowing lanterns began to flicker and go out one by one...",
    "The eerie silence broke as creepy footsteps and chilling laughter echoed from the end of the dark street.",
    "Four brave vendors refused to run away. They armed themselves with their daily tools to defend the market until dawn!",
]

SLIDE_MS = 6200
FADE_MS = 800
TYPE_MS_PER_CHAR = 28

SKIP_RECT = pygame.Rect(SCREEN_WIDTH - 340, 8, 324, 40)
LETTERBOX = 56  # cinematic bars top and bottom

# (ms into the slide, sound) cues, timed to what is on screen
CUES = [
    [(int(SLIDE_MS * f), "lantern_out.wav") for f in (0.12, 0.26, 0.38, 0.5, 0.62, 0.74)],
    [(400, "footsteps.wav"), (1900, "ghost_laugh.wav"), (3600, "footsteps.wav")],
    [(300, "footsteps.wav"), (2100, "vendor_ready.wav")],
]

_cache = {}


def _dim(image, factor):
    out = image.copy()
    v = int(255 * factor)
    out.fill((v, v, v), special_flags=pygame.BLEND_RGB_MULT)
    return out


def _silhouette(name, index):
    key = ("sil", name, index)
    if key not in _cache:
        img = load_frames(name)[0][index].copy()
        img.fill((14, 10, 22), special_flags=pygame.BLEND_RGB_MULT)
        _cache[key] = img
    return _cache[key]


def _glow(radius, color):
    key = ("glow", radius, color)
    if key not in _cache:
        s = pygame.Surface((radius * 2, radius * 2))
        for r in range(radius, 0, -2):
            k = (1 - r / radius) ** 2
            pygame.draw.circle(s, tuple(int(c * k) for c in color), (radius, radius), r)
        _cache[key] = s
    return _cache[key]


# lantern positions taken from background_level1.png (string lights + hanging lamps)
LANTERNS = [(x, int(196 + 24 * math.sin((x - 260) / 530 * math.pi))) for x in range(262, 790, 44)] + [
    (90, 104), (36, 138), (117, 78), (738, 200), (848, 182), (884, 168), (938, 134), (476, 380),
    (219, 288), (262, 288), (781, 430), (717, 424),
]


class Cutscene:
    def __init__(self):
        self.index = 0
        self.t = 0
        self.done = False
        self.cue = 0
        audio.play_music("cutscene.wav", loop=False)

    def finish(self):
        self.done = True
        audio.stop_music(fade_ms=700)
        audio.stop_sfx()

    def skip(self):
        self.finish()

    def next_slide(self):
        if self.done:  # sudah selesai: jangan geser index melewati slide terakhir
            return
        self.index += 1
        self.t = 0
        self.cue = 0
        if self.index >= len(SLIDES):
            self.finish()
        else:
            audio.play_sfx("slide_change.wav")

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.skip()
            elif event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_RIGHT):
                self.next_slide()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if SKIP_RECT.collidepoint(event.pos):
                self.skip()

    def update(self, dt):
        # Tombol di slide terakhir membuat index melewati SLIDES dalam frame yang sama
        # dengan update ini; main.py baru memindah state setelah update selesai.
        if self.done or self.index >= len(SLIDES):
            return
        self.t += dt
        cues = CUES[self.index]
        while self.cue < len(cues) and self.t >= cues[self.cue][0]:
            audio.play_sfx(cues[self.cue][1])
            self.cue += 1
        if self.t >= SLIDE_MS:
            self.next_slide()

    # ---------- panels ----------
    def _panel_lanterns(self, surface, p):
        bg = load_background("background_level1")
        if bg is None:
            surface.fill((20, 14, 26))
            return
        # the scene sinks into darkness as the lanterns go out one by one
        surface.blit(_dim(bg, 1.0 - 0.8 * min(1.0, p * 1.2)), (0, 0))
        now = pygame.time.get_ticks()
        n = len(LANTERNS)
        for i, (x, y) in enumerate(LANTERNS):
            off_at = (i / n) * 0.8 + 0.05  # each lantern goes out at its own moment
            if p >= off_at:
                continue
            flicker = 1.0
            if off_at - p < 0.08:  # sputters before dying
                flicker = 0.4 + 0.6 * abs(math.sin(now / 55 + i))
            g = _glow(24, (int(255 * flicker), int(170 * flicker), int(70 * flicker)))
            surface.blit(g, (x - 24, y - 24), special_flags=pygame.BLEND_RGB_ADD)

    def _panel_ghosts(self, surface, p):
        bg = load_background("background_level2")
        if bg is None:
            surface.fill((10, 8, 18))
            return
        surface.blit(_dim(bg, 0.55), (0, 0))
        now = pygame.time.get_ticks()
        # ghosts emerge from the far end of the path and shamble toward us
        ghosts = [("genderuwo", 110, 0.0), ("kuntilanak", 225, 0.1), ("pocong", 335, 0.2), ("nenek_gayung", 440, 0.3)]
        for i, (name, x_end, delay) in enumerate(ghosts):
            q = max(0.0, min(1.0, (p - delay) / (0.75 - delay * 0.5)))
            if q <= 0:
                continue
            frames = load_frames(name)[0]
            frame = _silhouette(name, (now // 260 + i) % len(frames))
            scale = 0.5 + 0.6 * q
            w, h = round(frame.get_width() * scale), round(frame.get_height() * scale)
            img = pygame.transform.scale(frame, (w, h))
            img.set_alpha(int(255 * min(1.0, q * 2.2)))
            x = int(x_end + (1 - q) * 60)
            y = int(300 + 108 * q)
            bob = int(3 * math.sin(now / 200 + i))
            surface.blit(img, img.get_rect(midbottom=(x, y + bob)))
            eyes = _glow(10, (200, 30, 30))
            surface.blit(eyes, eyes.get_rect(center=(x, y - int(h * 0.7) + bob)), special_flags=pygame.BLEND_RGB_ADD)
        # drifting fog
        fog = _cache.setdefault("fog", self._make_fog())
        off = int(now / 25) % SCREEN_WIDTH
        surface.blit(fog, (-off, 300))
        surface.blit(fog, (SCREEN_WIDTH - off, 300))

    @staticmethod
    def _make_fog():
        fog = pygame.Surface((SCREEN_WIDTH, 240), pygame.SRCALPHA)
        for y in range(240):
            a = int(90 * math.sin(y / 240 * math.pi))
            pygame.draw.line(fog, (150, 160, 190, a), (0, y), (SCREEN_WIDTH, y))
        return fog

    def _panel_vendors(self, surface, p):
        bg = load_background("background_level1")
        if bg is None:
            surface.fill((30, 20, 26))
            return
        surface.blit(_dim(bg, 0.45), (0, 0))
        now = pygame.time.get_ticks()
        # warm lantern pool behind the vendors
        warm = _glow(300, (120, 70, 30))
        surface.blit(warm, warm.get_rect(center=(480, 330)), special_flags=pygame.BLEND_RGB_ADD)
        ground = 382
        slide_in = min(1.0, p * 3)
        for i, (name, x) in enumerate(zip(ui.HEROES, (250, 370, 490, 610))):
            frames = load_frames(name)
            if not frames:
                continue
            xs = x - int((1 - slide_in) * 260)
            img = pygame.transform.scale(frames[0][0], tuple(round(c * 1.6) for c in frames[0][0].get_size()))
            if slide_in >= 1.0:  # standing ready: tiny breathing bob
                ground_i = ground + int(2 * math.sin(now / 240 + i))
            else:
                img = pygame.transform.scale(
                    frames[0][(now // 170 + i) % len(frames[0])], img.get_size())
                ground_i = ground
            sh = pygame.Surface((int(img.get_width() * 0.9), 14), pygame.SRCALPHA)
            pygame.draw.ellipse(sh, (0, 0, 0, 130), sh.get_rect())
            surface.blit(sh, sh.get_rect(center=(xs, ground_i)))
            surface.blit(img, img.get_rect(midbottom=(xs, ground_i)))
        # name tags under each vendor
        if slide_in >= 1.0:
            for name, x in zip(ui.HEROES, (250, 370, 490, 610)):
                ui.draw_text(surface, name.upper(), (x, ground + 16), ui.FONT_SMALL, ui.AMBER, center=True)

    # ---------- main draw ----------
    def draw(self, surface, mouse_pos):
        p = min(1.0, self.t / SLIDE_MS)
        surface.fill((0, 0, 0))
        (self._panel_lanterns, self._panel_ghosts, self._panel_vendors)[self.index](surface, p)

        # letterbox bars + caption
        pygame.draw.rect(surface, (0, 0, 0), (0, 0, SCREEN_WIDTH, LETTERBOX))
        pygame.draw.rect(surface, (0, 0, 0), (0, SCREEN_HEIGHT - 116, SCREEN_WIDTH, 116))
        text = SLIDES[self.index]
        shown = text[: int(self.t / TYPE_MS_PER_CHAR)]
        lines = ui.wrap_text(text, ui.FONT_MED, SCREEN_WIDTH - 140)
        y = SCREEN_HEIGHT - 100
        count = 0
        for line in lines:
            part = shown[count:count + len(line)]
            count += len(line) + 1
            if part:
                ui.draw_text(surface, part, (SCREEN_WIDTH // 2, y), ui.FONT_MED, ui.CREAM, center=True)
            y += 30

        # slide dots
        for i in range(len(SLIDES)):
            col = ui.AMBER if i == self.index else (90, 70, 60)
            pygame.draw.circle(surface, col, (SCREEN_WIDTH // 2 - 20 + i * 20, SCREEN_HEIGHT - 10), 5)
        ui.draw_text(surface, "SPACE: next", (16, SCREEN_HEIGHT - 24), ui.FONT_SMALL, (150, 130, 110))

        # skip button
        hovered = SKIP_RECT.collidepoint(mouse_pos)
        pygame.draw.rect(surface, (30, 14, 16), SKIP_RECT, border_radius=8)
        pygame.draw.rect(surface, ui.GOLD if hovered else ui.PANEL_EDGE, SKIP_RECT, 2, border_radius=8)
        ui.draw_text(surface, "SKIP [Press ESC or Click]", SKIP_RECT.center, ui.FONT_SMALL,
                     ui.WHITE if hovered else ui.CREAM, center=True)

        # fade in / out per slide
        fade = 0.0
        if self.t < FADE_MS:
            fade = 1 - self.t / FADE_MS
        elif self.t > SLIDE_MS - FADE_MS:
            fade = (self.t - (SLIDE_MS - FADE_MS)) / FADE_MS
        if fade > 0:
            veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            veil.set_alpha(int(255 * min(1.0, fade)))
            surface.blit(veil, (0, 0))
