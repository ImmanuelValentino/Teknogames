"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - ASSET DOWNLOADER & HIGH-RES SPRITE ENGINE
=============================================================================
Fungsi:
1. Mengunduh sprite pack Sci-Fi mecha dan alien CC0 berlisensi bebas menggunakan
   urllib.request ke folder 'assets/images/'.
2. Menyediakan High-Definition Layered Sprite Engine sebagai fallback tangguh
   sehingga bila terjadi gangguan koneksi internet, sprite berkualitas tinggi
   tetap tercipta secara sempurna:
   - player_mech.png (80x80): Bodi tank mecha lapis baja padat, roda rantai baja,
     dan turet meriam ganda tajam.
   - enemy_scout.png (40x40): Drone alien bio-chitin segitiga tajam menyeramkan.
   - enemy_brute.png (64x64): Alien mech quad-crawler lapis baja berat.
   - enemy_boss.png (96x96): Mothership drone alien raksasa heksagonal obsidian.
=============================================================================
"""

import os
import math
import urllib.request
import pygame

# Set dummy SDL driver agar bisa dijalankan di background / headless
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

pygame.init()

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# URL Aset CC0 Sci-Fi Bebas Lisensi (Direct Raw GitHub / Public Repositories)
REMOTE_SPRITES = {
    "player_mech.png": [
        "https://raw.githubusercontent.com/ansimuz/industrial-sci-fi-assets/master/PNG/player/idle/idle-1.png",
        "https://opengameart.org/sites/default/files/tank_body_0.png"
    ],
    "enemy_scout.png": [
        "https://raw.githubusercontent.com/ansimuz/industrial-sci-fi-assets/master/PNG/enemies/drone/drone-1.png",
        "https://opengameart.org/sites/default/files/drone_scout_0.png"
    ],
    "enemy_brute.png": [
        "https://raw.githubusercontent.com/ansimuz/industrial-sci-fi-assets/master/PNG/enemies/mecha/mecha-1.png",
        "https://opengameart.org/sites/default/files/alien_brute_0.png"
    ],
    "enemy_boss.png": [
        "https://raw.githubusercontent.com/ansimuz/industrial-sci-fi-assets/master/PNG/enemies/boss/boss-1.png",
        "https://opengameart.org/sites/default/files/boss_flagship_0.png"
    ]
}


def download_file(url: str, filepath: str) -> bool:
    """Mengunduh file dari URL dengan User-Agent header dan batas timeout."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.status == 200:
                with open(filepath, "wb") as f:
                    f.write(response.read())
                # Verifikasi gambar valid menggunakan pygame
                img = pygame.image.load(filepath)
                if img.get_width() > 0 and img.get_height() > 0:
                    return True
    except Exception:
        pass
    return False


