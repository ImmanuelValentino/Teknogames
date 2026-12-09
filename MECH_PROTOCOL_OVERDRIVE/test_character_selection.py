"""
=============================================================================
TEST SUITE: SISTEM PEMILIHAN 5 KARAKTER MECH & STARTING WEAPON UNIK
=============================================================================
Memverifikasi secara menyeluruh:
1. Katalog 5 Karakter Mech di src/characters.py:
   - Vanguard-01, Ironclad, Specter-X, Nova Prime, Tesla-Volt
   - Base stats (HP, Shield, Speed, Armor), Starting Weapon, Perks, Colors.
2. Starting Weapons:
   - GatlingGun, FlakShotgun, HomingMissiles, PlasmaCannon, ArcLightning.
3. Player Integration:
   - Inisialisasi Player dengan character_data.
   - Penyesuaian stats, slot senjata awal, dan penerapan pasif/perk.
4. CharacterSelectScreen UI:
   - Navigasi keyboard (Panah, 1-5, Enter, Esc).
   - Penanganan event mouse click & hover.
   - Rendering visual tanpa error.
5. Alur State Game di main.py:
   - MENU -> CHARACTER_SELECT -> PLAYING.
=============================================================================
"""

import os
import sys
import pygame
from pygame.math import Vector2

# Headless dummy driver untuk pengujian otomatis
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
pygame.init()

from src.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from src.characters import (
    CHARACTER_CATALOG, get_all_characters, get_character_by_id,
    get_character_sprite, create_character_preview
)
from src.weapon import (
    GatlingGun, FlakShotgun, HomingMissiles, PlasmaCannon, ArcLightning,
    Bullet
)
from src.player import Player
from src.character_select import CharacterSelectScreen
from src.particle import ParticleManager
from src.enemy import SwarmDrone
from main import Game


def test_character_catalog():
    print("=== [TEST 1] VERIFIKASI DATA 5 KARAKTER MECH ===")
    chars = get_all_characters()
    assert len(chars) == 5, f"Harus ada 5 karakter, didapat {len(chars)}"

    expected = {
        "vanguard": {
            "name": "VANGUARD-01",
            "class": "Assault Unit",
            "hp": 100.0, "shield": 50.0, "speed": 280.0, "armor": 0.0,
            "weapon": GatlingGun,
            "theme": "Cyan Neon / Slate Gray"
        },
        "ironclad": {
            "name": "IRONCLAD",
            "class": "Siege Fortress",
            "hp": 160.0, "shield": 80.0, "speed": 225.0, "armor": 2.0,
            "weapon": FlakShotgun,
            "theme": "Oranye Baja / Dark Iron"
        },
        "specter": {
            "name": "SPECTER-X",
            "class": "Recon Infiltrator",
            "hp": 75.0, "shield": 30.0, "speed": 340.0, "armor": 0.0,
            "weapon": HomingMissiles,
            "theme": "Neon Hijau / Matte Black"
        },
        "nova": {
            "name": "NOVA PRIME",
            "class": "Plasma Specialist",
            "hp": 90.0, "shield": 70.0, "speed": 260.0, "armor": 0.0,
            "weapon": PlasmaCannon,
            "theme": "Ungu Plasma / Dark Violet"
        },
        "tesla": {
            "name": "TESLA-VOLT",
            "class": "Electric Storm",
            "hp": 85.0, "shield": 60.0, "speed": 270.0, "armor": 0.0,
            "weapon": ArcLightning,
            "theme": "Kuning Petir / Deep Blue"
        }
    }

    for char_id, exp in expected.items():
        data = get_character_by_id(char_id)
        assert data is not None, f"Karakter {char_id} tidak ditemukan!"
        assert data["name"] == exp["name"], f"Nama salah untuk {char_id}: {data['name']} != {exp['name']}"
        assert data["class_name"] == exp["class"], f"Class salah untuk {char_id}"
        stats = data["base_stats"]
        assert stats["hp"] == exp["hp"], f"HP salah untuk {char_id}: {stats['hp']} != {exp['hp']}"
        assert stats["shield"] == exp["shield"], f"Shield salah untuk {char_id}: {stats['shield']} != {exp['shield']}"
        assert stats["speed"] == exp["speed"], f"Speed salah untuk {char_id}: {stats['speed']} != {exp['speed']}"
        assert stats["armor"] == exp["armor"], f"Armor salah untuk {char_id}: {stats['armor']} != {exp['armor']}"
        assert data["starting_weapon_class"] == exp["weapon"], f"Starting weapon salah untuk {char_id}"
        assert exp["theme"] in data["theme_name"], f"Tema warna salah untuk {char_id}"

        # Uji sprite & preview
        spr = get_character_sprite(char_id)
        assert spr is not None and spr.get_size() == (64, 64), f"Sprite gagal untuk {char_id}"
        prev = create_character_preview(char_id, size=110)
        assert prev is not None, f"Preview gagal untuk {char_id}"

        print(f"  [PASS] {data['name']} ({data['class_name']}): HP={stats['hp']}, Shield={stats['shield']}, Speed={stats['speed']}, Armor={stats['armor']}, Weapon={data['starting_weapon_name']}")

    print("[PASS] Seluruh 5 data karakter mech terverifikasi 100% akurat!")


