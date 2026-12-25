"""
Dev tool: procedurally draws placeholder art in the game's target style
(RPG-style pixel art: chibi proportions, pastel palette, dark 1px outlines).

The real art now comes from assets/artwork (see tools/extract_sprites.py and
tools/build_background.py), so this only writes what you ask for, and what it
writes replaces the real art in assets/images:

    python tools/generate_sprites.py --background
    python tools/generate_sprites.py --placeholders

--placeholders writes 2-frame character sheets; remove the matching entries
from FRAME_COUNTS in sprites.py if you use it.

Each placeholder is drawn on a tiny canvas, given an automatic dark outline,
then scaled up with nearest-neighbor scaling to keep the blocky look. Every
sheet holds FRAME_COUNT frames side by side (idle, step). Players are drawn
facing right, enemies facing left; the game flips them when they turn around.
"""
import os
import sys

import pygame

pygame.init()

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "images")
os.makedirs(OUT_DIR, exist_ok=True)

SCALE = 3
FRAME_COUNT = 2

OUTLINE = (30, 26, 46, 255)
SKIN = (246, 210, 176, 255)
BLUSH = (240, 160, 160, 255)
LEGS = (59, 53, 80, 255)
WHITE = (244, 239, 230, 255)


def new_canvas(w, h):
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    surf.fill((0, 0, 0, 0))
    return surf


def rect(surf, color, x, y, w, h):
    pygame.draw.rect(surf, color, (x, y, w, h))


def shade(color, amount=50):
    return tuple(max(0, c - amount) for c in color[:3]) + (255,)


def tint(color, amount=40):
    return tuple(min(255, c + amount) for c in color[:3]) + (255,)


def add_outline(surf):
    """Paint OUTLINE on every transparent pixel that touches an opaque one."""
    w, h = surf.get_size()
    edge = []
    for y in range(h):
        for x in range(w):
            if surf.get_at((x, y)).a:
                continue
            for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if 0 <= nx < w and 0 <= ny < h and surf.get_at((nx, ny)).a:
                    edge.append((x, y))
                    break
    for pos in edge:
        surf.set_at(pos, OUTLINE)
    return surf


def save_sheet(name, frames):
    frames = [add_outline(f) for f in frames]
    fw, fh = frames[0].get_size()
    sheet = new_canvas(fw * len(frames), fh)
    for i, frame in enumerate(frames):
        sheet.blit(frame, (i * fw, 0))
    sheet = pygame.transform.scale(sheet, (sheet.get_width() * SCALE, fh * SCALE))
    path = os.path.join(OUT_DIR, f"{name}_spritesheet.png")
    pygame.image.save(sheet, path)
    print("Saved", path, "frame_size", (fw * SCALE, fh * SCALE))


# ---------------- PLAYERS (facing right) ----------------

PLAYERS = {
    # name: (outfit color, hair color)
    "audrey": ((230, 110, 60, 255), (122, 58, 28, 255)),
    "hyorie": ((90, 170, 230, 255), (34, 38, 58, 255)),
    "april": ((110, 210, 140, 255), (74, 50, 32, 255)),
    "richardo": ((210, 190, 90, 255), (58, 58, 58, 255)),
}