def generate_highres_player_mech():
    """Menghasilkan player_mech.png (80x80) dengan detail plat baja, roda rantai, dan meriam ganda."""
    size = 80
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    # 1. Bayangan dasar menapak lantai
    pygame.draw.ellipse(surf, (5, 8, 14, 130), (6, 16, 68, 48))

    # 2. Roda Rantai Baja Samping (Crawler Treads Kiri & Kanan)
    for ty in [13, 67]:
        # Pelat luar bodi roda rantai tank
        pygame.draw.rect(surf, (16, 20, 28), (8, ty - 8, 56, 16), border_radius=4)
        pygame.draw.rect(surf, (40, 50, 68), (8, ty - 8, 56, 16), 1, border_radius=4)
        # Roda pemandu (Road wheels) & track pins
        for tx in range(14, 62, 8):
            pygame.draw.circle(surf, (30, 38, 52), (tx, ty), 5)
            pygame.draw.circle(surf, (60, 75, 95), (tx, ty), 3)
            pygame.draw.circle(surf, (120, 140, 170), (tx, ty), 1)

    # 3. Sasis Bodi Utama (Heavy Armored Chassis #1E293B)
    chassis_pts = [
        (cx + 24, cy),
        (cx + 16, cy - 20),
        (cx - 18, cy - 22),
        (cx - 26, cy - 12),
        (cx - 26, cy + 12),
        (cx - 18, cy + 22),
        (cx + 16, cy + 20)
    ]
    pygame.draw.polygon(surf, (30, 41, 59), chassis_pts)
    pygame.draw.polygon(surf, (0, 229, 255), chassis_pts, 2)

    # Pelat baja komposit sekunder (#334155)
    plate_pts = [
        (cx + 16, cy),
        (cx + 10, cy - 14),
        (cx - 12, cy - 15),
        (cx - 18, cy - 8),
        (cx - 18, cy + 8),
        (cx - 12, cy + 15),
        (cx + 10, cy + 14)
    ]
    pygame.draw.polygon(surf, (51, 65, 85), plate_pts)
    pygame.draw.polygon(surf, (90, 115, 145), plate_pts, 1)

    # Nozzle pendorong belakang ganda
    for ny in [cy - 10, cy + 10]:
        pygame.draw.rect(surf, (15, 20, 30), (cx - 30, ny - 4, 8, 8), border_radius=2)
        pygame.draw.rect(surf, (0, 229, 255), (cx - 30, ny - 4, 8, 8), 1, border_radius=2)
        pygame.draw.circle(surf, (0, 240, 255), (cx - 26, ny), 2)

    # 4. Moncong Meriam Ganda (Dual Heavy Cannons) menghadap ke kanan (0 radian)
    for by in [cy - 8, cy + 8]:
        # Laras meriam baja padat
        pygame.draw.rect(surf, (45, 58, 78), (cx + 4, by - 4, 32, 8), border_radius=2)
        pygame.draw.rect(surf, (0, 229, 255), (cx + 4, by - 4, 32, 8), 1, border_radius=2)
        # Muzzle brake tebal ujung meriam
        pygame.draw.rect(surf, (70, 95, 125), (cx + 34, by - 5, 5, 10), border_radius=1)
        pygame.draw.rect(surf, (255, 255, 255), (cx + 36, by - 3, 2, 6))

    # 5. Kubah Kokpit Pusat (Command Turret)
    pygame.draw.circle(surf, (22, 30, 46), (cx + 4, cy), 13)
    pygame.draw.circle(surf, (0, 229, 255), (cx + 4, cy), 13, 2)

    # Visor Kaca Heksagonal Cyan Neon
    visor_pts = [
        (cx + 14, cy),
        (cx + 7, cy - 6),
        (cx + 1, cy - 5),
        (cx + 1, cy + 5),
        (cx + 7, cy + 6)
    ]
    pygame.draw.polygon(surf, (0, 245, 255), visor_pts)
    pygame.draw.polygon(surf, (255, 255, 255), visor_pts, 1)
    pygame.draw.circle(surf, (255, 255, 255), (cx + 6, cy), 2)

    path = os.path.join(OUTPUT_DIR, "player_mech.png")
    pygame.image.save(surf, path)
    print(f"  [+] Generated High-Res Player Mech: {path}")


def generate_highres_enemy_scout():
    """Menghasilkan enemy_scout.png (40x40): Drone alien bio-chitin segitiga menyeramkan."""
    size = 40
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    pygame.draw.ellipse(surf, (0, 0, 0, 110), (4, 26, 32, 12))

    # Sayap Chitin samping bersudut tajam
    wing_l = [(cx + 15, cy), (cx - 14, cy - 15), (cx - 5, cy)]
    wing_r = [(cx + 15, cy), (cx - 14, cy + 15), (cx - 5, cy)]
    pygame.draw.polygon(surf, (234, 88, 12), wing_l)
    pygame.draw.polygon(surf, (234, 88, 12), wing_r)
    pygame.draw.polygon(surf, (251, 146, 60), wing_l, 1)
    pygame.draw.polygon(surf, (251, 146, 60), wing_r, 1)

    # Bodi segitiga delta padat merah darah (#991B1B)
    body_pts = [
        (cx + 17, cy),
        (cx - 10, cy - 10),
        (cx - 5, cy),
        (cx - 10, cy + 10)
    ]
    pygame.draw.polygon(surf, (153, 27, 27), body_pts)
    pygame.draw.polygon(surf, (239, 68, 68), body_pts, 2)

    # Inti plasma merah menyala tajam
    pygame.draw.circle(surf, (239, 68, 68), (cx, cy), 5)
    pygame.draw.circle(surf, (255, 220, 50), (cx, cy), 2)

    path = os.path.join(OUTPUT_DIR, "enemy_scout.png")
    pygame.image.save(surf, path)
    print(f"  [+] Generated High-Res Enemy Scout: {path}")


