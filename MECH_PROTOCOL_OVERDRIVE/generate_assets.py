"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - PROFESSIONAL ASSET GENERATOR
=============================================================================
Menghasilkan aset grafis berkualitas tinggi (.PNG) secara mandiri ke dalam
folder 'assets/images/' untuk tema Sci-Fi Cyberpunk Vampire Survivors:
1. floor_tile.png (128x128): Pelat baja modular metalik dengan bevel & rivet.
2. player_mech.png (64x64): Mech tempur padat, crawler treads, & dual cannons.
3. enemy_scout.png (32x32): Drone penyergap segitiga tajam oranye-merah.
4. enemy_brute.png (56x56): Alien mech lapis baja tebal ungu-merah darah.
5. enemy_boss.png (96x96): Flagship induk alien raksasa dengan reaktor fusi.
6. gem_blue.png (16x16), gem_green.png (20x20), gem_gold.png (24x24): EXP Cores.
7. bullet_laser.png (28x10): Proyektil laser berinti putih panas & pendar cyan.
8. particle_glow.png (32x32): Radial alpha glow untuk ledakan & aura.
9. supply_crate.png (36x36): Peti pasokan emas dengan kunci cybernetic.
=============================================================================
"""

import os
import math
import pygame

# Gunakan dummy driver agar bisa dijalankan di lingkungan headless/CLI
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

pygame.init()

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def draw_radial_glow(surface, center, max_radius, color, max_alpha=160):
    """Menggambar gradasi radial melingkar halus dengan alpha falloff kuadrat."""
    cx, cy = center
    steps = int(max_radius)
    for r in range(steps, 0, -1):
        fraction = r / max_radius
        # Falloff kuadrat halus
        alpha = int(max_alpha * (1.0 - fraction) ** 1.8)
        if alpha > 0:
            glow_surf = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*color[:3], alpha), (r, r), r)
            surface.blit(glow_surf, (cx - r, cy - r), special_flags=pygame.BLEND_ALPHA_SDL2)


def generate_floor_tile():
    """Menghasilkan floor_tile.png (128x128): Pelat baja modular metalik."""
    size = 128
    surf = pygame.Surface((size, size))
    # Warna dasar pelat baja metalik gelap
    surf.fill((14, 19, 30))

    # Pola tekstur pelat bersilangan halus
    for y in range(0, size, 4):
        tint = (16, 22, 34) if (y // 4) % 2 == 0 else (12, 17, 28)
        pygame.draw.line(surf, tint, (0, y), (size, y))

    # Garis alur panel modular sekunder
    pygame.draw.rect(surf, (22, 30, 46), (8, 8, size - 16, size - 16), 1)
    pygame.draw.rect(surf, (28, 38, 58), (12, 12, size - 24, size - 24))

    # Bevel 3D highlights & shadows pada tepi dalam pelat
    pygame.draw.line(surf, (45, 60, 88), (12, 12), (size - 13, 12), 1)
    pygame.draw.line(surf, (45, 60, 88), (12, 12), (12, size - 13), 1)
    pygame.draw.line(surf, (8, 12, 20), (size - 13, 12), (size - 13, size - 13), 1)
    pygame.draw.line(surf, (8, 12, 20), (12, size - 13), (size - 13, size - 13), 1)

    # Garis sambungan luar (Outer seam)
    pygame.draw.rect(surf, (34, 46, 70), (0, 0, size, size), 2)
    pygame.draw.rect(surf, (8, 11, 18), (1, 1, size - 2, size - 2), 1)

    # Aksen baut baja (Rivets) di sudut pelat
    rivet_coords = [(6, 6), (size - 7, 6), (6, size - 7), (size - 7, size - 7)]
    for rx, ry in rivet_coords:
        pygame.draw.circle(surf, (8, 12, 20), (rx, ry), 4)
        pygame.draw.circle(surf, (70, 90, 125), (rx, ry), 3)
        pygame.draw.circle(surf, (160, 185, 220), (rx - 1, ry - 1), 1)

    # Aksen ventilasi pendingin tengah atau chevron lantai
    vent_w, vent_h = 48, 6
    for vy in [size // 2 - 12, size // 2, size // 2 + 12]:
        pygame.draw.rect(surf, (10, 14, 22), (size // 2 - vent_w // 2, vy - vent_h // 2, vent_w, vent_h))
        pygame.draw.line(surf, (0, 229, 255), (size // 2 - vent_w // 2, vy), (size // 2 - vent_w // 2 + 6, vy), 2)
        pygame.draw.line(surf, (0, 229, 255), (size // 2 + vent_w // 2 - 6, vy), (size // 2 + vent_w // 2, vy), 2)

    path = os.path.join(OUTPUT_DIR, "floor_tile.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_player_mech():
    """Menghasilkan player_mech.png (64x64): Sprite Mech tempur lapis baja."""
    size = 64
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    # 1. Bayangan dasar oval lembut
    shadow_surf = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow_surf, (0, 0, 0, 120), (4, 12, 56, 40))
    surf.blit(shadow_surf, (0, 0))

    # 2. Roda Rantai Samping (Crawler Treads Kiri & Kanan)
    for ty in [10, 54]:
        # Bodi rantai tank
        pygame.draw.rect(surf, (20, 24, 32), (10, ty - 6, 44, 12), border_radius=3)
        pygame.draw.rect(surf, (45, 55, 72), (10, ty - 6, 44, 12), 1, border_radius=3)
        # Gerigi sprocket roda
        for tx in range(14, 52, 6):
            pygame.draw.line(surf, (70, 84, 105), (tx, ty - 5), (tx, ty + 5), 2)

    # 3. Armored Hull Bodi Utama (Solid Steel Blue #1E293B)
    hull_pts = [
        (cx + 20, cy),
        (cx + 12, cy - 16),
        (cx - 14, cy - 18),
        (cx - 20, cy - 10),
        (cx - 20, cy + 10),
        (cx - 14, cy + 18),
        (cx + 12, cy + 16)
    ]
    pygame.draw.polygon(surf, (30, 41, 59), hull_pts)
    pygame.draw.polygon(surf, (0, 229, 255), hull_pts, 2)

    # Pelat lapis baja sekunder
    inner_pts = [
        (cx + 14, cy),
        (cx + 8, cy - 11),
        (cx - 10, cy - 12),
        (cx - 14, cy - 6),
        (cx - 14, cy + 6),
        (cx - 10, cy + 12),
        (cx + 8, cy + 11)
    ]
    pygame.draw.polygon(surf, (51, 65, 85), inner_pts)
    pygame.draw.polygon(surf, (80, 105, 140), inner_pts, 1)

    # Nozzle pendorong belakang
    for ny in [cy - 8, cy + 8]:
        pygame.draw.rect(surf, (15, 20, 30), (cx - 24, ny - 3, 6, 6))
        pygame.draw.rect(surf, (0, 229, 255), (cx - 24, ny - 3, 6, 6), 1)
        pygame.draw.circle(surf, (0, 240, 255), (cx - 21, ny), 1)

    # 4. Moncong Meriam Ganda (Dual Heavy Cannons) menghadap ke kanan (0 radian)
    for by in [cy - 6, cy + 6]:
        # Laras meriam tebal
        pygame.draw.rect(surf, (45, 55, 75), (cx + 2, by - 3, 26, 6), border_radius=2)
        pygame.draw.rect(surf, (0, 229, 255), (cx + 2, by - 3, 26, 6), 1, border_radius=2)
        # Muzzle brake ujung
        pygame.draw.rect(surf, (70, 90, 120), (cx + 26, by - 4, 4, 8))
        pygame.draw.rect(surf, (255, 255, 255), (cx + 28, by - 2, 2, 4))

    # 5. Kubah Kokpit Pusat (Command Cockpit Visor)
    pygame.draw.circle(surf, (20, 28, 42), (cx + 2, cy), 10)
    pygame.draw.circle(surf, (0, 229, 255), (cx + 2, cy), 10, 2)

    # Kaca Visor Neon Cyan Hexagonal
    visor_pts = [
        (cx + 9, cy),
        (cx + 4, cy - 4),
        (cx, cy - 4),
        (cx, cy + 4),
        (cx + 4, cy + 4)
    ]
    pygame.draw.polygon(surf, (0, 245, 255), visor_pts)
    pygame.draw.polygon(surf, (255, 255, 255), visor_pts, 1)
    pygame.draw.circle(surf, (255, 255, 255), (cx + 4, cy), 2)

    path = os.path.join(OUTPUT_DIR, "player_mech.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_enemy_scout():
    """Menghasilkan enemy_scout.png (32x32): Drone segitiga tajam oranye-merah."""
    size = 32
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    # Bayangan
    pygame.draw.ellipse(surf, (0, 0, 0, 100), (2, 20, 28, 10))

    # Sayap Chitin samping
    wing_l = [(cx + 12, cy), (cx - 10, cy - 12), (cx - 4, cy)]
    wing_r = [(cx + 12, cy), (cx - 10, cy + 12), (cx - 4, cy)]
    pygame.draw.polygon(surf, (234, 88, 12), wing_l)
    pygame.draw.polygon(surf, (234, 88, 12), wing_r)
    pygame.draw.polygon(surf, (251, 146, 60), wing_l, 1)
    pygame.draw.polygon(surf, (251, 146, 60), wing_r, 1)

    # Bodi segitiga delta padat gelap
    body_pts = [
        (cx + 14, cy),
        (cx - 8, cy - 8),
        (cx - 4, cy),
        (cx - 8, cy + 8)
    ]
    pygame.draw.polygon(surf, (67, 20, 7), body_pts)
    pygame.draw.polygon(surf, (239, 68, 68), body_pts, 2)

    # Inti plasma merah membara di tengah
    pygame.draw.circle(surf, (239, 68, 68), (cx, cy), 4)
    pygame.draw.circle(surf, (255, 220, 50), (cx, cy), 2)

    path = os.path.join(OUTPUT_DIR, "enemy_scout.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_enemy_brute():
    """Menghasilkan enemy_brute.png (56x56): Alien mech lapis baja tebal ungu-merah."""
    size = 56
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    # Bayangan
    pygame.draw.ellipse(surf, (0, 0, 0, 120), (6, 38, 44, 14))

    # Bentuk oktagon bodi kokoh
    r = 20
    body_pts = []
    for i in range(8):
        ang = (i * math.pi / 4.0) + (math.pi / 8.0)
        body_pts.append((cx + int(r * math.cos(ang)), cy + int(r * math.sin(ang))))

    pygame.draw.polygon(surf, (45, 12, 60), body_pts)
    pygame.draw.polygon(surf, (168, 85, 247), body_pts, 3)

    # Baji perisai depan merah darah
    shield_pts = [
        (cx + 12, cy - 14),
        (cx + 24, cy - 8),
        (cx + 24, cy + 8),
        (cx + 12, cy + 14)
    ]
    pygame.draw.polygon(surf, (185, 28, 28), shield_pts)
    pygame.draw.polygon(surf, (239, 68, 68), shield_pts, 2)

    # Capit sabit samping mantis
    claw_l = [(cx + 4, cy - 10), (cx + 18, cy - 22), (cx - 2, cy - 14)]
    claw_r = [(cx + 4, cy + 10), (cx + 18, cy + 22), (cx - 2, cy + 14)]
    pygame.draw.polygon(surf, (220, 38, 38), claw_l)
    pygame.draw.polygon(surf, (220, 38, 38), claw_r)
    pygame.draw.polygon(surf, (255, 255, 255), claw_l, 1)
    pygame.draw.polygon(surf, (255, 255, 255), claw_r, 1)

    # Inti reaktor ungu-merah membara
    pygame.draw.circle(surf, (20, 5, 25), (cx, cy), 9)
    pygame.draw.circle(surf, (217, 70, 239), (cx, cy), 7)
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy), 3)

    path = os.path.join(OUTPUT_DIR, "enemy_brute.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_enemy_boss():
    """Menghasilkan enemy_boss.png (96x96): Flagship induk alien raksasa."""
    size = 96
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    # Bayangan
    pygame.draw.ellipse(surf, (0, 0, 0, 140), (8, 64, 80, 24))

    # Lambung luar roda gigi heksagonal obsidian
    r = 38
    pts = []
    for i in range(12):
        ang = (i * math.pi / 6.0)
        arm_r = r if i % 2 == 0 else r * 0.78
        pts.append((cx + int(arm_r * math.cos(ang)), cy + int(arm_r * math.sin(ang))))

    pygame.draw.polygon(surf, (30, 10, 18), pts)
    pygame.draw.polygon(surf, (220, 38, 38), pts, 3)

    # Pelat armor tengah
    pygame.draw.circle(surf, (50, 15, 28), (cx, cy), 24)
    pygame.draw.circle(surf, (244, 63, 94), (cx, cy), 24, 2)

    # Cincin perisai energi berputar
    for ang_deg in range(0, 360, 45):
        rad = math.radians(ang_deg)
        px = cx + int(32 * math.cos(rad))
        py = cy + int(32 * math.sin(rad))
        pygame.draw.circle(surf, (255, 20, 147), (px, py), 4)
        pygame.draw.circle(surf, (255, 255, 255), (px, py), 2)

    # Inti reaktor fusi masif
    pygame.draw.circle(surf, (15, 5, 10), (cx, cy), 15)
    pygame.draw.circle(surf, (239, 68, 68), (cx, cy), 12)
    pygame.draw.circle(surf, (255, 220, 50), (cx, cy), 7)
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy), 3)

    path = os.path.join(OUTPUT_DIR, "enemy_boss.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_exp_gem(filename, size, base_color, inner_color):
    """Menghasilkan kristal intan EXP gem bercahaya dengan pendar."""
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2
    r = size // 2 - 2

    # Poligon intan (Diamond Rhombus)
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]

    # Pendar luar halus
    glow_surf = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.polygon(glow_surf, (*base_color[:3], 90), pts)
    surf.blit(glow_surf, (0, 0))

    # Bodi intan padat
    pygame.draw.polygon(surf, base_color, pts)
    pygame.draw.polygon(surf, (255, 255, 255), pts, 1)

    # Inti intan dalam
    in_r = max(2, r - 3)
    in_pts = [(cx, cy - in_r), (cx + in_r, cy), (cx, cy + in_r), (cx - in_r, cy)]
    pygame.draw.polygon(surf, inner_color, in_pts)
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy), max(1, in_r // 2))

    path = os.path.join(OUTPUT_DIR, filename)
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_bullet_laser():
    """Menghasilkan bullet_laser.png (28x10): Proyektil plasma energi solid."""
    w, h = 28, 10
    surf = pygame.Surface((w, h), pygame.SRCALPHA)

    # Pendar luar cyan
    pygame.draw.ellipse(surf, (0, 229, 255, 120), (0, 0, w, h))
    # Lapisan tengah cyan terang
    pygame.draw.ellipse(surf, (0, 245, 255, 210), (2, 2, w - 4, h - 4))
    # Inti putih panas terang
    pygame.draw.ellipse(surf, (255, 255, 255), (6, 3, w - 12, h - 6))

    path = os.path.join(OUTPUT_DIR, "bullet_laser.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_particle_glow():
    """Menghasilkan particle_glow.png (32x32): Radial gradient alpha glow."""
    size = 32
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    draw_radial_glow(surf, (size // 2, size // 2), size // 2, (0, 229, 255), max_alpha=180)

    path = os.path.join(OUTPUT_DIR, "particle_glow.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def generate_supply_crate():
    """Menghasilkan supply_crate.png (36x36): Peti pasokan emas dengan kunci neon."""
    size = 36
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    cx, cy = size // 2, size // 2

    # Bayangan
    pygame.draw.ellipse(surf, (0, 0, 0, 110), (2, 24, 32, 10))

    # Bodi peti logam emas padat
    pygame.draw.rect(surf, (180, 120, 20), (4, 6, 28, 24), border_radius=4)
    pygame.draw.rect(surf, (255, 215, 0), (4, 6, 28, 24), 2, border_radius=4)

    # Bevel tutup atas peti
    pygame.draw.rect(surf, (245, 180, 40), (4, 6, 28, 8), border_radius=3)
    pygame.draw.line(surf, (255, 245, 180), (6, 7), (30, 7), 1)

    # Sabuk pengikat baja vertikal
    for bx in [10, 24]:
        pygame.draw.rect(surf, (45, 55, 75), (bx, 6, 4, 24))
        pygame.draw.rect(surf, (100, 125, 160), (bx, 6, 4, 24), 1)

    # Kunci sensor cybernetic cyan di tengah
    pygame.draw.circle(surf, (15, 25, 40), (cx, cy + 2), 6)
    pygame.draw.circle(surf, (0, 229, 255), (cx, cy + 2), 5, 1)
    pygame.draw.circle(surf, (0, 245, 255), (cx, cy + 2), 3)
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy + 2), 1)

    path = os.path.join(OUTPUT_DIR, "supply_crate.png")
    pygame.image.save(surf, path)
    print(f"  [+] Created: {path}")


def main():
    print("==================================================")
    print("MECH PROTOCOL: ASSET GENERATOR v2.0 (SCI-FI VS)")
    print("==================================================")
    generate_floor_tile()
    generate_player_mech()
    generate_enemy_scout()
    generate_enemy_brute()
    generate_enemy_boss()
    generate_exp_gem("gem_blue.png", 16, (0, 180, 255), (180, 240, 255))
    generate_exp_gem("gem_green.png", 20, (16, 185, 129), (167, 243, 208))
    generate_exp_gem("gem_gold.png", 24, (245, 158, 11), (254, 240, 138))
    generate_bullet_laser()
    generate_particle_glow()
    generate_supply_crate()
    print("==================================================")
    print(f"ALL ASSETS SUCCESSFULLY GENERATED TO: {OUTPUT_DIR}")
    print("==================================================")


if __name__ == "__main__":
    main()
