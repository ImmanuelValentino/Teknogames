import math

import pygame

from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, DARK_BG, GOLD, GRAY,
    GREEN, RED,
)
from sprites import load_background, load_frames, load_item_icon

pygame.font.init()
FONT_TITLE = pygame.font.SysFont("consolas", 52, bold=True)
FONT_BIG = pygame.font.SysFont("consolas", 40, bold=True)
FONT_MED = pygame.font.SysFont("consolas", 26, bold=True)
FONT_SMALL = pygame.font.SysFont("consolas", 18)

# Night market palette: lantern light on dark wood and tent cloth
CREAM = (244, 233, 208)
AMBER = (255, 190, 90)
SHADOW = (12, 8, 10)
MAROON = (122, 40, 36)
MAROON_LIT = (166, 60, 46)
MOSS = (58, 92, 52)
WOOD = (58, 40, 32)
WOOD_LIT = (92, 64, 50)
PANEL = (24, 16, 18, 220)
PANEL_EDGE = (196, 140, 70)

HEROES = ["audrey", "hyorie", "april", "richardo"]
GHOSTS = ["pocong", "kuntilanak", "genderuwo", "nenek_gayung"]

_cache = {}


class Button:
    def __init__(self, rect, label, font=FONT_MED, color=MAROON, hover_color=MAROON_LIT, enabled=True):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.font = font
        self.color = color
        self.hover_color = hover_color
        self.enabled = enabled  # a disabled button does not react to the mouse

    def draw(self, surface, mouse_pos, text_color=CREAM):
        hovered = self.enabled and self.rect.collidepoint(mouse_pos)
        # a hovered button lifts off its shadow
        face = self.rect.move(0, -2) if hovered else self.rect
        pygame.draw.rect(surface, SHADOW, self.rect.move(0, 4), border_radius=8)
        pygame.draw.rect(surface, self.hover_color if hovered else self.color, face, border_radius=8)
        pygame.draw.rect(surface, GOLD if hovered else PANEL_EDGE, face, 2, border_radius=8)
        draw_text(surface, self.label, face.center, self.font, WHITE if hovered else text_color, center=True)

    def is_clicked(self, mouse_pos, mouse_click):
        return mouse_click and self.rect.collidepoint(mouse_pos)


def draw_text(surface, text, pos, font=FONT_MED, color=WHITE, center=False):
    surf = font.render(text, True, color)
    rect = surf.get_rect(center=pos) if center else surf.get_rect(topleft=pos)
    surface.blit(font.render(text, True, SHADOW), rect.move(1, 2))
    surface.blit(surf, rect)