def draw_player(name, step):
    outfit, hair = PLAYERS[name]
    surf = new_canvas(16, 21)
    # legs (alternate on the step frame)
    if step:
        rect(surf, LEGS, 3, 15, 2, 4)
        rect(surf, LEGS, 9, 15, 2, 3)
    else:
        rect(surf, LEGS, 4, 15, 2, 4)
        rect(surf, LEGS, 8, 15, 2, 4)
    # body
    rect(surf, outfit, 3, 9, 8, 6)
    rect(surf, tint(outfit), 6, 9, 1, 5)
    rect(surf, shade(outfit), 3, 14, 8, 1)
    # big chibi head
    rect(surf, SKIN, 2, 2, 10, 7)
    rect(surf, hair, 2, 1, 10, 3)
    rect(surf, hair, 2, 4, 1, 3)
    rect(surf, hair, 11, 4, 1, 2)
    rect(surf, OUTLINE, 7, 5, 1, 2)
    rect(surf, OUTLINE, 9, 5, 1, 2)
    rect(surf, BLUSH, 6, 7, 1, 1)
    rect(surf, BLUSH, 10, 7, 1, 1)

    bob = 1 if step else 0
    if name == "audrey":  # red bandana + sate skewer
        rect(surf, (216, 70, 58, 255), 2, 3, 10, 1)
        rect(surf, (200, 144, 96, 255), 11, 11 - bob, 4, 1)
        rect(surf, (138, 74, 34, 255), 12, 10 - bob, 1, 1)
        rect(surf, (138, 74, 34, 255), 14, 10 - bob, 1, 1)
    elif name == "hyorie":  # cup of hot wedang
        rect(surf, WHITE, 11, 10, 3, 3)
        rect(surf, (200, 120, 60, 255), 11, 10, 3, 1)
        rect(surf, (255, 255, 255, 180), 12, 8 - bob, 1, 1)
    elif name == "april":  # headscarf + broom
        rect(surf, (230, 195, 90, 255), 2, 1, 10, 1)
        rect(surf, (184, 137, 74, 255), 12, 3, 1, 14)
        rect(surf, (230, 195, 90, 255), 11, 16, 3, 3)
    elif name == "richardo":  # blue cap + receipt
        rect(surf, (47, 95, 154, 255), 2, 0, 10, 2)
        rect(surf, (47, 95, 154, 255), 12, 1, 2, 1)
        rect(surf, (255, 251, 232, 255), 11, 11 - bob, 2, 3)
    return surf


# ---------------- ENEMIES (facing left) ----------------

def draw_pocong(step):
    surf = new_canvas(16, 22)
    oy = -1 if step else 0
    cloth = (236, 233, 226, 255)
    rect(surf, cloth, 6, 1 + oy, 4, 2)
    rect(surf, cloth, 3, 3 + oy, 10, 17)
    rect(surf, shade(cloth, 30), 10, 3 + oy, 3, 17)
    rect(surf, (58, 48, 48, 255), 4, 5 + oy, 6, 5)
    rect(surf, (255, 59, 59, 255), 5, 7 + oy, 1, 1)
    rect(surf, (255, 59, 59, 255), 8, 7 + oy, 1, 1)
    rect(surf, OUTLINE, 3, 12 + oy, 10, 1)
    return surf


def draw_kuntilanak(step):
    surf = new_canvas(16, 23)
    sway = 1 if step else 0
    rect(surf, (242, 238, 244, 255), 4, 8, 8, 13)
    rect(surf, (214, 207, 224, 255), 10, 8, 2, 13)
    rect(surf, (24, 18, 28, 255), 2, 1, 12, 9)
    rect(surf, (24, 18, 28, 255), 2 - sway, 10, 2, 9)
    rect(surf, (24, 18, 28, 255), 12, 10, 2, 9 - sway)
    rect(surf, (226, 219, 230, 255), 4, 3, 6, 6)
    rect(surf, (210, 30, 30, 255), 5, 5, 1, 2)
    rect(surf, (210, 30, 30, 255), 8, 5, 1, 2)
    rect(surf, (122, 32, 48, 255), 5, 8, 3, 1)
    rect(surf, (200, 70, 150, 255), 4, 19, 8, 2)
    return surf


def draw_genderuwo(step):
    surf = new_canvas(22, 27)
    oy = 1 if step else 0
    fur = (110, 70, 50, 255)
    rect(surf, shade(fur, 25), 1, 9 + oy, 2, 11)
    rect(surf, shade(fur, 25), 19, 9 - oy + 1, 2, 11)
    rect(surf, fur, 3, 2, 16, 23)
    for i in range(10):
        rect(surf, tint(fur, 30), 4 + (i * 5) % 14, 5 + (i * 7) % 18, 1, 2)
    rect(surf, (255, 80, 48, 255), 5, 6, 3, 2)
    rect(surf, (255, 80, 48, 255), 12, 6, 3, 2)
    rect(surf, (240, 224, 192, 255), 7, 12, 6, 1)
    return surf