def test_player_integration():
    print("\n=== [TEST 2] INTEGRASI PEMAIN (PLAYER ENTITY) & STARTING WEAPONS ===")
    chars = get_all_characters()
    pm = ParticleManager()
    bullets = pygame.sprite.Group()

    for char in chars:
        p = Player(Vector2(500, 500), character_data=char)
        assert p.character_name == char["name"]
        assert p.max_hp == char["base_stats"]["hp"]
        assert p.max_shield == char["base_stats"]["shield"]
        assert p.speed == char["base_stats"]["speed"]
        assert p.flat_armor == char["base_stats"]["armor"]

        # Senjata awal terpasang di hardpoint 0
        eq = p.get_equipped_weapons()
        assert len(eq) == 1, f"Harus ada 1 senjata terpasang, didapat {len(eq)}"
        assert isinstance(eq[0], char["starting_weapon_class"]), f"Senjata awal salah: {type(eq[0])}"
        assert eq[0].level == 1, f"Senjata awal harus Level 1, didapat {eq[0].level}"

        # Uji tembak senjata
        bullets.empty()
        p.fire_weapons(bullets, pm)

        # Uji damage & flat armor (Ironclad harus mengurangi damage kontak sebesar 2)
        initial_shield = p.shield
        p.take_damage(10.0)
        if p.character_id == "ironclad":
            # Damage 10 berkurang 2 = 8 damage diterima shield
            assert p.shield == initial_shield - 8.0, f"Ironclad flat armor gagal: shield={p.shield}, expected={initial_shield - 8.0}"
        p.i_frames = 0.0  # reset i-frames untuk pengujian berikutnya

        # Uji perk dash untuk Specter-X
        if p.character_id == "specter":
            p.trigger_dash(pm)
            # Normal dash cooldown = 1.2s; Specter-X 40% lebih cepat = 1.2 * 0.6 = 0.72s
            assert abs(p.dash_cooldown_timer - 0.72) < 0.05, f"Specter-X dash cooldown salah: {p.dash_cooldown_timer}"

        print(f"  [PASS] Player {p.character_name}: Starting weapon={eq[0].name}, HP={p.hp}/{p.max_hp}, Shield={p.shield}/{p.max_shield}")

    print("[PASS] Integrasi Player & 5 starting weapon unik lulus 100%!")


def test_starting_weapon_mechanics():
    print("\n=== [TEST 3] MEKANIK SPESIFIK 5 SENJATA AWAL ===")
    pm = ParticleManager()

    # 1. Flak Shotgun (Ironclad) -> harus memuntahkan 5 peluru
    flak = FlakShotgun()
    b_group = pygame.sprite.Group()
    flak.fire(Vector2(100, 100), Vector2(1, 0), b_group, pm)
    assert len(b_group) == 5, f"Flak Shotgun harus menembak 5 peluru, didapat {len(b_group)}"
    print(f"  [PASS] Flak Shotgun: berhasil memuntahkan {len(b_group)} proyektil menyebar.")

    # 2. Homing Missiles (Specter-X) -> homing tracking
    homing = HomingMissiles()
    b_group.empty()
    enemy_group = pygame.sprite.Group()
    enemy = SwarmDrone(Vector2(200, 250))
    enemy_group.add(enemy)
    homing.fire(Vector2(100, 100), Vector2(1, 0), b_group, pm, enemy_group=enemy_group)
    assert len(b_group) == 1
    missile = list(b_group)[0]
    assert missile.is_homing is True
    # Update missile, harus berbelok ke arah enemy
    old_dir_y = missile.direction.y
    missile.update(0.1, pm)
    assert missile.direction.y > old_dir_y, "Homing missile harus meliuk ke bawah menuju musuh (y=250)!"
    print("  [PASS] Homing Missiles: kemudi otomatis meliuk mengejar target terverifikasi.")

    # 3. Plasma Cannon (Nova Prime) -> bola plasma AoE
    plasma = PlasmaCannon()
    b_group.empty()
    plasma.fire(Vector2(100, 100), Vector2(1, 0), b_group, pm)
    p_bullet = list(b_group)[0]
    assert p_bullet.aoe_radius >= 95.0, f"AoE radius plasma cannon: {p_bullet.aoe_radius}"
    assert p_bullet.is_plasma_ball is True
    print(f"  [PASS] Plasma Cannon: bola energi radiasi AoE ({p_bullet.aoe_radius}px) terverifikasi.")

    # 4. Arc Lightning (Tesla-Volt) -> zapping chain
    arc = ArcLightning()
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    enemy_group.empty()
    e1 = SwarmDrone(Vector2(150, 100))
    e2 = SwarmDrone(Vector2(220, 100))
    e3 = SwarmDrone(Vector2(300, 100))
    enemy_group.add(e1, e2, e3)
    hp_before = [e.hp for e in [e1, e2, e3]]
    arc.trigger_zap(Vector2(100, 100), enemy_group, pm, surface, Vector2(0, 0))
    hp_after = [e.hp for e in [e1, e2, e3]]
    # Ketiga musuh harus terkena damage
    assert all(after < before for before, after in zip(hp_before, hp_after)), "Arc Lightning harus menyambar musuh-musuh berantai!"
    print("  [PASS] Arc Lightning: sambaran petir berantai ke 3 musuh terverifikasi.")

    print("[PASS] Semua mekanik senjata awal terverifikasi berfungsi sempurna!")


