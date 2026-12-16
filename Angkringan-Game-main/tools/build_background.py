"""
Dev tool: turns the painted scenes in assets/artwork/ into the level
backgrounds the game loads from assets/images/. Run manually after changing
the artwork or the boxes below:

    python tools/build_background.py

Needs Pillow, numpy and opencv-python (dev-only; the game itself still only
needs pygame-ce).

Level 1 is the market painting. It is a mock-up screenshot, so it has things
baked in that the game draws itself: name labels, Score/Map icons and a
Kuntilanak. Those are painted out, then the scene is scaled to the screen,
dimmed a little so the characters stand out, and shaded along the top edge so
the HUD text stays readable.

Level 2 is the forest painting with the angkringan cart from the market
painting set down in its clearing.

Level 3 is the alley painting, another mock-up with Score/Map icons to paint
out, with the same cart parked in the middle of the alley.

Level 4 is the gate painting, which already has the cart in it; only its
Score/Map icons are removed.

In all of them the characters walk along GROUND_Y (settings.py), in front of the
cart. The cart is also what each level is fought over: where it stands on the
screen is repeated in LEVELS (spawner.py), so keep the two in step.
"""
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART_DIR = os.path.join(ROOT, "assets", "artwork")
OUT_DIR = os.path.join(ROOT, "assets", "images")

SCREEN_W, SCREEN_H = 960, 540
HUD_SHADE = 0.45    # extra darkening at the very top, fading out over HUD_FADE px
HUD_FADE = 90

# ---------------- Level 1: market ----------------
MARKET_DIM = 0.88   # overall brightness of the scene

# All boxes are (left, top, right, bottom) in market_scene.jpg pixels.
# White lettering on plain ground or leaves: only the letters are painted out.
LABELS = [
    (158, 179, 273, 206),  # "GENDERUWO"
    (510, 369, 631, 398),  # "KUNTILANAK"
    (340, 479, 434, 526),  # "PENJUAL SATE"
    (15, 12, 88, 66),      # "Score 0"
]
# Things standing on plain ground: the whole box is painted out.
OBJECTS = [
    (38, 676, 106, 760),   # Score icon, bottom left
    (526, 392, 608, 524),  # Kuntilanak and her shadow
]
# Things on top of leaves, where painting out would leave a smudge: the box is
# covered with a same-sized piece of foliage whose top-left corner is given.
COVERS = [
    ((1316, 8, 1388, 96), (1236, 8)),       # Map icon, top right
    ((1310, 674, 1382, 732), (1238, 708)),  # Map icon, bottom right
    ((1320, 730, 1370, 760), (1250, 736)),  # its "Map" caption
]

# ---------------- Level 2: forest + cart ----------------
# The angkringan cart in market_scene.jpg: a rough outline around it, and
# points on the bare ground that shows through it (under the awning, behind
# the vendor, beside the roof); ground of the same colour joined to a point is
# cut away.
CART_OUTLINE = [
    (702, 330), (1062, 330), (1084, 378), (1084, 384), (1050, 388), (1050, 440), (1066, 440),
    (1066, 484), (1076, 490), (1076, 530), (1098, 530), (1098, 556), (1114, 558), (1114, 574),
    (1080, 576), (1054, 600), (1054, 620), (1048, 622), (1048, 645), (1036, 645), (1036, 680),
    (1016, 680), (1016, 648), (930, 648), (928, 675), (915, 694), (882, 700), (850, 694),
    (836, 675), (834, 648), (784, 648), (784, 708), (703, 708), (703, 614), (717, 600),
    (690, 578), (658, 576), (658, 558), (688, 548), (688, 520), (708, 520), (640, 414),
    (640, 404), (650, 402), (716, 388), (680, 384), (680, 376),
]
CART_GAPS = [(680, 450), (760, 470), (800, 470), (940, 462), (826, 440), (905, 440), (697, 356), (1067, 356)]
CART_GAP_TOLERANCE = 14
CART_BOX = (636, 326, 1118, 712)

# Where the cart stands in each scene, in screen pixels: scale = its size,
# center_x / bottom = where its wheels meet the ground, tint = pulls its warm
# market colours toward the scene's light, mist = colour and strength of ground
# mist drawn over its wheels (forest only).
FOREST_CART = dict(scale=0.66, center_x=600, bottom=486, tint=(0.82, 0.86, 0.98),
                   mist=((96, 108, 128), 70))
ALLEY_CART = dict(scale=0.62, center_x=420, bottom=486, tint=(0.80, 0.84, 0.92))

# ---------------- Level 3: alley + cart ----------------
# Boxes in alley_scene.webp pixels, painted out like OBJECTS above.
ALLEY_ICONS = [
    (28, 502, 78, 570),     # Score icon and caption, bottom left
    (974, 500, 1024, 570),  # Map icon and caption, bottom right
]


# ---------------- Level 4: gate ----------------
# In gate_scene.webp pixels. The Score icon sits on paving and is painted out;
# the Map icon sits on a bush and is covered with more of the bush, like COVERS.
GATE_ICONS = [(28, 502, 78, 570)]
GATE_COVERS = [((972, 500, 1022, 568), (902, 500))]


def paint_out(scene, boxes):
    mask = np.zeros(scene.shape[:2], np.uint8)
    for left, top, right, bottom in boxes:
        mask[top:bottom, left:right] = 1
    return cv2.inpaint(scene, mask, 5, cv2.INPAINT_TELEA)


