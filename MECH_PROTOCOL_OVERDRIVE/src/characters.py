"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - KATALOG 5 KARAKTER MECH & SISTEM SPESIFIKASI
=============================================================================
Definisi Data 5 Karakter Mech Tempur:
1. VANGUARD-01 (Assault Unit) - Cyan Neon / Slate Gray
2. IRONCLAD (Siege Fortress) - Oranye Baja / Dark Iron
3. SPECTER-X (Recon Infiltrator) - Neon Hijau / Matte Black
4. NOVA PRIME (Plasma Specialist) - Ungu Plasma / Dark Violet
5. TESLA-VOLT (Electric Storm) - Kuning Petir / Deep Blue

Setiap karakter memiliki identitas visual unik, starting weapon terkonfigurasi,
status dasar (HP, Shield, Speed, Armor), serta frame perk / pasif spesial.
=============================================================================
"""

import math
import pygame
from pygame.math import Vector2
from src.settings import (
    COLOR_CYAN, COLOR_ORANGE, COLOR_YELLOW, COLOR_RED, COLOR_WHITE,
    COLOR_GRAY, COLOR_DARK_GRAY, COLOR_GREEN
)
from src.weapon import (
    GatlingGun, FlakShotgun, HomingMissiles, PlasmaCannon, ArcLightning
)

# ---------------------------------------------------------------------------
# DEFINISI LENGKAP 5 KARAKTER MECH
# ---------------------------------------------------------------------------
CHARACTER_CATALOG = [
    {
        "id": "vanguard",
        "name": "VANGUARD-01",
        "class_name": "Assault Unit",
        "description": "Mech tempur standar dengan mobilitas seimbang dan kehandalan di segala situasi pertempuran.",
        "base_stats": {
            "hp": 100.0,
            "shield": 50.0,
            "speed": 280.0,
            "armor": 0.0
        },
        "starting_weapon_class": GatlingGun,
        "starting_weapon_name": "Gatling Gun",
        "weapon_description": "Menembak lurus cepat dengan akurasi balistik tinggi memuntahkan proyektil terus-menerus.",
        "weapon_icon": "gatling",
        "perk_name": "Ballistic Accelerator",
        "perk_description": "+10% Fire Rate untuk seluruh senjata balistik.",
        "theme_name": "Cyan Neon / Slate Gray",
        "colors": {
            "primary": (0, 229, 255),       # Cyan Neon
            "accent": (100, 116, 139),      # Slate Gray
            "hull": (30, 41, 59),           # Steel Blue Hull
            "glow": (0, 245, 255),
            "highlight": (180, 245, 255)
        }
    },
    {
        "id": "ironclad",
        "name": "IRONCLAD",
        "class_name": "Siege Fortress",
        "description": "Tank berjalan berlapis baja tebal yang tahan banting dan tak tergoyahkan di tengah kepungan musuh.",
        "base_stats": {
            "hp": 160.0,
            "shield": 80.0,
            "speed": 225.0,
            "armor": 2.0  # Damage diterima berkurang 2
        },
        "starting_weapon_class": FlakShotgun,
        "starting_weapon_name": "Flak Shotgun",
        "weapon_description": "Tembakan menyebar 5 peluru jarak dekat dengan daya hancur dan tolak kinetik masif.",
        "weapon_icon": "shotgun",
        "perk_name": "Kinetic Impact",
        "perk_description": "Knockback tembakan lebih kuat (+40%) & Damage diterima berkurang 2 (Armor: 2).",
        "theme_name": "Oranye Baja / Dark Iron",
        "colors": {
            "primary": (255, 120, 0),       # Oranye Baja
            "accent": (71, 85, 105),        # Dark Iron
            "hull": (36, 42, 50),           # Heavy Iron Hull
            "glow": (255, 150, 30),
            "highlight": (255, 200, 120)
        }
    },
    {
        "id": "specter",
        "name": "SPECTER-X",
        "class_name": "Recon Infiltrator",
        "description": "Mech pengintai ringan berkecepatan tinggi yang lincah bermanuver dan menyerang dari kejauhan.",
        "base_stats": {
            "hp": 75.0,
            "shield": 30.0,
            "speed": 340.0,
            "armor": 0.0
        },
        "starting_weapon_class": HomingMissiles,
        "starting_weapon_name": "Homing Missiles",
        "weapon_description": "Rudal mikro cerdas yang otomatis meliuk membelok mengejar musuh terdekat.",
        "weapon_icon": "homing",
        "perk_name": "Overdrive Thrusters",
        "perk_description": "Cooldown Overdrive Dash 40% lebih cepat (0.72s).",
        "theme_name": "Neon Hijau / Matte Black",
        "colors": {
            "primary": (57, 255, 20),       # Neon Hijau
            "accent": (45, 55, 48),         # Matte Charcoal
            "hull": (18, 24, 20),           # Matte Black Stealth Hull
            "glow": (70, 255, 50),
            "highlight": (200, 255, 180)
        }
    },
    {
        "id": "nova",
        "name": "NOVA PRIME",
        "class_name": "Plasma Specialist",
        "description": "Mech eksperimental dengan reaktor nuklir terkompresi untuk penghancuran area massal.",
        "base_stats": {
            "hp": 90.0,
            "shield": 70.0,
            "speed": 260.0,
            "armor": 0.0
        },
        "starting_weapon_class": PlasmaCannon,
        "starting_weapon_name": "Plasma Cannon",
        "weapon_description": "Bola energi lambat yang meledak besar menghasilkan damage radiasi area masif.",
        "weapon_icon": "plasma_cannon",
        "perk_name": "Thermonuclear Core",
        "perk_description": "Radius ledakan (Area of Effect / AoE) seluruh senjata bertambah +35%.",
        "theme_name": "Ungu Plasma / Dark Violet",
        "colors": {
            "primary": (192, 75, 255),      # Ungu Plasma
            "accent": (80, 30, 115),        # Dark Violet
            "hull": (35, 18, 52),           # Deep Cosmic Purple
            "glow": (220, 110, 255),
            "highlight": (245, 200, 255)
        }
    },
    {
        "id": "tesla",
        "name": "TESLA-VOLT",
        "class_name": "Electric Storm",
        "description": "Mech pengendali medan elektromagnetik yang mampu menyetrum banyak musuh sekaligus.",
        "base_stats": {
            "hp": 85.0,
            "shield": 60.0,
            "speed": 270.0,
            "armor": 0.0
        },
        "starting_weapon_class": ArcLightning,
        "starting_weapon_name": "Arc Lightning",
        "weapon_description": "Petir menyambar yang melompat ke 3-4 musuh terdekat menghasilkan efek kejut listrik.",
        "weapon_icon": "arc_lightning",
        "perk_name": "Chain Overload",
        "perk_description": "+1 Pierce untuk proyektil peluru & +1 Chain sambaran untuk Arc Lightning.",
        "theme_name": "Kuning Petir / Deep Blue",
        "colors": {
            "primary": (255, 235, 59),      # Kuning Petir
            "accent": (28, 48, 105),        # Deep Blue
            "hull": (18, 26, 60),           # Midnight Navy
            "glow": (255, 245, 100),
            "highlight": (255, 255, 200)
        }
    }
]


def get_all_characters() -> list[dict]:
    """Mengembalikan daftar 5 data karakter mech lengkap."""
    return CHARACTER_CATALOG


def get_character_by_id(char_id: str) -> dict:
    """Mengambil data karakter berdasarkan ID unik (vanguard, ironclad, specter, nova, tesla)."""
    for char in CHARACTER_CATALOG:
        if char["id"].lower() == char_id.lower():
            return char
    return CHARACTER_CATALOG[0]


def get_default_character() -> dict:
    """Mengembalikan karakter default (Vanguard-01)."""
    return CHARACTER_CATALOG[0]


# ---------------------------------------------------------------------------
# CACHE SPRITE & GENERATOR VISUAL MECH BERKUALITAS TINGGI
from src.skins import get_skin

# ---------------------------------------------------------------------------
_SPRITE_CACHE: dict[str, pygame.Surface] = {}
_PREVIEW_CACHE: dict[str, pygame.Surface] = {}


def create_character_sprite(char_id: str, size: int = 64, skin_id: str = "default") -> pygame.Surface:
    """
    Menghasilkan sprite mech 64x64 dengan desain visual, bentuk sayap/laras,
    dan palet warna khusus sesuai identitas kelas karakter & skin kosmetik yang dipakai.
    Hadap kanan (0 radian).
    """
    char = get_character_by_id(char_id)
    skin = get_skin(skin_id)
    if skin and skin.get("colors"):
        colors = skin["colors"]
    else:
        colors = char["colors"]

    primary = colors["primary"]
    accent = colors["accent"]
    hull = colors["hull"]
    glow = colors.get("glow", primary)
    highlight = colors.get("highlight", COLOR_WHITE)

    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    # 1. Bayangan bawah
    shadow = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow, (0, 0, 0, 110), (6, 14, size - 12, size - 28))
    surf.blit(shadow, (0, 0))

    if char_id == "vanguard":
        # VANGUARD-01: Balanced Assault Mech with Dual Kinetic Gatling Cannons
        # Roda rantai samping
        for ty in [10, size - 10]:
            pygame.draw.rect(surf, (22, 28, 38), (10, ty - 6, 44, 12), border_radius=3)
            pygame.draw.rect(surf, accent, (10, ty - 6, 44, 12), 1, border_radius=3)
            for tx in range(14, 52, 6):
                pygame.draw.line(surf, (60, 75, 95), (tx, ty - 5), (tx, ty + 5), 2)

        # Hull aerodinamis
        pts = [(cx + 20, cy), (cx + 12, cy - 16), (cx - 14, cy - 18), (cx - 20, cy - 10),
               (cx - 20, cy + 10), (cx - 14, cy + 18), (cx + 12, cy + 16)]
        pygame.draw.polygon(surf, hull, pts)
        pygame.draw.polygon(surf, primary, pts, 2)

        # Pelat armor sekunder
        in_pts = [(cx + 14, cy), (cx + 8, cy - 11), (cx - 10, cy - 12), (cx - 14, cy - 6),
                  (cx - 14, cy + 6), (cx - 10, cy + 12), (cx + 8, cy + 11)]
        pygame.draw.polygon(surf, accent, in_pts)

        # Dual Forward Gatling Barrels
        for by in [cy - 6, cy + 6]:
            pygame.draw.rect(surf, (45, 55, 75), (cx + 2, by - 3, 26, 6), border_radius=2)
            pygame.draw.rect(surf, primary, (cx + 2, by - 3, 26, 6), 1, border_radius=2)
            pygame.draw.rect(surf, highlight, (cx + 26, by - 4, 3, 8))

        # Visor Cyan
        pygame.draw.circle(surf, (20, 28, 42), (cx + 2, cy), 9)
        pygame.draw.circle(surf, primary, (cx + 2, cy), 9, 2)
        pygame.draw.circle(surf, highlight, (cx + 4, cy), 3)

    elif char_id == "ironclad":
        # IRONCLAD: Heavy Reinforced Siege Fortress with 4 Shotgun Muzzles
        # Rantai crawler raksasa
        for ty in [9, size - 9]:
            pygame.draw.rect(surf, (15, 20, 25), (6, ty - 8, 52, 16), border_radius=4)
            pygame.draw.rect(surf, primary, (6, ty - 8, 52, 16), 2, border_radius=4)
            for tx in range(12, 54, 7):
                pygame.draw.line(surf, (80, 90, 100), (tx, ty - 6), (tx, ty + 6), 3)

        # Hull kotak berlapis baja tebal
        hull_rect = pygame.Rect(cx - 20, cy - 17, 36, 34)
        pygame.draw.rect(surf, hull, hull_rect, border_radius=4)
        pygame.draw.rect(surf, primary, hull_rect, 2, border_radius=4)

        # Pelat perisai depan berat
        shield_pts = [(cx + 18, cy), (cx + 14, cy - 18), (cx + 6, cy - 18), (cx + 10, cy),
                      (cx + 6, cy + 18), (cx + 14, cy + 18)]
        pygame.draw.polygon(surf, accent, shield_pts)
        pygame.draw.polygon(surf, primary, shield_pts, 2)

        # 4 Laras Flak Shotgun menyebar
        for by in [cy - 12, cy - 4, cy + 4, cy + 12]:
            pygame.draw.rect(surf, (30, 35, 45), (cx + 8, by - 2, 18, 5))
            pygame.draw.rect(surf, primary, (cx + 8, by - 2, 18, 5), 1)
            pygame.draw.rect(surf, highlight, (cx + 24, by - 3, 3, 7))

        # Visor Oranye Inti
        pygame.draw.circle(surf, primary, (cx + 2, cy), 7)
        pygame.draw.circle(surf, highlight, (cx + 2, cy), 3)

    elif char_id == "specter":
        # SPECTER-X: High-Speed Stealth Recon Delta with Wingtip Missile Pods
        # Sayap delta tajam menyapu ke depan
        wing_pts = [
            (cx + 25, cy),
            (cx + 4, cy - 26),
            (cx - 18, cy - 24),
            (cx - 12, cy - 10),
            (cx - 22, cy),
            (cx - 12, cy + 10),
            (cx - 18, cy + 24),
            (cx + 4, cy + 26)
        ]
        pygame.draw.polygon(surf, hull, wing_pts)
        pygame.draw.polygon(surf, primary, wing_pts, 2)

        # Garis aksen stealth neon hijau
        pygame.draw.line(surf, primary, (cx + 22, cy), (cx - 12, cy - 14), 2)
        pygame.draw.line(surf, primary, (cx + 22, cy), (cx - 12, cy + 14), 2)

        # Tabung Peluncur Rudal Mikro di ujung sayap
        for my in [cy - 20, cy + 20]:
            pygame.draw.rect(surf, (25, 35, 30), (cx - 8, my - 3, 18, 6), border_radius=2)
            pygame.draw.rect(surf, primary, (cx - 8, my - 3, 18, 6), 1, border_radius=2)
            pygame.draw.circle(surf, primary, (cx + 10, my), 2)

        # Moncong jarum sensor depan
        pygame.draw.line(surf, highlight, (cx + 14, cy), (cx + 27, cy), 3)
        pygame.draw.circle(surf, primary, (cx + 6, cy), 5)
        pygame.draw.circle(surf, highlight, (cx + 7, cy), 2)

    elif char_id == "nova":
        # NOVA PRIME: Plasma Specialist with Spherical Compression Core & Heavy Cannon
        # Bodi lengkung kapsul reaktor
        for wy in [cy - 18, cy + 18]:
            pygame.draw.ellipse(surf, accent, (cx - 18, wy - 6, 36, 12))
            pygame.draw.ellipse(surf, primary, (cx - 18, wy - 6, 36, 12), 1)

        # Bodi utama
        pts = [(cx + 16, cy), (cx + 8, cy - 15), (cx - 16, cy - 14), (cx - 20, cy),
               (cx - 16, cy + 14), (cx + 8, cy + 15)]
        pygame.draw.polygon(surf, hull, pts)
        pygame.draw.polygon(surf, primary, pts, 2)

        # Heavy Plasma Cannon Emitter di moncong depan
        pygame.draw.rect(surf, (50, 25, 75), (cx + 6, cy - 6, 22, 12), border_radius=3)
        pygame.draw.rect(surf, primary, (cx + 6, cy - 6, 22, 12), 1, border_radius=3)
        pygame.draw.circle(surf, primary, (cx + 27, cy), 5)
        pygame.draw.circle(surf, highlight, (cx + 27, cy), 2)

        # Reaktor Fusi Plasma Pusat Berdenyut
        pygame.draw.circle(surf, (70, 20, 100), (cx - 4, cy), 11)
        pygame.draw.circle(surf, primary, (cx - 4, cy), 11, 2)
        pygame.draw.circle(surf, (230, 150, 255), (cx - 4, cy), 6)
        pygame.draw.circle(surf, highlight, (cx - 4, cy), 2)

    elif char_id == "tesla":
        # TESLA-VOLT: Electric Storm with Shoulder Lightning Spires
        # Sasis crawler deep blue
        for ty in [11, size - 11]:
            pygame.draw.rect(surf, (15, 22, 45), (10, ty - 6, 44, 12), border_radius=3)
            pygame.draw.rect(surf, (40, 70, 140), (10, ty - 6, 44, 12), 1, border_radius=3)

        # Hull chassis segitiga
        pts = [(cx + 18, cy), (cx + 8, cy - 17), (cx - 16, cy - 16), (cx - 20, cy),
               (cx - 16, cy + 16), (cx + 8, cy + 17)]
        pygame.draw.polygon(surf, hull, pts)
        pygame.draw.polygon(surf, primary, pts, 2)

        # Kumparan Petir Tesla di kedua bahu
        for sy in [cy - 17, cy + 17]:
            pygame.draw.line(surf, (200, 220, 255), (cx - 6, sy), (cx + 14, sy), 3)
            pygame.draw.circle(surf, primary, (cx + 14, sy), 4)
            pygame.draw.circle(surf, highlight, (cx + 14, sy), 2)

        # Moncong Emitter Listrik
        pygame.draw.rect(surf, (25, 40, 85), (cx + 4, cy - 4, 20, 8), border_radius=2)
        pygame.draw.rect(surf, primary, (cx + 4, cy - 4, 20, 8), 1, border_radius=2)
        pygame.draw.line(surf, primary, (cx + 24, cy - 3), (cx + 27, cy + 3), 2)
        pygame.draw.line(surf, highlight, (cx + 27, cy - 3), (cx + 24, cy + 3), 2)

        # Inti Elektromagnetik Kuning
        pygame.draw.circle(surf, primary, (cx, cy), 8)
        pygame.draw.circle(surf, highlight, (cx, cy), 4)

    return surf


def get_character_sprite(char_id: str, skin_id: str = "default") -> pygame.Surface:
    """Mengambil sprite in-game 64x64 ber-cache untuk karakter dan skin yang dipilih."""
    cache_key = f"{char_id}_{skin_id}"
    if cache_key not in _SPRITE_CACHE:
        _SPRITE_CACHE[cache_key] = create_character_sprite(char_id, size=64, skin_id=skin_id)
    return _SPRITE_CACHE[cache_key]


def create_character_preview(char_id: str, size: int = 120, skin_id: str = "default") -> pygame.Surface:
    """Menghasilkan preview resolusi tinggi dengan aura glow untuk Character Select & Skin Shop."""
    cache_key = f"{char_id}_{size}_{skin_id}"
    if cache_key in _PREVIEW_CACHE:
        return _PREVIEW_CACHE[cache_key]

    base_sprite = get_character_sprite(char_id, skin_id=skin_id)
    scaled = pygame.transform.smoothscale(base_sprite, (size, size))

    surf = pygame.Surface((size + 16, size + 16), pygame.SRCALPHA)
    char = get_character_by_id(char_id)
    skin = get_skin(skin_id)
    if skin and skin.get("colors"):
        primary = skin["colors"]["primary"]
    else:
        primary = char["colors"]["primary"]

    # Lingkaran pendar radial di belakang preview
    cx, cy = (size + 16) // 2, (size + 16) // 2
    for r in range(size // 2 + 4, size // 4, -4):
        alpha = int(35 * (1.0 - (r / (size // 2 + 4))))
        if alpha > 0:
            pygame.draw.circle(surf, (*primary[:3], alpha), (cx, cy), r)

    surf.blit(scaled, (8, 8))
    _PREVIEW_CACHE[cache_key] = surf
    return surf
