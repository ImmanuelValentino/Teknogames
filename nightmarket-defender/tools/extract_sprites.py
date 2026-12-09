"""
Dev tool: cuts the hand-drawn character art in assets/artwork/ into the sprite
sheets the game loads from assets/images/. Run manually after changing the
artwork or the frame boxes below:

    python tools/extract_sprites.py

Needs Pillow and numpy (dev-only; the game itself still only needs pygame-ce).

The artwork is reference sheets, not clean sprite sheets, so every frame is
described by a rough box around one pose. The cutter drops the backdrop inside
that box, keeps the biggest blob that is left (the character), and scales it
to the on-screen height. Each output sheet holds its frames side by side, all
the same size; frame 0 is the idle pose. Players are saved facing right and
enemies facing left; the game flips them when they turn around.
If a sheet's frame count changes, update FRAME_COUNTS in sprites.py.
"""
import os

import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART_DIR = os.path.join(ROOT, "assets", "artwork")
OUT_DIR = os.path.join(ROOT, "assets", "images")

# name: source = file in assets/artwork
#       backdrop = "scene" (dark painted scene) or "grid" (navy grid cells)
#       height = on-screen height in px of the first frame, or
#       scale = fixed zoom (attack sheets and props reuse their walker's zoom,
#               which the script prints)
#       boxes = (left, top, right, bottom) around each pose, in source pixels
#       flip = mirror the art (enemy art is drawn facing right)
#       keep_lift = keep each pose's height above the box bottom (hops, bobs)
#       body = width of the walker's frames: poses are placed with their back
#              edge where the walker's is, reaching forward, on a frame wide
#              enough that the walker's body still sits in the middle
#       loose = also keep pieces that float apart from the character (attack
#               effects) if they are at least this fraction of its size
#       heads = per box, (which of AUDREY_HEADS, box around the drawn head,
#               point where that head met the neck) for the head swap
SHEETS = {
    # Player A, row 2 (walk), with a woman's head
    "audrey": dict(
        source="players.jpg", backdrop="scene", height=84,
        boxes=[(164, 110, 230, 200), (230, 110, 298, 200),
               (297, 110, 355, 200), (362, 110, 430, 200)],
        heads=[("up", (184, 120, 216, 152), (201, 153)), ("up", (250, 121, 282, 153), (266, 154)),
               ("up", (317, 122, 349, 154), (333, 155)), ("up", (385, 120, 416, 153), (401, 154))],
    ),
    # Player B, row 2 (walk)
    "hyorie": dict(
        source="players.jpg", backdrop="scene", height=84,
        boxes=[(754, 120, 806, 200), (822, 120, 874, 200), (893, 120, 943, 200),
               (965, 124, 1012, 200), (1030, 124, 1076, 200)],
    ),
    # Player D, row 2 (walk)
    "april": dict(
        source="players.jpg", backdrop="scene", height=84,
        boxes=[(758, 510, 816, 596), (832, 510, 889, 596),
               (902, 510, 955, 596), (971, 510, 1022, 596)],
    ),
    # Player C, row 2 (walk)
    "richardo": dict(
        source="players.jpg", backdrop="scene", height=84,
        boxes=[(166, 508, 213, 590), (217, 508, 263, 590), (271, 506, 318, 590),
               (325, 508, 377, 590), (381, 508, 428, 590)],
    ),
    # Player A, row 3 (Racik Sate Attack) without the last, flame-wide frame:
    # the flame reaches far past what the attack can actually hit
    "audrey_attack": dict(
        source="players.jpg", backdrop="scene", scale=1.12, body=53,
        boxes=[(172, 216, 248, 292), (262, 215, 358, 292), (368, 206, 478, 292)],
        heads=[("up", (197, 216, 225, 248), (215, 249)), ("up", (287, 212, 314, 244), (303, 245)),
               ("up", (401, 212, 429, 243), (417, 244))],
    ),
    # Player B, row 4 (Fire Wedang Shot), first three frames
    "hyorie_attack": dict(
        source="players.jpg", backdrop="scene", scale=1.151, body=43,
        boxes=[(930, 212, 990, 294), (1000, 212, 1076, 294), (1076, 212, 1162, 294)],
    ),
    # Player D, row 5 (Ayun Baki): basket ready, basket swung
    "april_attack": dict(
        source="players.jpg", backdrop="scene", scale=1.091, loose=0.2,
        boxes=[(1122, 592, 1182, 682), (1186, 578, 1306, 684)],
    ),

    # Player C, row 3 (Place Tikar Trap), first two frames
    "richardo_attack": dict(
        source="players.jpg", backdrop="scene", scale=1.077, body=42,
        boxes=[(208, 586, 256, 662), (272, 586, 364, 672)],
    ),
    # Second skills. A box listed twice holds that pose for two frames.
    # Player A, row 3: fan raised, then the last frame with its sweep of flame
    "audrey_skill": dict(
        source="players.jpg", backdrop="scene", scale=1.12, body=53,
        boxes=[(368, 206, 478, 292), (498, 172, 690, 294), (498, 172, 690, 294)],
        heads=[("up", (401, 212, 429, 243), (417, 244)), ("up", (540, 214, 569, 246), (557, 247)),
               ("up", (540, 214, 569, 246), (557, 247))],
    ),
    # Player B, row 4: the toss, then the last frame with its long stream
    "hyorie_skill": dict(
        source="players.jpg", backdrop="scene", scale=1.151, body=43,
        boxes=[(1000, 212, 1076, 294), (1166, 212, 1296, 294), (1166, 212, 1296, 294)],
    ),
    # Player D, row 4 (Semburan Sambal Terasi): jar ready, then the spray
    "april_skill": dict(
        source="players.jpg", backdrop="scene", scale=1.091, body=46, loose=0.2,
        boxes=[(1090, 464, 1152, 538), (1152, 466, 1280, 538), (1152, 466, 1280, 538)],
    ),
    # Player C, row 3 (Place Tikar Trap): squat, then the mat in his hands
    "richardo_skill": dict(
        source="players.jpg", backdrop="scene", scale=1.077, body=42,
        boxes=[(208, 586, 256, 662), (362, 586, 454, 672)],
    ),
    # Player B, row 5 (Wedang Projectile), first, bigger streak: Hyorie's skill shot
    "wedang_big": dict(
        source="players.jpg", backdrop="scene", scale=1.0,
        boxes=[(922, 312, 992, 356)],
    ),
    # Player C, Tikar Trap Sprites, third (glowing) mat: Richardo's skill trap
    "tikar_sakti": dict(
        source="players.jpg", backdrop="scene", scale=0.9,
        boxes=[(612, 602, 688, 639)],
    ),
    # Damaged, knocked out (frame 0, frame 1) for Players A, B, D and C
    "audrey_down": dict(
        source="players.jpg", backdrop="scene", scale=1.12,
        boxes=[(496, 297, 548, 357), (583, 322, 668, 358)],
        heads=[("up", (514, 298, 546, 332), (533, 332)), ("lying", (637, 324, 668, 358), (632, 343))],
    ),
    "hyorie_down": dict(
        source="players.jpg", backdrop="scene", scale=1.151,
        boxes=[(1116, 300, 1176, 358), (1210, 323, 1293, 358)],
    ),
    "april_down": dict(
        source="players.jpg", backdrop="scene", scale=1.091,
        boxes=[(831, 680, 915, 735), (989, 695, 1073, 735)],
    ),
    "richardo_down": dict(
        source="players.jpg", backdrop="scene", scale=1.077,
        boxes=[(511, 658, 566, 735), (604, 694, 684, 734)],
    ),
    # Player B, row 5 (Wedang Projectile), second streak
    "wedang": dict(
        source="players.jpg", backdrop="scene", scale=0.7,
        boxes=[(1004, 314, 1074, 350)],
    ),
    # Player C, Tikar Trap Sprites, first mat
    "tikar": dict(
        source="players.jpg", backdrop="scene", scale=0.9,
        boxes=[(468, 602, 545, 639)],
    ),
    # Hopping animation, frames 1-5
    "pocong": dict(
        source="pocong.jpg", backdrop="grid", height=84, flip=True, keep_lift=True,
        boxes=[(64, 78, 258, 278), (344, 78, 546, 278), (604, 78, 794, 278),
               (862, 78, 1052, 278), (1117, 78, 1319, 278)],
    ),
    # Rising swoop, twice: the second box is 6px shorter so the pose bobs.
    # (The small view-direction cells lose her black hair to the backdrop.)
    "kuntilanak": dict(
        source="kuntilanak.jpg", backdrop="grid", height=92, flip=True, keep_lift=True,
        boxes=[(816, 78, 984, 278), (816, 78, 984, 272)],
    ),
    # Boss Buto Ijo, frames 1-2 (stands in for the Genderuwo, the final boss:
    # nearly twice the height of a player)
    "genderuwo": dict(
        source="buto_ijo.jpg", backdrop="grid", height=156, flip=True,
        boxes=[(64, 78, 228, 278), (252, 78, 416, 278)],
    ),
    # Boss Nenek Gayung, frames 1-2
    "nenek_gayung": dict(
        source="nenek_gayung.jpg", backdrop="grid", height=88, flip=True,
        boxes=[(64, 78, 228, 278), (252, 78, 416, 278)],
    ),
    # The "attack frame" cells are close-ups cut off at the waist, so the
    # enemies attack with full-body poses from their top rows instead. Only
    # the Pocong's close-up shows nearly all of it; it reads as a crouch.
    # (Its puff of smoke is the same navy as the backdrop and is lost.)
    "pocong_attack": dict(
        source="pocong.jpg", backdrop="grid", scale=0.6, flip=True,
        boxes=[(1170, 361, 1296, 486)],
    ),
    # Diving swoop, low flight. The first box stops right under the pose so
    # that the low flight, measured against it, stays at chest height.
    "kuntilanak_attack": dict(
        source="kuntilanak.jpg", backdrop="grid", scale=0.601, flip=True, keep_lift=True,
        boxes=[(440, 78, 604, 240), (628, 78, 792, 278)],
    ),
    # Diving smash, landing. (The rising smash's ring of dust walls in a patch
    # of the grid, which would come along.)
    "genderuwo_attack": dict(
        source="buto_ijo.jpg", backdrop="grid", scale=0.866, flip=True, keep_lift=True,
        boxes=[(440, 78, 604, 278), (1002, 78, 1170, 278)],
    ),
    # Diving smash, landing
    "nenek_gayung_attack": dict(
        source="nenek_gayung.jpg", backdrop="grid", scale=0.492, flip=True, keep_lift=True,
        boxes=[(440, 78, 604, 278), (1002, 78, 1170, 278)],
    ),
}


