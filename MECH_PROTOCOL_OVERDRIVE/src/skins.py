# -*- coding: utf-8 -*-
"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - MECH SKINS & CUSTOMIZATION CATALOG
=============================================================================
Katalog skin visual kosmetik untuk Mech tempur yang dapat dibeli menggunakan
mata uang Nano-Coins yang didapatkan dari membunuh musuh dan menyelesaikan misi:
1. Default: MK-I Industrial Prototype (Sasis Asli)
2. Golden Apex Overdrive: Plating Emas Murni & Aura Kilau Kemewahan
3. Crimson Phantom: Hitam Stealth & Laser Merah Menyala
4. Void Cosmic Nebula: Obsidian Gelap & Pendar Violet Plasma
5. Arctic Blizzard Frost: Titanium Putih Kutub & Es Biru Sian
6. Toxic Hazard Overcharge: Serat Karbon Gelap & Neon Hijau Asam Radioaktif
=============================================================================
"""

SKIN_CATALOG = {
    "default": {
        "id": "default",
        "name": "MK-I INDUSTRIAL PROTOTYPE",
        "tag": "STANDARD CHASSIS",
        "price": 0,
        "is_default": True,
        "desc": "Sasis fabrikasi standar militer dengan lapisan pelat baja titanium asli dan trim sesuai kelas mech.",
        "colors": None,  # Menggunakan warna bawaan masing-masing karakter
        "trail_color": (0, 229, 255),
        "theme_badge": (120, 150, 185)
    },
    "golden_apex": {
        "id": "golden_apex",
        "name": "GOLDEN APEX OVERDRIVE",
        "tag": "LEGENDARY EDITION",
        "price": 350,
        "is_default": False,
        "desc": "Pelapisan emas kristalin tingkat tinggi yang memancarkan pendar kemewahan dan partikel percikan emas.",
        "colors": {
            "primary": (255, 215, 0),        # Pure Gold
            "accent": (218, 165, 32),        # Metallic Amber
            "hull": (38, 30, 14),            # Gilded Black Alloy
            "glow": (255, 235, 120),
            "highlight": (255, 255, 220)
        },
        "trail_color": (255, 215, 0),
        "theme_badge": (255, 215, 0)
    },
    "crimson_phantom": {
        "id": "crimson_phantom",
        "name": "CRIMSON PHANTOM STEALTH",
        "tag": "COVERT OPS EDITION",
        "price": 450,
        "is_default": False,
        "desc": "Lapisan kamuflase komposit malam dengan garis energi merah menyala yang mengintimidasi kawanan drone.",
        "colors": {
            "primary": (255, 35, 65),        # Blood Crimson Neon
            "accent": (140, 22, 38),         # Dark Ruby
            "hull": (20, 10, 15),            # Matte Shadow Black
            "glow": (255, 80, 100),
            "highlight": (255, 180, 195)
        },
        "trail_color": (255, 40, 70),
        "theme_badge": (255, 68, 68)
    },
    "void_cosmic": {
        "id": "void_cosmic",
        "name": "VOID COSMIC NEBULA",
        "tag": "QUANTUM EDITION",
        "price": 550,
        "is_default": False,
        "desc": "Material metamaterial kuantum yang berdenyut selaras dengan radiasi anomali nebula luar angkasa.",
        "colors": {
            "primary": (217, 70, 239),       # Electric Violet
            "accent": (147, 51, 234),        # Deep Nebula Purple
            "hull": (24, 12, 38),            # Abyss Obsidian
            "glow": (240, 120, 255),
            "highlight": (255, 210, 255)
        },
        "trail_color": (217, 70, 239),
        "theme_badge": (217, 70, 239)
    },
    "arctic_blizzard": {
        "id": "arctic_blizzard",
        "name": "ARCTIC BLIZZARD FROST",
        "tag": "CRYO EDITION",
        "price": 300,
        "is_default": False,
        "desc": "Armor kriogenik tahan suhu minus nol mutlak dengan aksen pelat perak kutub dan laser es glasial.",
        "colors": {
            "primary": (0, 240, 255),        # Glacial Ice Cyan
            "accent": (180, 210, 240),       # Blizzard Silver
            "hull": (225, 238, 252),         # Diamond Polar White
            "glow": (140, 230, 255),
            "highlight": (255, 255, 255)
        },
        "trail_color": (0, 240, 255),
        "theme_badge": (0, 229, 255)
    },
    "toxic_hazard": {
        "id": "toxic_hazard",
        "name": "TOXIC HAZARD OVERCHARGE",
        "tag": "BIO-REACTOR EDITION",
        "price": 400,
        "is_default": False,
        "desc": "Sasis eksperimental bertenaga asam radioaktif dengan sirkuit neon hijau fosfor bertegangan tinggi.",
        "colors": {
            "primary": (57, 255, 20),        # Radioactive Acid Green
            "accent": (234, 179, 8),         # Industrial Yellow Hazard
            "hull": (16, 28, 16),            # Heavy Carbon Composite
            "glow": (120, 255, 80),
            "highlight": (210, 255, 180)
        },
        "trail_color": (57, 255, 20),
        "theme_badge": (57, 255, 20)
    }
}


def get_skin(skin_id: str) -> dict:
    """Mengambil data skin berdasarkan ID (fallback ke default)."""
    return SKIN_CATALOG.get(skin_id, SKIN_CATALOG["default"])


def get_all_skins() -> list[dict]:
    """Mengembalikan daftar semua skin yang tersedia."""
    return list(SKIN_CATALOG.values())
