import os

import pygame

IMAGE_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
FRAME_COUNT = 2  # placeholder sheets from tools/generate_sprites.py
# sheets cut from assets/artwork; must match tools/extract_sprites.py
FRAME_COUNTS = {
    "audrey": 4,
    "hyorie": 5,
    "april": 4,
    "richardo": 5,
    "pocong": 5,
    "kuntilanak": 2,
    "genderuwo": 2,
    "nenek_gayung": 2,
    "audrey_attack": 3,
    "hyorie_attack": 3,
    "april_attack": 2,
    "richardo_attack": 2,
    "pocong_attack": 1,
    "kuntilanak_attack": 2,
    "genderuwo_attack": 2,
    "nenek_gayung_attack": 2,
    "audrey_skill": 3,
    "hyorie_skill": 3,
    "april_skill": 3,
    "richardo_skill": 2,
    "wedang_big": 1,
    "tikar_sakti": 1,
    "audrey_down": 2,
    "hyorie_down": 2,
    "april_down": 2,
    "richardo_down": 2,
    "wedang": 1,
    "tikar": 1,
}

_cache = {}


def load_frames(name):
    """Return (frames_facing_right, frames_facing_left) for a sprite sheet,
    or None if the PNG is missing so callers can fall back to a flat color."""
    if name in _cache:
        return _cache[name]
    path = os.path.join(IMAGE_DIR, f"{name}_spritesheet.png")
    result = None
    if os.path.exists(path):
        sheet = pygame.image.load(path).convert_alpha()
        count = FRAME_COUNTS.get(name, FRAME_COUNT)
        w = sheet.get_width() // count
        h = sheet.get_height()
        frames = [sheet.subsurface((i * w, 0, w, h)).copy() for i in range(count)]
        flipped = [pygame.transform.flip(f, True, False) for f in frames]
        result = (frames, flipped)
    _cache[name] = result
    return result


def red_flash(image):
    """Copy of a sprite tinted red, for the moment it takes a hit."""
    tinted = image.copy()
    tinted.fill((100, 0, 0), special_flags=pygame.BLEND_RGB_ADD)
    return tinted


def load_item_icon(key, size):
    """Icon of a shop item (assets/images/items/<key>.png) scaled to size x size px,
    or None if the PNG is missing so callers can fall back to text only."""
    cache_key = ("item", key, size)
    if cache_key not in _cache:
        path = os.path.join(IMAGE_DIR, "items", f"{key}.png")
        icon = None
        if os.path.exists(path):
            icon = pygame.transform.smoothscale(pygame.image.load(path).convert_alpha(), (size, size))
        _cache[cache_key] = icon
    return _cache[cache_key]


def load_background(name):
    """Return a full-screen background surface, or None if the PNG is missing."""
    key = ("bg", name)
    if key not in _cache:
        path = os.path.join(IMAGE_DIR, f"{name}.png")
        _cache[key] = pygame.image.load(path).convert() if os.path.exists(path) else None
    return _cache[key]