def draw_nenek_gayung(step):
    surf = new_canvas(17, 22)
    dress = (150, 150, 180, 255)
    grey = (200, 200, 212, 255)
    rect(surf, grey, 7, 1, 4, 2)
    rect(surf, (228, 214, 196, 255), 5, 3, 8, 7)
    rect(surf, grey, 5, 3, 8, 2)
    rect(surf, OUTLINE, 6, 6, 1, 1)
    rect(surf, OUTLINE, 9, 6, 1, 1)
    rect(surf, dress, 4, 10, 10, 10)
    rect(surf, shade(dress, 40), 4, 15, 10, 1)
    water = (79, 160, 200, 255)
    rect(surf, water, 1, 12, 3, 3)
    rect(surf, water, 3, 11, 2, 1)
    if step:
        rect(surf, tint(water, 60), 1, 9, 1, 1)
    return surf


# ---------------- BACKGROUND (Level 1 night market) ----------------

BG_W, BG_H = 320, 180  # scaled by 3 -> 960x540
BG_GROUND = 164        # GROUND_Y (492) / 3
WARM = (255, 200, 120)


def add_glow(layer, x, y, radius, strength=60):
    """Stack translucent warm circles; the layer is blitted with BLEND_ADD."""
    for r in range(radius, 0, -2):
        a = int(strength * (1 - r / radius) ** 1.5) + 4
        pygame.draw.circle(layer, (WARM[0] * a // 255, WARM[1] * a // 255, WARM[2] * a // 255), (x, y), r)


def draw_cart(surf, glow, x, base, roof):
    wood, wood_dark, wood_light = (122, 82, 52), (74, 50, 34), (168, 118, 74)
    rect(surf, wood_dark, x - 22, base - 50, 2, 26)
    rect(surf, wood_dark, x + 20, base - 50, 2, 26)
    rect(surf, OUTLINE, x - 26, base - 56, 52, 8)
    rect(surf, roof, x - 25, base - 55, 50, 6)
    rect(surf, shade(roof, 40), x - 25, base - 50, 50, 1)
    for i in range(7):
        rect(surf, (255, 216, 144), x - 20 + i * 7, base - 48, 1, 1)
        add_glow(glow, x - 20 + i * 7, base - 47, 7, 40)
    rect(surf, OUTLINE, x - 25, base - 25, 50, 15)
    rect(surf, wood, x - 24, base - 24, 48, 13)
    rect(surf, wood_light, x - 24, base - 24, 48, 2)
    rect(surf, wood_dark, x - 24, base - 17, 48, 1)
    goods = [(200, 122, 58), (232, 224, 208), (106, 154, 80), (216, 160, 64), (160, 88, 42)]
    for i, c in enumerate(goods):
        rect(surf, OUTLINE, x - 20 + i * 9, base - 30, 6, 6)
        rect(surf, c, x - 19 + i * 9, base - 29, 4, 4)
    pygame.draw.circle(surf, OUTLINE, (x + 12, base - 6), 7)
    pygame.draw.circle(surf, (138, 96, 64), (x + 12, base - 6), 6)
    pygame.draw.circle(surf, (42, 28, 22), (x + 12, base - 6), 4)
    rect(surf, (138, 96, 64), x + 11, base - 11, 2, 10)
    add_glow(glow, x, base - 30, 30, 35)


def draw_background():
    surf = pygame.Surface((BG_W, BG_H))
    glow = pygame.Surface((BG_W, BG_H))
    glow.fill((0, 0, 0))
    surf.fill((18, 13, 16))
    rect(surf, (31, 22, 24), 0, 48, BG_W, BG_GROUND - 48)

    # banyan canopy across the top and down both sides
    leaves = [(22, 36, 26), (30, 50, 34), (40, 64, 48)]
    for i in range(90):
        pygame.draw.circle(surf, leaves[i % 3], ((i * 23) % 340 - 10, (i * 13) % 40 - 6), 10 + (i % 4) * 4)
    for i in range(30):
        side_x = (i * 7) % 30 if i < 15 else BG_W - (i * 7) % 30
        pygame.draw.circle(surf, leaves[i % 3], (side_x, 24 + (i % 15) * 5), 14)
    # trunks + hanging aerial roots
    for tx in (6, BG_W - 22):
        rect(surf, OUTLINE, tx - 1, 30, 18, BG_GROUND - 30)
        rect(surf, (58, 42, 32), tx, 30, 16, BG_GROUND - 30)
        rect(surf, (74, 54, 40), tx + 3, 30, 2, BG_GROUND - 30)
    for i in range(10):
        rect(surf, (51, 36, 26), 26 + i * 5, 28, 1, 20 + (i * 7) % 28)
        rect(surf, (51, 36, 26), BG_W - 28 - i * 5, 28, 1, 16 + (i * 5) % 32)

    # floor: dirt strip, then brick rows from the ground line down
    rect(surf, (58, 42, 32), 0, BG_GROUND - 12, BG_W, BG_H - BG_GROUND + 12)
    row = 0
    for y in range(BG_GROUND, BG_H, 8):
        offset = (row % 2) * 8
        for x in range(-16 + offset, BG_W, 16):
            rect(surf, (74, 52, 38) if row % 2 else (69, 48, 31), x + 1, y + 1, 14, 6)
        row += 1

    # wooden carts behind the fighting lane
    for x, roof in ((80, (138, 46, 42)), (160, (47, 70, 96)), (240, (106, 42, 58))):
        draw_cart(surf, glow, x, BG_GROUND - 12, roof)

    # string lights hung in a sag between the two trees
    prev = None
    for x in range(20, BG_W - 19):
        y = 52 + int(18 * (1 - ((x - 160) / 140) ** 2))
        if prev:
            pygame.draw.line(surf, (12, 8, 8), prev, (x, y))
        prev = (x, y)
    for x in range(28, BG_W - 20, 16):
        y = 53 + int(18 * (1 - ((x - 160) / 140) ** 2))
        rect(surf, (255, 216, 144), x, y, 2, 2)
        add_glow(glow, x + 1, y + 1, 12, 55)

    # clay pots and oil lamps (pelita) on the ground
    for x, y in ((4, BG_GROUND - 14), (16, BG_GROUND - 10), (BG_W - 14, BG_GROUND - 12)):
        rect(surf, OUTLINE, x - 1, y - 1, 12, 12)
        rect(surf, (140, 74, 48), x, y, 10, 10)
        rect(surf, (170, 98, 64), x + 2, y + 2, 2, 4)
    for x in (44, BG_W - 44):
        rect(surf, OUTLINE, x - 1, BG_GROUND - 7, 5, 6)
        rect(surf, (200, 144, 64), x, BG_GROUND - 6, 3, 4)
        rect(surf, (255, 176, 80), x + 1, BG_GROUND - 9, 1, 2)
        add_glow(glow, x + 1, BG_GROUND - 6, 22, 70)

    surf.blit(glow, (0, 0), special_flags=pygame.BLEND_ADD)
    surf = pygame.transform.scale(surf, (BG_W * 3, BG_H * 3))
    path = os.path.join(OUT_DIR, "background_level1.png")
    pygame.image.save(surf, path)
    print("Saved", path, surf.get_size())


if __name__ == "__main__":
    if "--background" in sys.argv:
        draw_background()
    if "--placeholders" in sys.argv:
        for name in PLAYERS:
            save_sheet(name, [draw_player(name, step) for step in (0, 1)])
        save_sheet("pocong", [draw_pocong(s) for s in (0, 1)])
        save_sheet("kuntilanak", [draw_kuntilanak(s) for s in (0, 1)])
        save_sheet("genderuwo", [draw_genderuwo(s) for s in (0, 1)])
        save_sheet("nenek_gayung", [draw_nenek_gayung(s) for s in (0, 1)])
