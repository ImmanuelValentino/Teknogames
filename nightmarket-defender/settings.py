SCREEN_WIDTH = 960
SCREEN_HEIGHT = 540
FPS = 60

GROUND_Y = SCREEN_HEIGHT - 48  # the brick path in background_level1.png

# Colors (placeholder art phase — target style: 16-bit pixel art RPG)
BLACK = (10, 10, 15)
WHITE = (240, 240, 240)
DARK_BG = (24, 20, 38)
NIGHT_MARKET_BG = (35, 28, 54)
RED = (200, 60, 60)
GREEN = (70, 200, 100)
YELLOW = (230, 200, 60)
GOLD = (255, 210, 80)
GRAY = (120, 120, 130)
BLUE = (80, 140, 220)

# Character placeholder colors
COLOR_AUDREY = (230, 110, 60)
COLOR_HYORIE = (90, 170, 230)
COLOR_APRIL = (110, 210, 140)
COLOR_RICHARDO = (210, 190, 90)

# Enemy placeholder colors
COLOR_POCONG = (235, 235, 225)
COLOR_KUNTILANAK = (200, 70, 150)
COLOR_GENDERUWO = (110, 70, 50)
COLOR_NENEK_GAYUNG = (150, 150, 180)

SAVE_FILE = "save.json"

import os as _os
import sys as _sys


def _server_from_file():
    """Alamat server dari server.txt di sebelah game (baris pertama yang bukan komentar '#')."""
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "server.txt")
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    return line if line.startswith(("http://", "https://")) else None
    except OSError:
        pass
    return None


# Backend (jalankan: python backend/server.py). Urutan: env NIGHTMARKET_API, lalu server.txt,
# lalu alamat bawaan di bawah. Isi NIGHTMARKET_API dengan string kosong untuk mematikan backend
# dan memakai save.json saja. Di build web tidak ada alamat bawaan (127.0.0.1 akan menunjuk ke
# komputer pemain): alamat harus ditanam lewat server.txt, lihat tools/build_web.py --server.
API_URL = _server_from_file() or ("" if _sys.platform == "emscripten" else "http://127.0.0.1:8000")
API_TIMEOUT = 2.0  # detik
API_RETRY_AFTER = 30.0  # detik; jeda sebelum mencoba server lagi setelah gagal