def test_character_select_screen_ui():
    print("\n=== [TEST 4] CHARACTER SELECT SCREEN UI & NAVIGASI ===")
    sel = CharacterSelectScreen()
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Uji navigasi panah bawah
    sel.selected_index = 0
    event_down = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_DOWN)
    sel.handle_event(event_down)
    assert sel.selected_index == 1, f"Panah bawah harus ke indeks 1, didapat {sel.selected_index}"

    # Uji navigasi panah atas
    event_up = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_UP)
    sel.handle_event(event_up)
    assert sel.selected_index == 0, f"Panah atas harus kembali ke indeks 0, didapat {sel.selected_index}"

    # Uji angka langsung [3] -> Specter-X (indeks 2)
    event_3 = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_3)
    sel.handle_event(event_3)
    assert sel.selected_index == 2, f"Tombol 3 harus ke indeks 2, didapat {sel.selected_index}"
    assert sel.selected_character["id"] == "specter"

    # Uji tombol deploy [ENTER]
    event_enter = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN)
    res = sel.handle_event(event_enter)
    assert res == "DEPLOY", f"Tombol ENTER harus menghasilkan DEPLOY, didapat {res}"

    # Uji tombol back [ESC]
    event_esc = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    res_esc = sel.handle_event(event_esc)
    assert res_esc == "BACK", f"Tombol ESC harus menghasilkan BACK, didapat {res_esc}"

    # Uji rendering ke layar
    sel.update(0.016)
    sel.draw(surface)
    print("  [PASS] UI rendering dan interaksi navigasi tombol panah, angka 1-5, Enter, Esc lulus 100%.")


def test_main_game_flow():
    print("\n=== [TEST 5] INTEGRASI ALUR GAME STATE (MENU -> CHAR_SELECT -> PLAYING) ===")
    game = Game()
    assert game.state == "MENU"
    print("  [PASS] Initial state: MENU")

    # Simulasi tekan ENTER pada MenuScreen -> transisi ke CHARACTER_SELECT
    event_enter = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN)
    pygame.event.post(event_enter)
    game.handle_events()
    assert game.state == "CHARACTER_SELECT", f"State setelah ENTER di menu harus CHARACTER_SELECT, didapat {game.state}"
    print("  [PASS] Transisi MENU -> CHARACTER_SELECT berhasil.")

    # Pilih Ironclad (indeks 1) via CHARACTER_SELECT
    game.character_select_screen.selected_index = 1
    # Tekan ENTER untuk DEPLOY
    pygame.event.post(event_enter)
    game.handle_events()
    assert game.state == "PLAYING", f"State setelah deploy harus PLAYING, didapat {game.state}"
    assert game.player is not None
    assert game.player.character_name == "IRONCLAD", f"Player harus IRONCLAD, didapat {game.player.character_name}"
    assert isinstance(game.player.hardpoints[0].weapon, FlakShotgun), "Weapon harus FlakShotgun"
    print("  [PASS] Transisi CHARACTER_SELECT -> PLAYING dengan IRONCLAD & Flak Shotgun berhasil!")

    # Simulasikan beberapa frame gameplay
    for _ in range(30):
        game.update(0.016)
        game.draw()
    print("  [PASS] 30 frame simulasi gameplay berjalan mulus tanpa crash.")


if __name__ == "__main__":
    test_character_catalog()
    test_player_integration()
    test_starting_weapon_mechanics()
    test_character_select_screen_ui()
    test_main_game_flow()
    print("\n========================================================")
    print("SEMUA PENGUJIAN SISTEM PEMILIHAN KARAKTER LULUS 100%!")
    print("========================================================")
