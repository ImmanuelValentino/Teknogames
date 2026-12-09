"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - PENGATURAN GLOBAL & KONSTANTA SISTEM
=============================================================================
Konsep Desain: Single Source of Truth (SSOT).
Modul ini menyimpan seluruh konstanta konfigurasi game, mulai dari resolusi,
palet warna tema sci-fi neon, balance gameplay, sistem continuous survival,
hingga path aset grafis profesional.
=============================================================================
"""

import os
import pygame

# ---------------------------------------------------------------------------
# PATH DIREKTORI & ASET
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")
SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")

# File Gambar Sprite PNG
IMG_FLOOR = os.path.join(IMAGES_DIR, "floor_tile.png")
IMG_PLAYER = os.path.join(IMAGES_DIR, "player_mech.png")
IMG_SCOUT = os.path.join(IMAGES_DIR, "enemy_scout.png")
IMG_BRUTE = os.path.join(IMAGES_DIR, "enemy_brute.png")
IMG_BOSS = os.path.join(IMAGES_DIR, "enemy_boss.png")
IMG_GEM_BLUE = os.path.join(IMAGES_DIR, "gem_blue.png")
IMG_GEM_GREEN = os.path.join(IMAGES_DIR, "gem_green.png")
IMG_GEM_GOLD = os.path.join(IMAGES_DIR, "gem_gold.png")
IMG_BULLET_LASER = os.path.join(IMAGES_DIR, "bullet_laser.png")
IMG_PARTICLE_GLOW = os.path.join(IMAGES_DIR, "particle_glow.png")
IMG_SUPPLY_CRATE = os.path.join(IMAGES_DIR, "supply_crate.png")

# ---------------------------------------------------------------------------
# PENGATURAN DISPLAY & FRAMERATE
# ---------------------------------------------------------------------------
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
WINDOW_TITLE = "Mech Protocol: Overdrive - Vampire Survivors Sci-Fi Edition"
FPS = 60

# ---------------------------------------------------------------------------
# UKURAN ARENA DUNIA (WORLD SPACE)
# ---------------------------------------------------------------------------
ARENA_WIDTH = 2560
ARENA_HEIGHT = 2560
ARENA_GRID_SIZE = 128  # Sesuai ukuran floor_tile.png (128x128)

# ---------------------------------------------------------------------------
# PALET WARNA TEMA SCI-FI / CYBERPUNK NEON
# ---------------------------------------------------------------------------
COLOR_BG = (11, 15, 25)             # Latar dasar gelap luar angkasa
COLOR_FLOOR_TILE_A = (11, 15, 25)   # Pelat lantai baja variasi A (#0B0F19)
COLOR_FLOOR_TILE_B = (17, 24, 39)   # Pelat lantai baja variasi B (#111827)
COLOR_FLOOR_SEAM = (30, 41, 59)     # Garis sambungan panel baja (#1E293B)
COLOR_RIVET = (51, 65, 85)          # Titik rivet logam di sudut panel (#334155)
COLOR_WALL_GLOW = (0, 229, 255)     # Sinar laser barrier neon cyan (#00E5FF)

# Aliases untuk Modul Render Arena
COLOR_TILE_DARK_1 = COLOR_FLOOR_TILE_A
COLOR_TILE_DARK_2 = COLOR_FLOOR_TILE_B
COLOR_TILE_SEAM = COLOR_FLOOR_SEAM
COLOR_TILE_RIVET = COLOR_RIVET
COLOR_GRID = COLOR_FLOOR_SEAM
COLOR_GRID_ACCENT = (0, 229, 255, 60)

# Palet Bodi Mech & Senjata Solid Layered Sci-Fi
COLOR_MECH_HULL = (30, 41, 59)      # Biru baja padat bodi mech (#1E293B)
COLOR_MECH_PLATE = (51, 65, 85)     # Pelat sekunder armor (#334155)
COLOR_MECH_ARMOR = COLOR_MECH_PLATE # Alias pelat pelindung bodi
COLOR_MECH_TREAD = (15, 23, 42)     # Roda rantai tank / crawler (#0F172A)
COLOR_CYAN = (0, 229, 255)          # Cyan neon aksen armor & laser (#00E5FF)
COLOR_MECH_TRIM = COLOR_CYAN        # Alias garis aksen bodi mech

# Palet Musuh Alien Bio-Drone (Padat, bukan wireframe!)
COLOR_ENEMY_BLOOD = (153, 27, 27)   # Merah darah bodi bio-drone (#991B1B)
COLOR_ENEMY_RED = (239, 68, 68)     # Merah neon bodi luar (#EF4444)
COLOR_ENEMY_PURPLE = (88, 28, 135)  # Ungu tua chitin rusher (#581C87)
COLOR_ENEMY_MAGENTA = (217, 70, 239)# Aksen capit tajam (#D946EF)
COLOR_ENEMY_BRONZE = (120, 53, 15)  # Perunggu gelap tank (#78350F)
COLOR_ENEMY_ORANGE = (249, 115, 22) # Oranye hazard (#F97316)
COLOR_ENEMY_CORE = (255, 225, 50)   # Inti energi kuning/oranye berdenyut (#FFE132)

# Palet Efek Tambahan
COLOR_MAGENTA = (255, 20, 147)
COLOR_ORANGE = (255, 120, 0)
COLOR_YELLOW = (255, 225, 50)
COLOR_GREEN = (16, 185, 129)        # Hijau emerald nanite scrap (#10B981)
COLOR_RED = (239, 68, 68)
COLOR_SHIELD = (0, 180, 255)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (148, 163, 184)
COLOR_DARK_GRAY = (30, 41, 59)

# Palet UI / Panel HUD / EXP Bar
COLOR_PANEL_BG = (15, 23, 42, 235)
COLOR_PANEL_BORDER = (0, 229, 255, 180)
COLOR_PANEL_INNER = (30, 41, 59)
COLOR_EXP_BAR_BG = (15, 23, 42, 220)
COLOR_EXP_BAR_FILL = (0, 229, 255)
COLOR_EXP_BAR_BORDER = (51, 65, 85)

# ---------------------------------------------------------------------------
# PARAMETER DASAR PEMAIN (MECH) - REBALANCED
# ---------------------------------------------------------------------------
PLAYER_BASE_HP = 100.0
PLAYER_BASE_SHIELD = 50.0
PLAYER_SHIELD_REGEN_RATE = 15.0     # Shield pulih per detik
PLAYER_SHIELD_DELAY = 3.5           # Waktu tunggu regenerasi
PLAYER_BASE_SPEED = 300.0           # Kecepatan lari Mech (lebih cepat dari musuh!)
PLAYER_ACCELERATION = 2200.0        # Akselerasi responsif
PLAYER_FRICTION = 8.5               # Redaman pergerakan
PLAYER_PICKUP_RADIUS = 135.0        # Radius magnet EXP / scrap dasar
PLAYER_IFRAMES_HIT = 0.5            # Masa kebal 0.5 detik saat terkena hit
PLAYER_IFRAMES_DURATION = 0.5       # Alias durasi masa kebal pemain

# Mekanik Dash / Overdrive Boost
PLAYER_DASH_SPEED = 900.0           # Dorongan instan ~150 pixel
PLAYER_DASH_DURATION = 0.18         # Durasi dorongan cepat
PLAYER_DASH_COOLDOWN = 1.2          # Cooldown sebelum dash berikutnya

# ---------------------------------------------------------------------------
# KECEPATAN & PROFIL MUSUH
# ---------------------------------------------------------------------------
ENEMY_SPEED_SWARM = 185.0           # SwarmDrone / Scout (~62% kecepatan pemain)
ENEMY_SPEED_RUSHER = 140.0          # RusherBug mode jelajah
ENEMY_SPEED_TANK = 90.0             # TankMech / Brute (lambat & tebal)
ENEMY_SPEED_SHOOTER = 115.0         # ShooterTurret (kiting distance)
KNOCKBACK_FORCE_BASE = 22.0         # Jarak pentalan dorong mundur musuh (pixel)

# ---------------------------------------------------------------------------
# SISTEM CONTINUOUS SURVIVAL (VAMPIRE SURVIVORS CLOCK)
# ---------------------------------------------------------------------------
SURVIVAL_MAX_TIME = 900.0           # 15 Menit (900 detik)
ELITE_SPAWN_1 = 180.0               # Menit ke-03:00 (Elite Titan 1)
ELITE_SPAWN_2 = 420.0               # Menit ke-07:00 (Elite Goliath 2)
BOSS_SPAWN_TIME = 600.0             # Menit ke-10:00 (Boss Dreadnought Flagship)

# Nilai EXP Gem
EXP_VALUE_BLUE = 1                  # Dropped by Scout
EXP_VALUE_GREEN = 5                 # Dropped by Brute / Shooter
EXP_VALUE_GOLD = 25                 # Dropped by Elite / Special
EXP_BASE_REQUIREMENT = 10           # EXP untuk level 1 -> level 2
EXP_GROWTH_FACTOR = 1.22            # Eksponensial scaling EXP per level

# Legacy wave aliases untuk kompatibilitas
WAVE_DURATION = 60.0
TOTAL_WAVES = 5
INTER_WAVE_SHOP = False

# ---------------------------------------------------------------------------
# LAYER RENDER (Z-INDEX)
# ---------------------------------------------------------------------------
LAYER_FLOOR = 0
LAYER_SCRAP = 1
LAYER_PARTICLE_LOW = 2
LAYER_ENEMY = 3
LAYER_PLAYER = 4
LAYER_BULLET = 5
LAYER_PARTICLE_HIGH = 6
LAYER_HUD = 7

# ---------------------------------------------------------------------------
# SISTEM AUDIO
# ---------------------------------------------------------------------------
SOUND_ENABLED = True
MASTER_VOLUME = 0.5
SFX_VOLUME = 0.7
BGM_VOLUME = 0.4