def draw_title(surface, text, y, font=FONT_BIG, color=GOLD):
    """Centered heading with a dark outline so it reads on the painted backdrop."""
    outline = font.render(text, True, SHADOW)
    rect = outline.get_rect(center=(SCREEN_WIDTH // 2, y))
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (-2, -2), (2, -2), (-2, 2), (2, 2), (0, 5)):
        surface.blit(outline, rect.move(dx, dy))
    surface.blit(font.render(text, True, color), rect)


def fill_bg(surface, color=DARK_BG):
    """Menu backdrop: the market scene, out of focus and dimmed, under a string of lights."""
    if "backdrop" not in _cache:
        scene = load_background("background_level1")
        if scene:
            size = scene.get_size()
            soft = pygame.transform.smoothscale(scene, (size[0] // 5, size[1] // 5))
            soft = pygame.transform.smoothscale(soft, size)
            dim = pygame.Surface(size, pygame.SRCALPHA)
            dim.fill((14, 8, 14, 150))
            soft.blit(dim, (0, 0))
        _cache["backdrop"] = scene and soft
    if _cache["backdrop"]:
        surface.blit(_cache["backdrop"], (0, 0))
    else:
        surface.fill(color)
    draw_lights(surface)


def draw_lights(surface):
    """A sagging string of lantern bulbs across the top, gently twinkling."""
    if "glows" not in _cache:
        glows = []
        for strength in (0.55, 0.75, 1.0):
            glow = pygame.Surface((44, 44))
            for radius in range(22, 0, -2):
                level = strength * (1 - radius / 22) ** 2
                pygame.draw.circle(glow, (int(255 * level), int(170 * level), int(70 * level)), (22, 22), radius)
            glows.append(glow)
        _cache["glows"] = glows

    def wire_y(x):
        return 14 + 26 * (1 - ((x - SCREEN_WIDTH / 2) / (SCREEN_WIDTH / 2)) ** 2)

    points = [(x, wire_y(x)) for x in range(0, SCREEN_WIDTH + 1, 16)]
    pygame.draw.lines(surface, SHADOW, False, points, 2)
    now = pygame.time.get_ticks()
    for i, x in enumerate(range(24, SCREEN_WIDTH, 48)):
        y = int(wire_y(x)) + 5
        twinkle = math.sin(now / 420 + i * 1.7)
        glow = _cache["glows"][0 if twinkle < -0.4 else 1 if twinkle < 0.5 else 2]
        surface.blit(glow, (x - 22, y - 22), special_flags=pygame.BLEND_RGB_ADD)
        pygame.draw.circle(surface, (255, 236, 180), (x, y), 3)


def draw_panel(surface, rect):
    rect = pygame.Rect(rect)
    panel = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(panel, PANEL, panel.get_rect(), border_radius=12)
    surface.blit(panel, rect)
    pygame.draw.rect(surface, PANEL_EDGE, rect, 2, border_radius=12)


def draw_walkers(surface, names, xs, ground, scale=1.0, walking=True):
    """Characters strolling in place: heroes face right, ghosts face left."""
    now = pygame.time.get_ticks()
    for i, (name, x) in enumerate(zip(names, xs)):
        frames = load_frames(name)
        if not frames:
            continue
        cycle = frames[0]
        index = (now // 170 + i) % len(cycle) if walking else 0
        image = scaled_frame(name, index, scale)
        shadow = pygame.Surface((int(image.get_width() * 0.9), 12), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (0, 0, 0, 120), shadow.get_rect())
        surface.blit(shadow, shadow.get_rect(center=(x, ground)))
        surface.blit(image, image.get_rect(midbottom=(x, ground)))


def scaled_frame(name, index, scale):
    key = (name, index, scale)
    if key not in _cache:
        image = load_frames(name)[0][index]
        if scale != 1.0:
            size = (round(image.get_width() * scale), round(image.get_height() * scale))
            image = pygame.transform.scale(image, size)
        _cache[key] = image
    return _cache[key]


def draw_standoff(surface):
    """Heroes on the left, ghosts on the right, along the bottom of a menu."""
    draw_walkers(surface, HEROES, (50, 112, 174, 236), SCREEN_HEIGHT - 28)
    draw_walkers(surface, GHOSTS, (690, 755, 842, 930), SCREEN_HEIGHT - 28)


def draw_coin(surface, center):
    pygame.draw.circle(surface, (150, 100, 20), center, 9)
    pygame.draw.circle(surface, GOLD, center, 7)
    pygame.draw.circle(surface, (255, 240, 170), (center[0] - 2, center[1] - 2), 2)


# ---------- LOGIN ----------
LOGIN_RECTS = {
    "tab_login": pygame.Rect(292, 198, 186, 34),
    "tab_register": pygame.Rect(482, 198, 186, 34),
    "username": pygame.Rect(300, 262, 360, 40),
    "password": pygame.Rect(300, 330, 360, 40),
    "submit": pygame.Rect(SCREEN_WIDTH // 2 - 90, 384, 180, 44),
}
USERNAME_MAX, PASSWORD_MAX = 16, 64


def _draw_field(surface, rect, text, active, enabled=True, placeholder=""):
    pygame.draw.rect(surface, WOOD if enabled else (36, 28, 26), rect, border_radius=6)
    pygame.draw.rect(surface, AMBER if active else (PANEL_EDGE if enabled else GRAY), rect, 2, border_radius=6)
    if not enabled or (not text and not active and placeholder):
        draw_text(surface, placeholder, (rect.x + 12, rect.y + 11), FONT_SMALL, GRAY)
        return
    char_w = FONT_MED.size("*")[0]
    fit = (rect.width - 36) // char_w
    shown = text[-fit:]  # long input scrolls: the tail stays visible
    cursor = "|" if active and (pygame.time.get_ticks() // 450) % 2 == 0 else ""
    draw_text(surface, shown + cursor, (rect.x + 12, rect.y + 7), FONT_MED, WHITE)


def draw_login(surface, form, mouse_pos):
    """form: dict with username, password, field ("username"/"password"), mode ("login"/"register"),
    error (str) and password_required (False when no backend checks passwords)."""
    fill_bg(surface)
    draw_title(surface, "NIGHT MARKET DEFENDER", 118, FONT_TITLE)
    draw_text(surface, "Jaga angkringan dari serbuan hantu malam", (SCREEN_WIDTH // 2, 166), FONT_SMALL, CREAM, center=True)

    draw_panel(surface, (280, 186, 400, 270))
    register = form["mode"] == "register"
    required = form["password_required"]
    for key, label, active in (("tab_login", "MASUK", not register), ("tab_register", "DAFTAR", register)):
        rect = LOGIN_RECTS[key]
        hovered = required and rect.collidepoint(mouse_pos)
        pygame.draw.rect(surface, MAROON_LIT if active else (WOOD_LIT if hovered else WOOD), rect, border_radius=6)
        pygame.draw.rect(surface, GOLD if active else PANEL_EDGE, rect, 2, border_radius=6)
        draw_text(surface, label, rect.center, FONT_SMALL, WHITE if active else CREAM, center=True)

    draw_text(surface, "Username", (LOGIN_RECTS["username"].x, 242), FONT_SMALL, AMBER)
    _draw_field(surface, LOGIN_RECTS["username"], form["username"], form["field"] == "username")
    draw_text(surface, "Password", (LOGIN_RECTS["password"].x, 310), FONT_SMALL, AMBER if required else GRAY)
    _draw_field(surface, LOGIN_RECTS["password"], "*" * len(form["password"]), form["field"] == "password",
                enabled=required, placeholder="" if required else "tidak dipakai (server nonaktif)")

    busy = form.get("busy", False)
    submit = Button(LOGIN_RECTS["submit"], "..." if busy else "DAFTAR" if register else "MASUK",
                    enabled=not busy)
    submit.draw(surface, mouse_pos)
    if busy:
        dots = "." * (1 + (pygame.time.get_ticks() // 350) % 3)
        draw_text(surface, "Menghubungi server" + dots, (SCREEN_WIDTH // 2, 442), FONT_SMALL, AMBER, center=True)
    elif form["error"]:
        draw_text(surface, form["error"], (SCREEN_WIDTH // 2, 442), FONT_SMALL, (240, 110, 100), center=True)
    elif register and required:
        draw_text(surface, "Password 6-64 karakter", (SCREEN_WIDTH // 2, 442), FONT_SMALL, GRAY, center=True)
    draw_text(surface, "Tab: pindah kolom   Enter: kirim", (SCREEN_WIDTH // 2, 474), FONT_SMALL, GRAY, center=True)
    # the password goes to this address, so show where that is
    draw_text(surface, form["server"], (SCREEN_WIDTH // 2, 498), FONT_SMALL, (110, 100, 100), center=True)
    draw_standoff(surface)


# ---------- MAIN MENU ----------
def draw_main_menu(surface, username, mouse_pos, offline=False):
    fill_bg(surface)
    draw_title(surface, "NIGHT MARKET DEFENDER", 100, FONT_TITLE)
    draw_text(surface, f"Halo, {username}!", (SCREEN_WIDTH // 2, 140), FONT_MED, CREAM, center=True)
    if offline:
        draw_text(surface, "Mode offline: progres hanya tersimpan di komputer ini", (SCREEN_WIDTH // 2, 166),
                  FONT_SMALL, AMBER, center=True)

    buttons = {}
    labels = [("play", "PLAY"), ("leaderboard", "LEADERBOARD"), ("how_to_play", "PERATURAN"),
              ("credits", "CREDITS"), ("logout", "LOGOUT")]
    start_y = 184
    for i, (key, label) in enumerate(labels):
        rect = (SCREEN_WIDTH // 2 - 120, start_y + i * 56, 240, 46)
        btn = Button(rect, label) if key != "logout" else Button(rect, label, color=WOOD, hover_color=WOOD_LIT)
        btn.draw(surface, mouse_pos)
        buttons[key] = btn
    draw_standoff(surface)
    return buttons


# ---------- HOW TO PLAY ----------
def draw_guide_panel(surface):
    """The rules text, shared by the main-menu screen and the in-game pause guide."""
    lines = [
        "Tujuan: Lindungi gerobak angkringan dari serangan hantu selama beberapa wave.",
        "",
        "Kontrol:",
        "  A / D atau Panah Kiri/Kanan  : gerak kiri-kanan",
        "  SPASI                       : serang (sesuai skill karakter)",
        "  E                           : musnahkan semua hantu (bos hanya terluka)",
        "  ESC / P                     : jeda (lanjut / keluar)",
        "  B                           : buka toko upgrade (saat waktu senggang)",
        "Menang: Habiskan semua wave hantu di level ini.",
        "Kalah : HP kamu atau HP gerobak habis.",
        "",
        "Hantu datang dari kiri dan kanan. Yang bertanda gerobak mengincar gerobak.",
        "Tiap serangan yang kena menjatuhkan koin. Menang level = pilih 1 bonus.",
    ]
    draw_panel(surface, (60, 106, 840, 346))
    y = 124
    for line in lines:
        # "Label: text" lines get their label in gold, key lines their key in amber
        label, colon, rest = line.partition(":")
        if colon:
            label_color = AMBER if line.startswith(" ") else GOLD
            draw_text(surface, label + colon, (86, y), FONT_SMALL, label_color)
            draw_text(surface, rest, (86 + FONT_SMALL.size(label + colon)[0], y), FONT_SMALL, CREAM)
        else:
            draw_text(surface, line, (86, y), FONT_SMALL, CREAM)
        y += 25


def draw_how_to_play(surface, mouse_pos):
    fill_bg(surface)
    draw_title(surface, "PERATURAN", 70)
    draw_guide_panel(surface)

    back_btn = Button((SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT - 70, 160, 46), "KEMBALI")
    back_btn.draw(surface, mouse_pos)
    return {"back": back_btn}


# ---------- LEADERBOARD ----------
def draw_leaderboard(surface, rows, username, mouse_pos, loading=False):
    """rows: daftar {rank, username, high_score} dari backend, atau None bila server tak terjangkau.
    loading: the request is still in flight."""
    fill_bg(surface)
    draw_title(surface, "LEADERBOARD", 70)
    draw_panel(surface, (230, 106, 500, 346))

    if loading:
        dots = "." * (1 + (pygame.time.get_ticks() // 350) % 3)
        draw_text(surface, "Memuat" + dots, (SCREEN_WIDTH // 2, 270), FONT_MED, CREAM, center=True)
    elif rows is None:
        draw_text(surface, "Server tidak terjangkau", (SCREEN_WIDTH // 2, 250), FONT_MED, CREAM, center=True)
        draw_text(surface, "Jalankan: python backend/server.py", (SCREEN_WIDTH // 2, 290), FONT_SMALL, GRAY, center=True)
    elif not rows:
        draw_text(surface, "Belum ada skor. Jadilah yang pertama!", (SCREEN_WIDTH // 2, 270), FONT_MED, CREAM, center=True)
    else:
        draw_text(surface, "#", (258, 120), FONT_SMALL, AMBER)
        draw_text(surface, "PEMAIN", (318, 120), FONT_SMALL, AMBER)
        right = 690  # tepi kanan kolom skor
        draw_text(surface, "SKOR", (right - FONT_SMALL.size("SKOR")[0], 120), FONT_SMALL, AMBER)
        y = 148
        for row in rows[:10]:
            mine = row["username"] == username
            if mine:
                pygame.draw.rect(surface, WOOD_LIT, (240, y - 3, 480, 26), border_radius=5)
            color = GOLD if row["rank"] == 1 else WHITE if mine else CREAM
            draw_text(surface, str(row["rank"]), (258, y), FONT_SMALL, color)
            draw_text(surface, row["username"], (318, y), FONT_SMALL, color)
            score = str(row["high_score"])
            draw_text(surface, score, (right - FONT_SMALL.size(score)[0], y), FONT_SMALL, color)
            y += 29

    back_btn = Button((SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT - 70, 160, 46), "KEMBALI")
    back_btn.draw(surface, mouse_pos)
    return {"back": back_btn}


# ---------- CREDITS ----------
def draw_credits(surface, mouse_pos):
    fill_bg(surface)
    draw_title(surface, "CREDITS", 70)
    draw_panel(surface, (290, 106, 380, 346))
    draw_text(surface, "Dibuat oleh:", (SCREEN_WIDTH // 2, 134), FONT_MED, CREAM, center=True)

    members = ["Audrey", "Hyorie", "April", "Richardo"]
    y = 216
    for name in members:
        draw_walkers(surface, [name.lower()], [370], y, scale=0.75, walking=False)
        draw_text(surface, name, (420, y - 44), FONT_MED, GOLD)
        y += 72

    back_btn = Button((SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT - 70, 160, 46), "KEMBALI")
    back_btn.draw(surface, mouse_pos)
    return {"back": back_btn}


# ---------- CHARACTER SELECT ----------
def draw_character_select(surface, characters, mouse_pos):
    fill_bg(surface)
    draw_title(surface, "PILIH KARAKTER", 70)

    buttons = {}
    card_w, card_h = 200, 334
    gap = 20
    total_w = len(characters) * card_w + (len(characters) - 1) * gap
    start_x = (SCREEN_WIDTH - total_w) // 2
    y = 116
    most_hp = max(c.max_hp for c in characters)
    fastest = max(c.speed for c in characters)

    for i, char_cls in enumerate(characters):
        x = start_x + i * (card_w + gap)
        rect = pygame.Rect(x, y, card_w, card_h)
        hovered = rect.collidepoint(mouse_pos)
        # the hovered card lifts and lights up; its character starts walking
        card = rect.move(0, -8) if hovered else rect
        draw_panel(surface, card)
        if hovered:
            pygame.draw.rect(surface, GOLD, card, 3, border_radius=12)
        top = card.y

        spot = pygame.Surface((150, 150), pygame.SRCALPHA)
        pygame.draw.circle(spot, (255, 190, 90, 60 if hovered else 28), (75, 75), 75)
        surface.blit(spot, (card.centerx - 75, top + 14))
        if char_cls.sprite_name and load_frames(char_cls.sprite_name):
            draw_walkers(surface, [char_cls.sprite_name], [card.centerx], top + 156, scale=1.5, walking=hovered)
        else:
            pygame.draw.rect(surface, char_cls.color, (card.centerx - 30, top + 60, 60, 90))

        draw_text(surface, char_cls.name, (card.centerx, top + 186), FONT_MED, GOLD if hovered else CREAM, center=True)
        role_lines = wrap_text(char_cls.role, FONT_SMALL, card_w - 16)
        ry = top + 216
        for line in role_lines:
            draw_text(surface, line, (card.centerx, ry), FONT_SMALL, GRAY, center=True)
            ry += 20

        draw_text(surface, f"[E] Musnahkan Semua", (card.centerx, top + 262), FONT_SMALL, AMBER, center=True)

        for row, (label, share, color) in enumerate((
            ("HP", char_cls.max_hp / most_hp, (214, 84, 70)),
            ("SPD", char_cls.speed / fastest, (110, 190, 220)),
        )):
            bar_y = top + 286 + row * 22
            draw_text(surface, label, (card.x + 16, bar_y - 4), FONT_SMALL, CREAM)
            track = pygame.Rect(card.x + 58, bar_y, card_w - 76, 10)
            pygame.draw.rect(surface, WOOD, track, border_radius=5)
            pygame.draw.rect(surface, color, (track.x, track.y, int(track.width * share), track.height), border_radius=5)

        buttons[char_cls.name] = Button(rect, "", font=FONT_SMALL, color=(0, 0, 0, 0), hover_color=(0, 0, 0, 0))
        buttons[char_cls.name].rect = rect  # invisible clickable overlay (card itself)

    draw_text(surface, "Klik karakter untuk mulai", (SCREEN_WIDTH // 2, 480), FONT_SMALL, CREAM, center=True)
    return buttons


# ---------- LEVEL SELECT ----------
def draw_level_select(surface, levels, unlocked, mouse_pos):
    """Buttons are keyed by level index; locked levels get no button."""
    fill_bg(surface)
    draw_title(surface, "PILIH LEVEL", 70)

    buttons = {}
    # cards shrink to fit however many levels there are
    gap = 24
    card_w = min(320, (SCREEN_WIDTH - 48 - (len(levels) - 1) * gap) // len(levels))
    view_h = (card_w - 32) * 9 // 16
    card_h = view_h + 170
    total_w = len(levels) * card_w + (len(levels) - 1) * gap
    start_x = (SCREEN_WIDTH - total_w) // 2
    y = 116

    for i, level in enumerate(levels):
        rect = pygame.Rect(start_x + i * (card_w + gap), y, card_w, card_h)
        locked = i >= unlocked
        hovered = not locked and rect.collidepoint(mouse_pos)
        card = rect.move(0, -8) if hovered else rect
        draw_panel(surface, card)
        if hovered:
            pygame.draw.rect(surface, GOLD, card, 3, border_radius=12)

        view = pygame.Rect(card.x + 16, card.y + 16, card_w - 32, view_h)
        key = ("thumb", level["background"], view.size)
        if key not in _cache:
            scene = load_background(level["background"])
            _cache[key] = scene and pygame.transform.smoothscale(scene, view.size)
        if _cache[key]:
            surface.blit(_cache[key], view)
        else:
            pygame.draw.rect(surface, WOOD, view)
        pygame.draw.rect(surface, PANEL_EDGE, view, 2)

        text_y = view.bottom + 24
        draw_text(surface, f"LEVEL {i + 1}", (card.centerx, text_y), FONT_MED, GOLD if hovered else CREAM, center=True)
        draw_text(surface, level["name"], (card.centerx, text_y + 30), FONT_SMALL, CREAM, center=True)
        foes = []
        for wave in level["waves"]:
            foes += [enemy.name for enemy in wave["pool"] if enemy.name not in foes]
        for row, line in enumerate(wrap_text("Musuh: " + ", ".join(foes), FONT_SMALL, card_w - 24)):
            draw_text(surface, line, (card.centerx, text_y + 58 + row * 20), FONT_SMALL, GRAY, center=True)

        if locked:
            veil = pygame.Surface(card.size, pygame.SRCALPHA)
            pygame.draw.rect(veil, (8, 6, 10, 190), veil.get_rect(), border_radius=12)
            surface.blit(veil, card)
            draw_text(surface, "TERKUNCI", (card.centerx, view.centery - 14), FONT_MED, AMBER, center=True)
            for row, line in enumerate(wrap_text(f"Selesaikan Level {i} dulu", FONT_SMALL, card_w - 24)):
                draw_text(surface, line, (card.centerx, view.centery + 18 + row * 20), FONT_SMALL, CREAM, center=True)
        else:
            buttons[i] = Button(rect, "")

    back_btn = Button((SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT - 70, 160, 46), "KEMBALI")
    back_btn.draw(surface, mouse_pos)
    buttons["back"] = back_btn
    return buttons


def wrap_text(text, font, max_width):
    words = text.split(" ")
    lines = []
    current = ""
    for w in words:
        trial = (current + " " + w).strip()
        if font.size(trial)[0] <= max_width:
            current = trial
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)
    return lines


# ---------- HUD ----------
ITEM_ICON = 34          # px, icons of active shop items in the HUD
ITEM_NEW_MS = 1600      # how long a freshly bought item pulses
_item_seen = {}         # item key -> tick when it first showed up as active


def draw_active_items(surface, owned, recipes, mouse_pos, origin=(10, 118)):
    """A strip of icons for the shop items bought this level; hover one to read what it does."""
    now = pygame.time.get_ticks()
    for key in [k for k in _item_seen if k not in owned]:
        del _item_seen[key]  # a new level starts without items
    if not owned:
        return
    pad, gap = 6, 6
    panel = pygame.Rect(origin[0], origin[1], pad * 2 + len(owned) * ITEM_ICON + (len(owned) - 1) * gap, ITEM_ICON + pad * 2)
    draw_panel(surface, panel)
    hovered = None
    for i, key in enumerate(owned):
        _item_seen.setdefault(key, now)
        slot = pygame.Rect(panel.x + pad + i * (ITEM_ICON + gap), panel.y + pad, ITEM_ICON, ITEM_ICON)
        icon = load_item_icon(key, ITEM_ICON)
        if icon:
            surface.blit(icon, slot)
        else:  # no art: a plain badge with the first letter
            pygame.draw.rect(surface, MOSS, slot, border_radius=6)
            draw_text(surface, recipes[key]["label"][0], slot.center, FONT_SMALL, WHITE, center=True)
        age = now - _item_seen[key]
        if age < ITEM_NEW_MS:  # just bought: a pulsing gold ring
            pulse = 0.5 + 0.5 * math.sin(age / 90)
            pygame.draw.rect(surface, tuple(int(c * (0.45 + 0.55 * pulse)) for c in GOLD), slot.inflate(4, 4), 2, border_radius=7)
        if slot.collidepoint(mouse_pos):
            hovered = (key, slot)
    if hovered:
        key, slot = hovered
        recipe = recipes[key]
        w = max(FONT_SMALL.size(recipe["label"])[0], FONT_SMALL.size(recipe["description"])[0]) + 24
        tip = pygame.Rect(panel.x, panel.bottom + 6, w, 54)
        draw_panel(surface, tip)
        draw_text(surface, recipe["label"], (tip.x + 12, tip.y + 7), FONT_SMALL, GOLD)
        draw_text(surface, recipe["description"], (tip.x + 12, tip.y + 29), FONT_SMALL, CREAM)


def draw_hud(surface, player, economy, wave_label, recipes=None, mouse_pos=(-1, -1)):
    hp_ratio = player.hp / player.max_hp
    draw_panel(surface, (10, 10, 240, 62))
    bar_bg = pygame.Rect(20, 20, 220, 20)
    bar_fg = pygame.Rect(20, 20, int(220 * hp_ratio), 20)
    pygame.draw.rect(surface, (60, 20, 20), bar_bg, border_radius=6)
    pygame.draw.rect(surface, GREEN if hp_ratio > 0.3 else RED, bar_fg, border_radius=6)
    pygame.draw.rect(surface, CREAM, bar_bg, 2, border_radius=6)
    draw_text(surface, f"HP {player.hp}/{player.max_hp}", (bar_bg.x, bar_bg.bottom + 4), FONT_SMALL, CREAM)

    # the second skill: its key and name, and how far it has recharged
    draw_panel(surface, (10, 78, 252, 34))
    charge = player.skill_charge()
    draw_text(surface, f"[E] Musnahkan", (20, 86), FONT_SMALL, GOLD if charge >= 1 else GRAY)
    if charge >= 1:
        draw_text(surface, "SIAP", (214, 86), FONT_SMALL, GREEN)
    else:
        track = pygame.Rect(214, 90, 40, 10)
        pygame.draw.rect(surface, WOOD, track, border_radius=5)
        pygame.draw.rect(surface, AMBER, (track.x, track.y, int(track.width * charge), track.height), border_radius=5)

    if recipes is not None:
        draw_active_items(surface, economy.owned_recipes, recipes, mouse_pos)

    draw_panel(surface, (SCREEN_WIDTH - 190, 10, 180, 62))
    draw_coin(surface, (SCREEN_WIDTH - 170, 30))
    draw_text(surface, f"Koin: {economy.coins}", (SCREEN_WIDTH - 154, 20), FONT_SMALL, GOLD)
    draw_text(surface, f"Skor: {economy.score}", (SCREEN_WIDTH - 154, 44), FONT_SMALL, CREAM)

    draw_panel(surface, (SCREEN_WIDTH // 2 - 160, 10, 320, 62))
    draw_text(surface, wave_label, (SCREEN_WIDTH // 2, 28), FONT_MED, GOLD, center=True)
    draw_text(surface, "Tekan B untuk toko", (SCREEN_WIDTH // 2, 54), FONT_SMALL, GRAY, center=True)


def draw_cart_bar(surface, cart):
    """The cart's health, floating above its roof."""
    panel = pygame.Rect(0, 0, 196, 28)
    panel.midbottom = (cart.rect.centerx, cart.roof_y - 6)
    draw_panel(surface, panel)
    if cart.just_hit():
        pygame.draw.rect(surface, RED, panel, 2, border_radius=12)
    draw_text(surface, "GEROBAK", (panel.x + 10, panel.y + 5), FONT_SMALL, AMBER)
    track = pygame.Rect(panel.x + 92, panel.y + 8, panel.width - 104, 12)
    health = cart.hp / cart.max_hp
    pygame.draw.rect(surface, (60, 20, 20), track, border_radius=5)
    color = GREEN if health > 0.5 else AMBER if health > 0.25 else RED
    pygame.draw.rect(surface, color, (track.x, track.y, int(track.width * health), track.height), border_radius=5)
    pygame.draw.rect(surface, CREAM, track, 2, border_radius=5)


def draw_cart_marker(surface, center):
    """A small badge over a ghost that is heading for the cart: a tiny cart."""
    x, y = center
    pygame.draw.circle(surface, SHADOW, (x, y), 11)
    pygame.draw.circle(surface, AMBER, (x, y), 11, 2)
    pygame.draw.rect(surface, MAROON_LIT, (x - 6, y - 6, 12, 3))    # awning
    pygame.draw.rect(surface, CREAM, (x - 5, y - 2, 10, 4))         # counter
    pygame.draw.circle(surface, CREAM, (x, y + 4), 2)               # wheel


def draw_item_carrier(surface, enemy, recipes, lift=0):
    """A bobbing item icon in a gold ring over a ghost that carries a free item.
    lift: extra px to float it higher (when the cart marker already sits over the head)."""
    key = enemy.item_drop
    now = pygame.time.get_ticks()
    center = (enemy.rect.centerx, enemy.rect.top - 24 - lift + int(3 * math.sin(now / 220)))
    glow = _glow_disc(30)
    surface.blit(glow, glow.get_rect(center=center), special_flags=pygame.BLEND_RGB_ADD)
    pygame.draw.circle(surface, SHADOW, center, 19)
    pulse = 0.6 + 0.4 * math.sin(now / 160)
    pygame.draw.circle(surface, tuple(int(c * pulse) for c in GOLD), center, 19, 2)
    icon = load_item_icon(key, 28)
    if icon:
        surface.blit(icon, icon.get_rect(center=center))
    else:
        draw_text(surface, recipes[key]["label"][0], center, FONT_SMALL, GOLD, center=True)


def _glow_disc(radius):
    key = ("item_glow", radius)
    if key not in _cache:
        disc = pygame.Surface((radius * 2, radius * 2))
        for r in range(radius, 0, -2):
            level = 0.55 * (1 - r / radius) ** 2
            pygame.draw.circle(disc, (int(255 * level), int(190 * level), int(80 * level)), (radius, radius), r)
        _cache[key] = disc
    return _cache[key]


def draw_boss_bar(surface, boss):
    """The boss's name and health, under the wave panel."""
    panel = pygame.Rect(SCREEN_WIDTH // 2 - 210, 80, 420, 36)
    draw_panel(surface, panel)
    draw_text(surface, boss.name.upper(), (panel.x + 14, panel.y + 9), FONT_SMALL, AMBER)
    track = pygame.Rect(panel.x + 130, panel.y + 11, panel.width - 144, 14)
    pygame.draw.rect(surface, (60, 20, 20), track, border_radius=5)
    filled = int(track.width * boss.hp / boss.max_hp)
    pygame.draw.rect(surface, (214, 60, 50), (track.x, track.y, filled, track.height), border_radius=5)
    pygame.draw.rect(surface, CREAM, track, 2, border_radius=5)


def draw_shop(surface, economy, recipes, mouse_pos):
    """The Wedang Ronde cart's menu: a two-column grid of upgrades bought with coins."""
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 170))
    surface.blit(overlay, (0, 0))
    rows = (len(recipes) + 1) // 2
    panel_h = 130 + rows * 76 + 66
    panel = pygame.Rect(0, 0, 920, panel_h)
    panel.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    draw_panel(surface, panel)

    draw_title(surface, "WEDANG RONDE", panel.y + 38)
    coins = f"Koin: {economy.coins}"
    draw_coin(surface, (SCREEN_WIDTH // 2 - FONT_MED.size(coins)[0] // 2 - 16, panel.y + 82))
    draw_text(surface, coins, (SCREEN_WIDTH // 2, panel.y + 83), FONT_MED, GOLD, center=True)

    buttons = {}
    for i, (key, recipe) in enumerate(recipes.items()):
        col, row = i % 2, i // 2
        rect = pygame.Rect(panel.x + 20 + col * 450, panel.y + 120 + row * 76, 430, 68)
        owned = key in economy.owned_recipes
        affordable = economy.can_afford(key)
        if owned:
            btn = Button(rect, "", color=MOSS, enabled=False)
        elif affordable:
            btn = Button(rect, "")
        else:
            btn = Button(rect, "", color=WOOD, enabled=False)
        btn.draw(surface, mouse_pos)
        dim = GRAY if not (owned or affordable) else None
        icon = load_item_icon(key, 52)
        text_x = rect.x + 14
        if icon:
            if dim:  # can't afford yet: show the icon muted
                icon = icon.copy()
                icon.fill((110, 110, 110, 255), special_flags=pygame.BLEND_RGBA_MULT)
            surface.blit(icon, (rect.x + 8, rect.centery - 26))
            text_x = rect.x + 68
        draw_text(surface, recipe["label"], (text_x, rect.y + 9), FONT_SMALL, dim or WHITE)
        price = "DIMILIKI" if owned else f"{recipe['cost']} koin"
        pw = FONT_SMALL.size(price)[0]
        draw_text(surface, price, (rect.right - pw - 14, rect.y + 9), FONT_SMALL, dim or GOLD)
        draw_text(surface, recipe["description"], (text_x, rect.y + 38), FONT_SMALL, dim or CREAM)
        if not owned:
            buttons[key] = btn

    close_btn = Button((SCREEN_WIDTH // 2 - 80, panel.bottom - 58, 160, 44), "TUTUP (B)")
    close_btn.draw(surface, mouse_pos)
    buttons["close"] = close_btn
    return buttons


# ---------- UPGRADE PICK (between levels) ----------
UPGRADE_RECTS = [pygame.Rect(60 + i * 292, 170, 276, 250) for i in range(3)]


def draw_upgrade_select(surface, choices, perks, mouse_pos, level_name):
    fill_bg(surface)
    draw_title(surface, "PILIH PENINGKATAN", 76, FONT_BIG)
    draw_text(surface, f"Bonus permanen sebelum {level_name}  (klik atau tekan 1 / 2 / 3)",
              (SCREEN_WIDTH // 2, 118), FONT_SMALL, CREAM, center=True)
    for i, key in enumerate(choices):
        rect = UPGRADE_RECTS[i]
        hovered = rect.collidepoint(mouse_pos)
        draw_panel(surface, rect)
        if hovered:
            pygame.draw.rect(surface, GOLD, rect, 3, border_radius=12)
        perk = perks[key]
        draw_text(surface, str(i + 1), (rect.centerx, rect.y + 34), FONT_BIG, AMBER, center=True)
        draw_text(surface, perk["label"], (rect.centerx, rect.y + 86), FONT_MED, GOLD, center=True)
        for n, line in enumerate(wrap_text(perk["description"], FONT_SMALL, rect.width - 40)):
            draw_text(surface, line, (rect.centerx, rect.y + 130 + n * 24), FONT_SMALL, CREAM, center=True)
    draw_walkers(surface, HEROES, (360, 440, 520, 600), SCREEN_HEIGHT - 22)


# ---------- PAUSE ----------
PAUSE_RECTS = {
    "pause": pygame.Rect(SCREEN_WIDTH - 126, SCREEN_HEIGHT - 44, 112, 30),   # in-game button
    "resume": pygame.Rect(SCREEN_WIDTH // 2 - 140, 196, 280, 48),
    "guide": pygame.Rect(SCREEN_WIDTH // 2 - 140, 254, 280, 48),
    "menu": pygame.Rect(SCREEN_WIDTH // 2 - 140, 312, 280, 48),
    "quit": pygame.Rect(SCREEN_WIDTH // 2 - 140, 370, 280, 48),
    "guide_back": pygame.Rect(SCREEN_WIDTH // 2 - 110, SCREEN_HEIGHT - 70, 220, 46),  # in the guide overlay
}


def draw_pause_button(surface, mouse_pos):
    Button(PAUSE_RECTS["pause"], "JEDA [ESC]", FONT_SMALL, color=WOOD, hover_color=WOOD_LIT).draw(surface, mouse_pos)


def draw_pause(surface, mouse_pos):
    dim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    dim.fill((6, 4, 10, 170))
    surface.blit(dim, (0, 0))
    draw_panel(surface, (SCREEN_WIDTH // 2 - 190, 90, 380, 342))
    draw_title(surface, "DIJEDA", 136, FONT_BIG)
    draw_text(surface, "ESC / P: lanjut", (SCREEN_WIDTH // 2, 170), FONT_SMALL, CREAM, center=True)
    buttons = {
        "resume": Button(PAUSE_RECTS["resume"], "LANJUTKAN"),
        "guide": Button(PAUSE_RECTS["guide"], "PANDUAN MAIN"),
        "menu": Button(PAUSE_RECTS["menu"], "KELUAR KE MENU", color=WOOD, hover_color=WOOD_LIT),
        "quit": Button(PAUSE_RECTS["quit"], "KELUAR GAME", color=WOOD, hover_color=WOOD_LIT),
    }
    for btn in buttons.values():
        btn.draw(surface, mouse_pos)
    return buttons


def draw_pause_guide(surface, mouse_pos):
    """The how-to-play rules laid over the paused game; KEMBALI returns to the pause menu."""
    dim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    dim.fill((6, 4, 10, 238))
    surface.blit(dim, (0, 0))
    draw_title(surface, "PANDUAN MAIN", 70)
    draw_guide_panel(surface)
    back_btn = Button(PAUSE_RECTS["guide_back"], "KEMBALI [ESC]")
    back_btn.draw(surface, mouse_pos)
    return {"back": back_btn}


# ---------- GAME OVER ----------
def draw_game_over(surface, won, score, high_score, is_new_high, mouse_pos, next_level=False, final=False,
                   cart_lost=False):
    """final: the level just won was the last one, so the whole game is beaten.
    cart_lost: the level was lost because the cart was wrecked."""
    fill_bg(surface)
    draw_panel(surface, (250, 76, 460, 350 if next_level else 320))
    title = "KAMU MENANG!" if final else "LEVEL SELESAI!" if won else "GAME OVER"
    draw_title(surface, title, 128, FONT_TITLE, GOLD if won else (232, 80, 70))
    if final:
        draw_text(surface, "Pasar malam aman sampai fajar", (SCREEN_WIDTH // 2, 166), FONT_SMALL, CREAM, center=True)
    elif cart_lost:
        draw_text(surface, "Gerobak angkringan hancur", (SCREEN_WIDTH // 2, 166), FONT_SMALL, CREAM, center=True)
    draw_text(surface, f"Skor Akhir: {score}", (SCREEN_WIDTH // 2, 198), FONT_MED, CREAM, center=True)
    draw_text(surface, f"High Score: {high_score}", (SCREEN_WIDTH // 2, 236), FONT_MED, GOLD, center=True)
    if is_new_high and (pygame.time.get_ticks() // 350) % 2 == 0:
        draw_text(surface, "REKOR BARU!", (SCREEN_WIDTH // 2, 276), FONT_MED, GREEN, center=True)

    buttons = {}
    if next_level:
        buttons["next"] = Button((SCREEN_WIDTH // 2 - 130, 304, 260, 46), "LEVEL BERIKUTNYA")
        buttons["menu"] = Button((SCREEN_WIDTH // 2 - 130, 362, 260, 46), "KEMBALI KE MENU",
                                 color=WOOD, hover_color=WOOD_LIT)
    else:
        buttons["menu"] = Button((SCREEN_WIDTH // 2 - 130, 318, 260, 50), "KEMBALI KE MENU")
    for btn in buttons.values():
        btn.draw(surface, mouse_pos)

    # the winners take the street: the vendors after a cleared level, the ghosts otherwise
    xs = [SCREEN_WIDTH // 2 + offset for offset in (-135, -45, 45, 135)]
    draw_walkers(surface, HEROES if won else GHOSTS, xs, SCREEN_HEIGHT - 22)
    return buttons