# Audrey shares Player A's body (the sate-fan fighter, drawn as a man) but is a
# woman, so every Audrey frame gets a head of Player D's instead.
# frame = box around the Player D pose, keep = the part of it holding the head,
# chin = the point where the head meets the neck.
AUDREY_HEADS = {
    "up": dict(frame=(758, 510, 816, 596), keep=(758, 510, 816, 549), chin=(790, 548)),  # walk frame 1
    "lying": dict(frame=(989, 695, 1073, 735), keep=(1043, 695, 1073, 735), chin=(1043, 720)),  # KO
}
# tint for her hair, to set her apart from April, who has the same face
AUDREY_HAIR = (1.35, 0.95, 0.6)
HEAD_ROOM = 12

# scene backdrop: how far below / above the local backdrop tone a pixel must be
# to count as outline / as paint
SCENE_DARK = 9
SCENE_BRIGHT = 50
# ... and how close to it, over how many joined pixels, to count as a gap
SCENE_SAME = 6
SCENE_POCKET = 60


def shifted(mask, dy, dx):
    """Copy of mask moved by (dy, dx), padded with False."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    out[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = \
        mask[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
    return out


def dilate(mask, radius=1):
    for _ in range(radius):
        grown = mask.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                grown |= shifted(mask, dy, dx)
        mask = grown
    return mask


def trim_spurs(mask):
    """Drop slivers thinner than 3px (stray lines poking out of the outline)."""
    padded = np.pad(mask, 1)
    return dilate(~dilate(~padded))[1:-1, 1:-1] & mask


def flood(open_cells, seeds):
    """Every open cell reachable from the seed cells (4-connected)."""
    h, w = open_cells.shape
    reached = np.zeros_like(open_cells)
    stack = [(y, x) for y, x in seeds if open_cells[y, x]]
    for y, x in stack:
        reached[y, x] = True
    while stack:
        y, x = stack.pop()
        for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= ny < h and 0 <= nx < w and open_cells[ny, nx] and not reached[ny, nx]:
                reached[ny, nx] = True
                stack.append((ny, nx))
    return reached


def fill_holes(mask):
    padded = np.pad(~mask, 1, constant_values=True)
    outside = flood(padded, [(0, 0)])
    return ~outside[1:-1, 1:-1]


def blobs(mask):
    """Each separate patch of the mask, biggest first."""
    found = []
    todo = mask.copy()
    while todo.any():
        y, x = np.argwhere(todo)[0]
        found.append(flood(todo, [(y, x)]))
        todo &= ~found[-1]
    return sorted(found, key=lambda blob: blob.sum(), reverse=True)


def main_blobs(mask, loose):
    """The biggest blob; if loose, also any blob at least that fraction of it."""
    biggest, *rest = blobs(mask)
    kept = biggest.copy()
    for blob in rest:
        if loose and blob.sum() >= loose * biggest.sum():
            kept |= blob
    return kept


def character_mask(pixels, backdrop, loose=0):
    """True where the box shows the character rather than the backdrop."""
    rgb = pixels.astype(int)
    r, b = rgb[..., 0], rgb[..., 2]
    brightest = rgb.max(axis=2)
    untouched = np.zeros(brightest.shape, bool)
    if backdrop == "grid":
        # the backdrop and its grid lines are navy; the art is neutral or warm
        solid = (b - r < 8) | (brightest > 170)
    else:
        # the scene is an even dark tone here with a few faint smudges of
        # light; the art has a near-black outline and clearly brighter colours
        edge = np.concatenate([brightest[0], brightest[-1], brightest[:, 0], brightest[:, -1]])
        tone = np.median(edge)
        solid = (brightest < tone - SCENE_DARK) | (brightest > tone + SCENE_BRIGHT)
        untouched = abs(brightest - tone) <= SCENE_SAME
    # whatever the backdrop can't reach from the box edge without squeezing
    # through a gap in the solid pixels belongs to the character
    walls = np.pad(dilate(solid), 1)
    outside = flood(~walls, [(0, 0)])
    mask = ~dilate(outside)[1:-1, 1:-1]
    mask = fill_holes(main_blobs(trim_spurs(mask), loose))
    # a big patch of plain backdrop walled in by the art (between an arm and a
    # fan, say) is a gap, not part of the character
    for pocket in blobs(mask & untouched):
        if pocket.sum() >= SCENE_POCKET:
            mask &= ~pocket
    return mask


def cut_head(image, frame, keep, chin):
    """(pixels, mask, chin point) of the head inside keep, hair recoloured."""
    pixels = np.asarray(image.crop(frame))
    mask = character_mask(pixels, "scene")
    rows = slice(keep[1] - frame[1], keep[3] - frame[1])
    cols = slice(keep[0] - frame[0], keep[2] - frame[0])
    rgb = pixels[rows, cols].astype(float)
    grey = (rgb.max(axis=2) - rgb.min(axis=2) < 30) & (rgb.max(axis=2) < 130)
    rgb[grey] = np.clip(rgb[grey] * AUDREY_HAIR, 0, 255)
    return rgb.astype(np.uint8), mask[rows, cols], (chin[0] - keep[0], chin[1] - keep[1])


def swap_head(pixels, mask, box, head, old_box, chin):
    """Rub the drawn head out of a pose and put head on its neck instead."""
    left, top = box[0], box[1]
    mask[old_box[1] - top:old_box[3] - top, old_box[0] - left:old_box[2] - left] = False
    head_pixels, head_mask, head_chin = head
    y = chin[1] - top - head_chin[1]
    x = chin[0] - left - head_chin[0]
    h, w = head_mask.shape
    # the head cut-out has empty margins that may hang over the pose's box
    rows = slice(max(y, 0), min(y + h, mask.shape[0]))
    cols = slice(max(x, 0), min(x + w, mask.shape[1]))
    part = (slice(rows.start - y, rows.stop - y), slice(cols.start - x, cols.stop - x))
    pixels[rows, cols][head_mask[part]] = head_pixels[part][head_mask[part]]
    mask[rows, cols] |= head_mask[part]
    return main_blobs(mask, loose=0)


def cut_pose(image, box, backdrop, loose=0, heads=None, head_spot=None):
    """Return (RGBA crop trimmed to the character, gap below it in the box)."""
    pixels = np.array(image.crop(box))
    mask = character_mask(pixels, backdrop, loose)
    if head_spot:
        which, old_box, chin = head_spot
        # room for the new head's hair to stick out above and behind the box
        pixels = np.pad(pixels, ((HEAD_ROOM, 0), (HEAD_ROOM, 0), (0, 0)))
        mask = np.pad(mask, ((HEAD_ROOM, 0), (HEAD_ROOM, 0)))
        box = (box[0] - HEAD_ROOM, box[1] - HEAD_ROOM, box[2], box[3])
        mask = swap_head(pixels, mask, box, heads[which], old_box, chin)
    ys, xs = np.nonzero(mask)
    top, bottom, left, right = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([pixels, mask.astype(np.uint8) * 255])[top:bottom, left:right]
    return Image.fromarray(rgba, "RGBA"), mask.shape[0] - bottom


def resize(pose, scale):
    size = (max(1, round(pose.width * scale)), max(1, round(pose.height * scale)))
    # premultiplied alpha keeps the backdrop colour from bleeding into edges
    scaled = pose.convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")
    alpha = scaled.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    scaled.putalpha(alpha)
    return scaled


def build_sheet(name, source, backdrop, boxes, height=None, scale=None, flip=False,
                keep_lift=False, body=None, loose=0, heads=None):
    image = Image.open(os.path.join(ART_DIR, source)).convert("RGB")
    cut_heads = {which: cut_head(image, **spec) for which, spec in AUDREY_HEADS.items()} if heads else {}
    spots = heads or [None] * len(boxes)
    poses = [cut_pose(image, box, backdrop, loose, cut_heads, spot) for box, spot in zip(boxes, spots)]
    scale = scale or height / poses[0][0].height
    floor = min(gap for _, gap in poses)
    frames = []
    for pose, gap in poses:
        lift = round((gap - floor) * scale) if keep_lift else 0
        frames.append((resize(pose, scale), lift))

    reach = max(f.width for f, _ in frames)
    fw = 2 * reach - body if body else reach
    fh = max(f.height + lift for f, lift in frames)
    sheet = Image.new("RGBA", (fw * len(frames), fh), (0, 0, 0, 0))
    for i, (frame, lift) in enumerate(frames):
        if flip:
            frame = frame.transpose(Image.FLIP_LEFT_RIGHT)
        indent = reach - body if body else (fw - frame.width) // 2
        if flip:
            indent = fw - indent - frame.width
        sheet.paste(frame, (i * fw + indent, fh - lift - frame.height))
    path = os.path.join(OUT_DIR, f"{name}_spritesheet.png")
    sheet.save(path)
    print("Saved", path, "frames", len(frames), "frame_size", (fw, fh), "scale", round(scale, 3))


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    for sheet_name, spec in SHEETS.items():
        build_sheet(sheet_name, **spec)