def clean_market(scene):
    mask = np.zeros(scene.shape[:2], np.uint8)
    for left, top, right, bottom in LABELS:
        letters = (scene[top:bottom, left:right].min(axis=2) > 150).astype(np.uint8)
        # grow the mask over the letters' dark outline
        mask[top:bottom, left:right] = cv2.dilate(letters, np.ones((7, 7), np.uint8))
    for left, top, right, bottom in OBJECTS:
        mask[top:bottom, left:right] = 1
    return cover(cv2.inpaint(scene, mask, 5, cv2.INPAINT_TELEA), scene, COVERS)


def cover(clean, scene, covers):
    """Hide each box under the same-sized piece of scene at the given corner."""
    for (left, top, right, bottom), (src_left, src_top) in covers:
        patch = scene[src_top:src_top + bottom - top, src_left:src_left + right - left]
        whole_patch = np.full(patch.shape[:2], 255, np.uint8)
        center = ((left + right) // 2, (top + bottom) // 2)
        clean = cv2.seamlessClone(patch, clean, whole_patch, center, cv2.NORMAL_CLONE)
    return clean


def fit_to_screen(image):
    width = round(image.width * SCREEN_H / image.height)
    image = image.resize((width, SCREEN_H), Image.LANCZOS)
    left = (width - SCREEN_W) // 2
    return image.crop((left, 0, left + SCREEN_W, SCREEN_H))


def shade(image, dim=1.0):
    rows = np.arange(SCREEN_H)
    hud = 1 - HUD_SHADE * np.clip(1 - rows / HUD_FADE, 0, 1) ** 2
    pixels = np.asarray(image.convert("RGB")).astype(float) * dim * hud[:, None, None]
    return Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))


def cut_cart(scene):
    """RGBA cut-out of the angkringan cart from the market painting."""
    mask = np.zeros(scene.shape[:2], np.uint8)
    cv2.fillPoly(mask, [np.array(CART_OUTLINE, np.int32)], 255)
    bgr = np.ascontiguousarray(scene[..., ::-1])
    spread = (CART_GAP_TOLERANCE,) * 3
    for point in CART_GAPS:
        ground = np.zeros((scene.shape[0] + 2, scene.shape[1] + 2), np.uint8)
        cv2.floodFill(bgr.copy(), ground, point, 0, spread, spread,
                      cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
        mask[ground[1:-1, 1:-1] > 0] = 0
    mask = cv2.GaussianBlur(mask, (3, 3), 0)
    left, top, right, bottom = CART_BOX
    return Image.fromarray(np.dstack([scene, mask])[top:bottom, left:right], "RGBA")


def place_cart(background, cart, scale, center_x, bottom, tint, mist=None):
    cart = cart.resize((round(cart.width * scale), round(cart.height * scale)), Image.LANCZOS)
    pixels = np.asarray(cart).astype(float)
    pixels[..., :3] *= tint
    cart = Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8), "RGBA")
    left = center_x - cart.width // 2

    shadow = Image.new("L", background.size, 0)
    reach = cart.height // 10
    ImageDraw.Draw(shadow).ellipse(
        (left + 10, bottom - reach, left + cart.width - 10, bottom + reach // 2), fill=170)
    dark = Image.new("RGBA", background.size, (0, 0, 0, 0))
    dark.putalpha(shadow.filter(ImageFilter.GaussianBlur(reach // 3)))
    background.alpha_composite(dark)
    background.alpha_composite(cart, (left, bottom - cart.height))

    if mist:
        # thickest at the ground under the cart, thinning upward and sideways
        color, strength = mist
        rise = np.clip((np.arange(SCREEN_H) - (bottom - 46)) / 60, 0, 1)
        spread = np.clip(1 - abs(np.arange(SCREEN_W) - center_x) / (cart.width * 0.75), 0, 1)
        veil = np.zeros((SCREEN_H, SCREEN_W, 4), np.uint8)
        veil[..., :3] = color
        veil[..., 3] = (strength * rise[:, None] * spread[None, :]).astype(np.uint8)
        background.alpha_composite(Image.fromarray(veil, "RGBA"))
    return background


def save(image, name):
    path = os.path.join(OUT_DIR, f"{name}.png")
    image.save(path)
    print("Saved", path, image.size)


if __name__ == "__main__":
    market = np.asarray(Image.open(os.path.join(ART_DIR, "market_scene.jpg")).convert("RGB"))
    save(shade(fit_to_screen(Image.fromarray(clean_market(market))), MARKET_DIM), "background_level1")

    cart = cut_cart(market)
    forest = Image.open(os.path.join(ART_DIR, "forest_scene.webp")).convert("RGBA")
    save(shade(place_cart(fit_to_screen(forest), cart, **FOREST_CART)), "background_level2")

    alley = np.asarray(Image.open(os.path.join(ART_DIR, "alley_scene.webp")).convert("RGB"))
    alley = Image.fromarray(paint_out(alley, ALLEY_ICONS)).convert("RGBA")
    save(shade(place_cart(fit_to_screen(alley), cart, **ALLEY_CART)), "background_level3")

    gate = np.asarray(Image.open(os.path.join(ART_DIR, "gate_scene.webp")).convert("RGB"))
    gate = cover(paint_out(gate, GATE_ICONS), gate, GATE_COVERS)
    save(shade(fit_to_screen(Image.fromarray(gate))), "background_level4")