def generate_highres_enemy_brute():
    """Menghasilkan enemy_brute.png (64x64): Alien mech lapis baja berat ungu-merah."""
    size = 64
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    pygame.draw.ellipse(surf, (0, 0, 0, 130), (6, 44, 52, 16))

    # Bodi heksagonal oktagon tebal (#581C87)
    r = 24
    body_pts = []
    for i in range(8):
        ang = (i * math.pi / 4.0) + (math.pi / 8.0)
        body_pts.append((cx + int(r * math.cos(ang)), cy + int(r * math.sin(ang))))

    pygame.draw.polygon(surf, (45, 12, 60), body_pts)
    pygame.draw.polygon(surf, (168, 85, 247), body_pts, 3)

    # Pelat perisai ganda baji depan
    shield_pts = [
        (cx + 14, cy - 16),
        (cx + 28, cy - 9),
        (cx + 28, cy + 9),
        (cx + 14, cy + 16)
    ]
    pygame.draw.polygon(surf, (185, 28, 28), shield_pts)
    pygame.draw.polygon(surf, (239, 68, 68), shield_pts, 2)

    # Capit sabit tajam merah darah
    claw_l = [(cx + 6, cy - 12), (cx + 22, cy - 26), (cx - 2, cy - 16)]
    claw_r = [(cx + 6, cy + 12), (cx + 22, cy + 26), (cx - 2, cy + 16)]
    pygame.draw.polygon(surf, (220, 38, 38), claw_l)
    pygame.draw.polygon(surf, (220, 38, 38), claw_r)
    pygame.draw.polygon(surf, (255, 255, 255), claw_l, 1)
    pygame.draw.polygon(surf, (255, 255, 255), claw_r, 1)

    # Reaktor fusi ungu-merah membara
    pygame.draw.circle(surf, (20, 5, 25), (cx, cy), 11)
    pygame.draw.circle(surf, (217, 70, 239), (cx, cy), 8)
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy), 4)

    path = os.path.join(OUTPUT_DIR, "enemy_brute.png")
    pygame.image.save(surf, path)
    print(f"  [+] Generated High-Res Enemy Brute: {path}")


def generate_highres_enemy_boss():
    """Menghasilkan enemy_boss.png (96x96): Mothership drone alien raksasa."""
    size = 96
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    pygame.draw.ellipse(surf, (0, 0, 0, 140), (8, 64, 80, 24))

    r = 38
    pts = []
    for i in range(12):
        ang = (i * math.pi / 6.0)
        arm_r = r if i % 2 == 0 else r * 0.78
        pts.append((cx + int(arm_r * math.cos(ang)), cy + int(arm_r * math.sin(ang))))

    pygame.draw.polygon(surf, (30, 10, 18), pts)
    pygame.draw.polygon(surf, (220, 38, 38), pts, 3)

    pygame.draw.circle(surf, (50, 15, 28), (cx, cy), 24)
    pygame.draw.circle(surf, (244, 63, 94), (cx, cy), 24, 2)

    for ang_deg in range(0, 360, 45):
        rad = math.radians(ang_deg)
        px = cx + int(32 * math.cos(rad))
        py = cy + int(32 * math.sin(rad))
        pygame.draw.circle(surf, (255, 20, 147), (px, py), 4)
        pygame.draw.circle(surf, (255, 255, 255), (px, py), 2)

    pygame.draw.circle(surf, (15, 5, 10), (cx, cy), 15)
    pygame.draw.circle(surf, (239, 68, 68), (cx, cy), 12)
    pygame.draw.circle(surf, (255, 220, 50), (cx, cy), 7)
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy), 3)

    path = os.path.join(OUTPUT_DIR, "enemy_boss.png")
    pygame.image.save(surf, path)
    print(f"  [+] Generated High-Res Enemy Boss: {path}")


def main():
    print("==================================================")
    print("MECH PROTOCOL: ASSET DOWNLOADER & RASTERIZER")
    print("==================================================")

    # 1. Coba download aset remote
    downloaded_all = True
    for filename, urls in REMOTE_SPRITES.items():
        dest = os.path.join(OUTPUT_DIR, filename)
        success = False
        for url in urls:
            print(f"[*] Trying to download {filename} from: {url} ...")
            if download_file(url, dest):
                print(f"  [+] Successfully downloaded: {dest}")
                success = True
                break
        if not success:
            downloaded_all = False

    # 2. Jika ada download yang gagal atau offline, gunakan High-Res Generator
    if not downloaded_all:
        print("\n[*] Running High-Resolution Procedural Fallback Engine...")
        generate_highres_player_mech()
        generate_highres_enemy_scout()
        generate_highres_enemy_brute()
        generate_highres_enemy_boss()
    else:
        print("\n[+] All remote sprites downloaded successfully!")

    print("==================================================")
    print(f"ASSET VERIFICATION COMPLETE: {OUTPUT_DIR}")
    print("==================================================")


if __name__ == "__main__":
    main()
