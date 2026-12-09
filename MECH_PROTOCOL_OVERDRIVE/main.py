"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - VAMPIRE SURVIVORS SCI-FI EDITION
=============================================================================
Arsitektur Sistem Utama:
1. Continuous Survival System: Spawner eskalasi waktu nyata dari 00:00 - 15:00.
2. Auto-Attacking System: Bidikan otomatis mengunci musuh terdekat tanpa klik mouse.
3. EXP Gems & Leveling: Mengumpulkan Energy Core untuk membuka modal 3 kartu upgrade.
4. Sinergi & Evolusi Senjata: OVERDRIVE ROTARY dan SUPERNOVA CANNON.
5. Supply Crate: Peti pasokan emas dari musuh Elite (03:00 dan 07:00).
6. Tekstur Profesional: Lantai pelat baja 'floor_tile.png' dan sprite PNG lengkap.
7. Perbaikan Melee Bug: Musuh memberikan damage kontak dengan 0.5s masa kebal.
=============================================================================
"""

import math
import os
import sys
import traceback
import pygame
from pygame.math import Vector2

# Import Modul Internal
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WINDOW_TITLE, FPS,
    ARENA_WIDTH, ARENA_HEIGHT, ARENA_GRID_SIZE,
    COLOR_BG, COLOR_WALL_GLOW, COLOR_CYAN, COLOR_ORANGE, COLOR_YELLOW,
    COLOR_RED, COLOR_WHITE, COLOR_PANEL_BG, COLOR_MAGENTA, COLOR_GREEN,
    IMG_FLOOR
)
from src.sound_fx import audio_service
from src.particle import ParticleManager, Camera
from src.weapon import Bullet, OrbitalBlades, TeslaCoil, safe_normalize
from src.player import Player
from src.enemy import BaseEnemy, EnemyBullet, ExpGem, SupplyCrate, HealthPickup, EliteEnemy, CoinDrop
from src.survival_manager import SurvivalManager
from src.level_up import LevelUpManager, ChestModal
from src.ui import HUD, FloatingTextManager, MenuScreen, GameOverScreen, VictoryScreen, CharacterSelectScreen
from src.characters import get_default_character
from src.save_manager import save_service
from src.maps import MapSelectScreen, MAP_CATALOG
from src.armory_and_quests import ArmoryScreen, QuestsScreen
from src.skin_shop import SkinShopScreen


def dist_to_segment_sq(p: Vector2, a: Vector2, b: Vector2) -> float:
    """
    Menghitung kuadrat jarak terdekat dari titik p ke segmen garis [a, b].
    Digunakan untuk deteksi tabrakan peluru kontinu tanpa risiko tunneling.
    """
    ab = b - a
    ab_len_sq = ab.length_squared()
    if ab_len_sq < 0.0001:
        return (p - a).length_squared()
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab_len_sq))
    closest = a + ab * t
    return (p - closest).length_squared()


class Game:
    """
    Class utama Game Engine yang mengorkestrasi alur permainan,
    sistem continuous survival, level up modal, dan perenderan grafis.
    """

    def __init__(self):
        # 1. Inisialisasi Pygame & Display
        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)
        self.is_fullscreen = False
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True

        # State Permainan: "MENU", "MAP_SELECT", "CHARACTER_SELECT", "ARMORY", "QUESTS", "PLAYING", "LEVEL_UP", "CHEST", "PAUSE", "GAME_OVER", "VICTORY"
        self.state = "MENU"

        # 2. Subsistem Manajer
        self.camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.particle_manager = ParticleManager()
        self.floating_text_manager = FloatingTextManager()
        self.survival_manager = SurvivalManager()
        self.level_up_manager = LevelUpManager()
        self.chest_modal = ChestModal()
        self.hud = HUD()

        # Layar State & Pemilihan Karakter, Peta, Armory, Quests, Skins
        self.menu_screen = MenuScreen()
        self.map_select_screen = MapSelectScreen()
        self.character_select_screen = CharacterSelectScreen()
        self.armory_screen = ArmoryScreen()
        self.quests_screen = QuestsScreen()
        self.skin_shop_screen = SkinShopScreen()
        self.game_over_screen = GameOverScreen()
        self.victory_screen = VictoryScreen()

        self.selected_character = get_default_character()
        self.selected_map_data = MAP_CATALOG["neo_veridia"]
        self.high_score = save_service.data.get("high_score", 0)

        # Fitur Auto-Upgrade (Level-Up otomatis tanpa jeda bertarung)
        self.auto_upgrade_enabled = save_service.data.get("auto_upgrade_enabled", False)

        # Tombol Interaktif Layar Pause
        self.btn_pause_resume = pygame.Rect(SCREEN_WIDTH // 2 - 170, SCREEN_HEIGHT // 2 - 35, 340, 42)
        self.btn_pause_auto_upg = pygame.Rect(SCREEN_WIDTH // 2 - 170, SCREEN_HEIGHT // 2 + 17, 340, 42)
        self.btn_pause_abort = pygame.Rect(SCREEN_WIDTH // 2 - 170, SCREEN_HEIGHT // 2 + 69, 340, 42)

        # 3. Grup Objek Aktif
        self.bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.scraps = pygame.sprite.Group()       # Grup EXP Gems
        self.crates = pygame.sprite.Group()       # Grup Supply Crates
        self.pickups = pygame.sprite.Group()      # Grup Health Pickups
        self.coins_group = pygame.sprite.Group()  # Grup Nano-Coins

        # Statistik Sesi Pertempuran
        self.run_coins_earned = 0
        self.run_elites_killed = 0
        self._run_recorded = False

        # Pemain
        self.player: Player = None
        

        # Tekstur Lantai Arena
        self.floor_tile_img = None
        self._load_floor_texture()

        # Parameter Visual & Gameplay Speed
        self.barrier_pulse = 0.0
        self.vignette_surf = self._create_vignette_surface()
        self.game_speed = 1.0  # Kecepatan permainan: 1.0 (Normal), 2.0 (Fast), 3.0 (Turbo)

    def toggle_fullscreen(self):
        """Mengganti mode tampilan antara Jendela (Windowed) dan Layar Penuh (Fullscreen)."""
        self.is_fullscreen = not self.is_fullscreen
        flags = pygame.FULLSCREEN if self.is_fullscreen else 0
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags)

    def _finish_run(self):
        """Menyimpan statistik pertempuran dan mengklaim koin ke save_data.json."""
        if getattr(self, "_run_recorded", False):
            return
        self._run_recorded = True

        time_surv = getattr(self.survival_manager, "elapsed_time", 0.0)
        kills = getattr(self.survival_manager, "total_enemies_killed", 0)
        elites = getattr(self, "run_elites_killed", 0)
        coins = getattr(self, "run_coins_earned", 0)
        lvl = self.player.level if self.player else 1
        score = (getattr(self.player, "scrap_count", 0) * 10 + kills * 50) if self.player else 0
        if self.state == "VICTORY":
            score += 5000

        save_service.add_coins(coins)
        save_service.record_run_stats(
            kills=kills,
            elites=elites,
            time_survived=time_surv,
            coins_earned=coins,
            max_level=lvl,
            score=score
        )
        if score > self.high_score:
            self.high_score = score

    def _load_floor_texture(self):
        """Memuat tekstur pelat baja 'floor_tile.png' untuk tiling arena."""
        try:
            if os.path.exists(IMG_FLOOR):
                self.floor_tile_img = pygame.image.load(IMG_FLOOR).convert()
        except Exception:
            self.floor_tile_img = None

    def _create_vignette_surface(self) -> pygame.Surface:
        """Membuat lapisan vignette radial gelap untuk nuansa sci-fi sinematik."""
        vignette = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        max_dist = math.sqrt(center[0] ** 2 + center[1] ** 2)

        step_count = 16
        for i in range(step_count):
            fraction = i / step_count
            radius = int(max_dist * (0.55 + 0.45 * fraction))
            alpha = int(140 * (fraction ** 2.0))
            if alpha > 0:
                pygame.draw.rect(vignette, (5, 8, 15, alpha // 3), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        return vignette

    def new_game(self, character_data=None, map_data=None):
        """Mengatur ulang seluruh entitas untuk sesi survival baru dengan karakter & sektor terpilih."""
        self.bullets.empty()
        self.enemy_bullets.empty()
        self.enemies.empty()
        self.scraps.empty()
        self.crates.empty()
        self.pickups.empty()
        self.coins_group.empty()
        self.particle_manager.clear()

        if character_data is not None:
            self.selected_character = character_data
        if map_data is not None:
            self.selected_map_data = map_data

        self.run_coins_earned = 0
        self.run_elites_killed = 0
        self._run_recorded = False

        arena_center = Vector2(ARENA_WIDTH / 2.0, ARENA_HEIGHT / 2.0)
        self.player = Player(arena_center, character_data=self.selected_character)

        self.survival_manager.start_game(self.selected_map_data)
        self.state = "PLAYING"

    def run(self):
        """Game Loop Utama dengan proteksi Crash Logging menyeluruh."""
        try:
            while self.running:
                dt = self.clock.tick(FPS) / 1000.0
                dt = min(dt, 0.05)

                self.handle_events()
                self.update(dt)
                self.draw()

        except Exception as e:
            print("\n" + "=" * 60)
            print("CRITICAL ERROR TERDETEKSI DI GAME LOOP:")
            print("=" * 60)
            traceback.print_exc()

            try:
                with open("crash_log.txt", "w", encoding="utf-8") as f:
                    f.write("MECH PROTOCOL: OVERDRIVE - CRASH LOG\n")
                    f.write("=" * 40 + "\n\n")
                    traceback.print_exc(file=f)
                print("\n[!] Detail error telah disimpan ke file 'crash_log.txt'.")
            except Exception:
                pass

        finally:
            pygame.quit()
            sys.exit()

    def handle_events(self):
        """Memproses antrean input tombol keyboard dan klik mouse."""
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if hasattr(event, "pos"):
                mouse_pos = event.pos

            if event.type == pygame.QUIT:
                self.running = False

            # [F11] Global Fullscreen Toggle
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                self.toggle_fullscreen()

            # Input khusus saat Map Select aktif
            elif self.state == "MAP_SELECT":
                action = self.map_select_screen.handle_event(event)
                if action == "DEPLOY":
                    self.selected_map_data = self.map_select_screen.get_selected_map_data()
                    self.state = "CHARACTER_SELECT"
                elif action == "BACK":
                    self.state = "MENU"

            # Input khusus saat Character Select aktif
            elif self.state == "CHARACTER_SELECT":
                action = self.character_select_screen.handle_event(event)
                if action == "DEPLOY":
                    self.new_game(self.character_select_screen.selected_character, self.selected_map_data)
                elif action == "SKINS":
                    self.state = "SKIN_SHOP"
                elif action == "BACK":
                    self.state = "MAP_SELECT"

            # Input khusus saat Mech Skin Workshop aktif
            elif self.state == "SKIN_SHOP":
                action = self.skin_shop_screen.handle_event(event)
                if action == "BACK":
                    self.state = "MENU"

            # Input khusus saat Hangar Armory aktif
            elif self.state == "ARMORY":
                action = self.armory_screen.handle_event(event)
                if action == "BACK":
                    self.state = "MENU"

            # Input khusus saat Directives (Quests) aktif
            elif self.state == "QUESTS":
                action = self.quests_screen.handle_event(event)
                if action == "BACK":
                    self.state = "MENU"

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state == "PLAYING":
                        self.state = "PAUSE"
                    elif self.state == "PAUSE":
                        self.state = "PLAYING"
                    elif self.state in ["ARMORY", "QUESTS", "MAP_SELECT", "SKIN_SHOP", "GAME_OVER", "VICTORY"]:
                        self.state = "MENU"

                # Kontrol Khusus saat Pause Menu Aktif: [Z] Auto-Upgrade, [M]/[Q] Abort ke Main Menu
                elif self.state == "PAUSE":
                    if event.key == pygame.K_z:
                        self.auto_upgrade_enabled = not self.auto_upgrade_enabled
                        save_service.set("auto_upgrade_enabled", self.auto_upgrade_enabled)
                        audio_service.play("upgrade_select", volume=0.5)
                    elif event.key in [pygame.K_m, pygame.K_q]:
                        self._finish_run()
                        self.state = "MENU"

                # Toggle Cepat Auto-Upgrade saat Bermain [Z]
                elif event.key == pygame.K_z and self.state == "PLAYING":
                    self.auto_upgrade_enabled = not self.auto_upgrade_enabled
                    save_service.set("auto_upgrade_enabled", self.auto_upgrade_enabled)
                    status_str = "ON" if self.auto_upgrade_enabled else "OFF"
                    if self.player:
                        self.floating_text_manager.add_text(self.player.pos, f"AUTO-UPGRADE: {status_str}", color=(255, 215, 0))
                    audio_service.play("upgrade_select", volume=0.5)

                # Input tombol saat Level-Up Modal aktif
                elif self.state == "LEVEL_UP":
                    if self.level_up_manager.handle_key(event.key, self.player):
                        self.state = "PLAYING"

                # Input tombol saat Chest Modal aktif
                elif self.state == "CHEST":
                    if event.key in [pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE]:
                        self.chest_modal.close()
                        self.state = "PLAYING"

                # Fitur Hurry Mode / Speed Multiplier [TAB] (1x -> 2x -> 3x -> 1x)
                elif event.key == pygame.K_TAB:
                    if self.game_speed == 1.0:
                        self.game_speed = 2.0
                    elif self.game_speed == 2.0:
                        self.game_speed = 3.0
                    else:
                        self.game_speed = 1.0
                    audio_service.play("upgrade_select", volume=0.5)

                # Pintasan Menu Utama: [U] Armory, [Q] Quests, [S] Skins
                elif self.state == "MENU":
                    if event.key == pygame.K_u:
                        self.state = "ARMORY"
                    elif event.key == pygame.K_q:
                        self.state = "QUESTS"
                    elif event.key == pygame.K_s:
                        self.state = "SKIN_SHOP"
                    elif event.key in [pygame.K_RETURN, pygame.K_SPACE]:
                        self.state = "MAP_SELECT"

                # Tombol [M] saat Game Over untuk ganti mech
                elif event.key == pygame.K_m and self.state == "GAME_OVER":
                    self.state = "CHARACTER_SELECT"

                # Tombol [R] untuk Restart Ulang Permainan (Sesuai Materi Pertemuan 3)
                elif event.key == pygame.K_r and self.state in ["GAME_OVER", "VICTORY"]:
                    self.new_game(self.selected_character, self.selected_map_data)

                # Overdrive Dash [SPACE] / Konfirmasi
                elif event.key == pygame.K_SPACE:
                    if self.state == "PLAYING" and self.player:
                        self.player.trigger_dash(self.particle_manager, self.enemies)
                    elif self.state in ["GAME_OVER", "VICTORY"]:
                        self.new_game(self.selected_character, self.selected_map_data)

                elif event.key == pygame.K_RETURN:
                    if self.state in ["GAME_OVER", "VICTORY"]:
                        self.new_game(self.selected_character, self.selected_map_data)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.state == "MENU":
                        if self.menu_screen.btn_start.collidepoint(mouse_pos):
                            self.state = "MAP_SELECT"
                        elif self.menu_screen.btn_armory.collidepoint(mouse_pos):
                            self.state = "ARMORY"
                        elif self.menu_screen.btn_quests.collidepoint(mouse_pos):
                            self.state = "QUESTS"
                        elif self.menu_screen.btn_skins.collidepoint(mouse_pos):
                            self.state = "SKIN_SHOP"

                    elif self.state == "LEVEL_UP":
                        if self.level_up_manager.handle_click(mouse_pos, self.player):
                            self.state = "PLAYING"

                    elif self.state == "CHEST":
                        self.chest_modal.close()
                        self.state = "PLAYING"

                    elif self.state == "GAME_OVER":
                        if self.game_over_screen.btn_retry.collidepoint(mouse_pos):
                            self.new_game(self.selected_character, self.selected_map_data)
                        elif self.game_over_screen.btn_select_mech.collidepoint(mouse_pos):
                            self.state = "CHARACTER_SELECT"
                        elif self.game_over_screen.btn_menu.collidepoint(mouse_pos):
                            self.state = "MENU"

                    elif self.state == "VICTORY":
                        if self.victory_screen.btn_retry.collidepoint(mouse_pos):
                            self.new_game(self.selected_character, self.selected_map_data)
                        elif self.victory_screen.btn_menu.collidepoint(mouse_pos):
                            self.state = "MENU"

                    elif self.state == "PAUSE":
                        if self.btn_pause_resume.collidepoint(mouse_pos):
                            self.state = "PLAYING"
                        elif self.btn_pause_auto_upg.collidepoint(mouse_pos):
                            self.auto_upgrade_enabled = not self.auto_upgrade_enabled
                            save_service.set("auto_upgrade_enabled", self.auto_upgrade_enabled)
                            audio_service.play("upgrade_select", volume=0.5)
                        elif self.btn_pause_abort.collidepoint(mouse_pos):
                            self._finish_run()
                            self.state = "MENU"

    def update(self, dt: float):
        """Pembaruan logika sesuai status permainan saat ini."""
        self.barrier_pulse += dt * 4.0
        mouse_pos = pygame.mouse.get_pos()

        if self.state == "MENU":
            self.menu_screen.update(dt)

        elif self.state == "MAP_SELECT":
            self.map_select_screen.update(dt)

        elif self.state == "CHARACTER_SELECT":
            self.character_select_screen.update(dt)

        elif self.state == "SKIN_SHOP":
            self.skin_shop_screen.update(dt)

        elif self.state in ["ARMORY", "QUESTS"]:
            pass

        elif self.state == "LEVEL_UP":
            self.level_up_manager.update(dt, mouse_pos)

        elif self.state == "CHEST":
            self.chest_modal.update(dt)

        elif self.state == "PLAYING":
            effective_dt = dt * self.game_speed
            self._update_gameplay(effective_dt)

    def _update_gameplay(self, dt: float):
        """Logika pertempuran arena aktif bergaya Vampire Survivors."""
        cam_offset = self.camera.get_render_offset()
        mouse_screen = Vector2(pygame.mouse.get_pos())
        mouse_world = self.camera.to_world(mouse_screen)

        # 1. Update Input Pemain & Auto-Targeting Cerdas
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys, mouse_world, enemy_group=self.enemies)
        self.player.update(dt, self.particle_manager)

        # 2. AUTO-ATTACKING VAMPIRE SURVIVORS:
        # Senjata menembak otomatis tanpa perlu menahan klik mouse!
        self.player.fire_weapons(self.bullets, self.particle_manager, self.enemies)

        # Update Senjata Spesial Area / Orbit / Aura / Cryo / Tesla
        for weapon in self.player.get_equipped_weapons():
            if isinstance(weapon, OrbitalBlades):
                weapon.check_enemy_collisions(self.player.pos, self.enemies, self.particle_manager)
            elif isinstance(weapon, TeslaCoil):
                weapon.trigger_zap(self.player.pos, self.enemies, self.particle_manager, self.screen, cam_offset)

        # Proses kematian musuh yang terbunuh oleh Senjata Area/Aura/Orbit/Petir/Dash
        for e in list(self.enemies):
            if e.alive() and e.hp <= 0.0:
                if isinstance(e, EliteEnemy):
                    self.run_elites_killed += 1
                    e.die(self.particle_manager, self.scraps, self.pickups, self.crates, self.coins_group)
                else:
                    e.die(self.particle_manager, self.scraps, self.pickups, None, self.coins_group)
                self.survival_manager.total_enemies_killed += 1

        # 3. Update Peluru Pemain
        for b in list(self.bullets):
            b.update(dt, self.particle_manager)

        # 4. Update Peluru Musuh
        for eb in list(self.enemy_bullets):
            eb.update(dt)

        # 5. Update Continuous Survival Clock & Spawner
        status = self.survival_manager.update(dt, self.enemies, self.player.pos, player_level=self.player.level)
        if status == "VICTORY":
            self._finish_run()
            self.state = "VICTORY"
            return

        for e in list(self.enemies):
            e.update(dt, self.player.pos, self.enemies, self.enemy_bullets, self.particle_manager)

        # 6. Update EXP Gems, Nano-Coins, Peti Pasokan, & Pickups
        for gem in list(self.scraps):
            gem.update(dt, self.player.pos, self.player.pickup_radius)

        for coin in list(self.coins_group):
            coin.update(dt, self.player.pos, self.player.pickup_radius)

        for crate in list(self.crates):
            crate.update(dt, self.player.pos, self.player.pickup_radius)

        for p in list(self.pickups):
            p.update(dt, self.player.pos, self.player.pickup_radius)

        # 7. Partikel, Teks Melayang, & Kamera
        self.particle_manager.update(dt)
        self.floating_text_manager.update(dt)
        self.camera.follow(self.player.pos, dt)

        # 8. Deteksi Tabrakan
        self._handle_collisions(dt)

        # 9. Cek Game Over
        if self.player.hp <= 0.0:
            self._finish_run()
            self.state = "GAME_OVER"

    def _handle_collisions(self, dt: float):
        """
        Deteksi Tabrakan Komprehensif:
        - Peluru Pemain vs Musuh
        - Kontak Melee Musuh vs Pemain (0.5s i-frame & damage terpanggil akurat)
        - Pemain vs EXP Gems (Memicu Level Up Modal jika EXP penuh)
        - Pemain vs Supply Crate (Memicu Chest Modal)
        """
        # A. Peluru Pemain vs Musuh
        for bullet in list(self.bullets):
            if not bullet.alive():
                continue

            hit_enemies = []
            bx, by = bullet.pos.x, bullet.pos.y
            for enemy in self.enemies:
                if not enemy.alive() or enemy in bullet.hit_enemies:
                    continue
                # Bounding box pre-filter cepat agar 250 musuh tidak membebani CPU
                if abs(enemy.pos.x - bx) > 60.0 or abs(enemy.pos.y - by) > 60.0:
                    continue
                touch_r = bullet.radius + enemy.radius
                if dist_to_segment_sq(enemy.pos, bullet.prev_pos, bullet.pos) < (touch_r * touch_r):
                    hit_enemies.append(enemy)

            for enemy in hit_enemies:
                if not enemy.alive() or enemy in bullet.hit_enemies:
                    continue
                bullet.hit_enemies.add(enemy)

                if (bullet.is_missile or bullet.is_supernova) and bullet.aoe_radius > 0:
                    aoe_r_sq = bullet.aoe_radius ** 2
                    for near_enemy in list(self.enemies):
                        if not near_enemy.alive():
                            continue
                        diff_vec = near_enemy.pos - bullet.pos
                        if diff_vec.length_squared() < aoe_r_sq:
                            knock_dir = safe_normalize(diff_vec, Vector2(1, 0))
                            if near_enemy.take_damage(bullet.damage, knock_dir, bullet.knockback,
                                                      self.particle_manager, self.floating_text_manager):
                                if isinstance(near_enemy, EliteEnemy):
                                    self.run_elites_killed += 1
                                    near_enemy.die(self.particle_manager, self.scraps, self.pickups, self.crates, self.coins_group)
                                else:
                                    near_enemy.die(self.particle_manager, self.scraps, self.pickups, None, self.coins_group)
                                self.survival_manager.total_enemies_killed += 1

                    shake_mag = 12.0 if bullet.is_supernova else 8.5
                    self.camera.add_shake(magnitude=shake_mag, duration=0.35)
                    color = COLOR_RED if bullet.is_supernova else COLOR_ORANGE
                    self.particle_manager.spawn_explosion(bullet.pos, count=32, color=color, speed_mult=1.5)
                    bullet.kill()
                    break
                else:
                    knock_dir = bullet.direction
                    if enemy.take_damage(bullet.damage, knock_dir, bullet.knockback,
                                         self.particle_manager, self.floating_text_manager):
                        if isinstance(enemy, EliteEnemy):
                            self.run_elites_killed += 1
                            enemy.die(self.particle_manager, self.scraps, self.pickups, self.crates, self.coins_group)
                        else:
                            enemy.die(self.particle_manager, self.scraps, self.pickups, None, self.coins_group)
                        self.survival_manager.total_enemies_killed += 1

                    bullet.pierce -= 1
                    if bullet.pierce <= 0:
                        bullet.kill()
                        break

        # B. Peluru Musuh vs Pemain
        for eb in list(self.enemy_bullets):
            dist_sq = (eb.pos - self.player.pos).length_squared()
            if dist_sq < ((eb.radius + self.player.radius) ** 2):
                if self.player.take_damage(eb.damage, self.particle_manager, self.camera):
                    self.floating_text_manager.add_text(self.player.pos, int(eb.damage), color=COLOR_RED)
                eb.kill()

        # C. KONTAK MELEE MUSUH VS PEMAIN (Perbaikan Fatal Bug: Musuh Segitiga Pasti Memberi Damage!)
        if self.player.i_frames <= 0.0:
            for enemy in list(self.enemies):
                if not enemy.alive():
                    continue
                dist_sq = (enemy.pos - self.player.pos).length_squared()
                touch_radius = enemy.radius + self.player.radius
                if dist_sq < (touch_radius ** 2):
                    # Terapkan damage kontak melee (mengaktifkan i-frame 0.5 detik)
                    self.player.take_damage(enemy.damage, self.particle_manager, self.camera)
                    self.floating_text_manager.add_text(self.player.pos, int(enemy.damage), color=COLOR_RED)
                    # Pisahkan fisik secara wajar agar musuh tidak terus terjebak di tengah bodi
                    enemy.push_away_from(self.player.pos, push_dist=45.0)
                    break
        else:
            # Selama masa kebal, pisahkan musuh yang mencoba menempel agar pergerakan tetap leluasa
            for enemy in list(self.enemies):
                if not enemy.alive():
                    continue
                dist_sq = (enemy.pos - self.player.pos).length_squared()
                touch_radius = enemy.radius + self.player.radius
                if dist_sq < (touch_radius ** 2):
                    enemy.push_away_from(self.player.pos, push_dist=25.0)

        # D. Pemain Mengambil Energy Core / EXP Gems (Memicu Level-Up!)
        for gem in list(self.scraps):
            dist_sq = (gem.pos - self.player.pos).length_squared()
            if dist_sq < ((gem.radius + self.player.radius) ** 2):
                leveled_up = self.player.gain_exp(gem.value)
                self.floating_text_manager.add_text(gem.pos, f"+{gem.value} EXP", color=gem.color)
                audio_service.play("pickup_scrap", volume=0.4, min_interval_ms=50)
                gem.kill()

                if leveled_up:
                    if self.auto_upgrade_enabled:
                        opt_name = self.level_up_manager.auto_select_best_option(self.player)
                        self.floating_text_manager.add_text(self.player.pos, f"AUTO-UPG: +{opt_name}!", color=(255, 215, 0))
                        audio_service.play("upgrade_select", volume=0.8)
                    else:
                        self.level_up_manager.trigger_level_up(self.player)
                        self.state = "LEVEL_UP"
                        break

        # E. Pemain Mengambil Supply Crate (Peti Emas dari Musuh Elite)
        for crate in list(self.crates):
            dist_sq = (crate.pos - self.player.pos).length_squared()
            if dist_sq < ((crate.radius + self.player.radius) ** 2):
                self.chest_modal.trigger_chest(self.player, self.level_up_manager)
                self.state = "CHEST"
                crate.kill()
                break

        # F. Pemain Mengambil Health Pickup
        for pickup in list(self.pickups):
            dist_sq = (pickup.pos - self.player.pos).length_squared()
            if dist_sq < ((pickup.radius + self.player.radius) ** 2):
                self.player.heal(pickup.heal_amount)
                self.floating_text_manager.add_text(self.player.pos, f"+{int(pickup.heal_amount)} HP", color=COLOR_GREEN)
                audio_service.play("pickup_scrap", volume=0.8)
                pickup.kill()

        # G. Pemain Mengambil Nano-Coins (Mata Uang Persisten Meta-Progression)
        for coin in list(self.coins_group):
            dist_sq = (coin.pos - self.player.pos).length_squared()
            if dist_sq < ((coin.radius + self.player.radius) ** 2):
                earned = int(math.ceil(coin.value * getattr(self.player, "coin_multiplier", 1.0)))
                self.player.coins += earned
                self.run_coins_earned += earned
                self.floating_text_manager.add_text(coin.pos, f"+{earned} C", color=(255, 215, 0))
                audio_service.play("pickup_scrap", volume=0.5, min_interval_ms=40)
                coin.kill()

    def draw(self):
        """Pipa Render Grafis Utama."""
        if self.state == "MENU":
            self.menu_screen.draw(self.screen)

        elif self.state == "MAP_SELECT":
            self.map_select_screen.draw(self.screen)

        elif self.state == "ARMORY":
            self.armory_screen.draw(self.screen)

        elif self.state == "QUESTS":
            self.quests_screen.draw(self.screen)

        elif self.state == "CHARACTER_SELECT":
            self.character_select_screen.draw(self.screen)

        elif self.state == "SKIN_SHOP":
            self.skin_shop_screen.draw(self.screen)

        elif self.state == "GAME_OVER":
            curr_score = (self.player.scrap_count * 10 + self.survival_manager.total_enemies_killed * 50) if self.player else 0
            if curr_score > self.high_score:
                self.high_score = curr_score
            stats = {
                "time": self.survival_manager.formatted_time,
                "level": self.player.level if self.player else 1,
                "kills": self.survival_manager.total_enemies_killed,
                "score": curr_score,
                "high_score": self.high_score
            }
            self.game_over_screen.draw(self.screen, stats)

        elif self.state == "VICTORY":
            curr_score = (self.player.scrap_count * 10 + self.survival_manager.total_enemies_killed * 50 + 5000) if self.player else 5000
            if curr_score > self.high_score:
                self.high_score = curr_score
            stats = {
                "time": self.survival_manager.formatted_time,
                "level": self.player.level if self.player else 1,
                "kills": self.survival_manager.total_enemies_killed,
                "score": curr_score,
                "high_score": self.high_score
            }
            self.victory_screen.draw(self.screen, stats)

        elif self.state in ["PLAYING", "LEVEL_UP", "CHEST", "PAUSE"]:
            # 1. Gambar Arena & Entitas Dunia
            self._draw_arena_and_entities()

            # 2. Gambar HUD Vampire Survivors (Top EXP Bar & Clock & Speed Badge & Auto-Upgrade Badge)
            self.hud.draw(self.screen, self.player, self.survival_manager, self.game_speed, auto_upgrade=self.auto_upgrade_enabled)

            # 3. Modal Layar Pop-up Khusus
            if self.state == "LEVEL_UP":
                self.level_up_manager.draw(self.screen, pygame.mouse.get_pos())
            elif self.state == "CHEST":
                self.chest_modal.draw(self.screen)
            elif self.state == "PAUSE":
                self._draw_pause_overlay()

        pygame.display.flip()

    def _draw_arena_and_entities(self):
        """Menggambar lantai modular 'floor_tile.png', entitas, senjata, dan efek."""
        self.screen.fill(COLOR_BG)
        cam_offset = self.camera.get_render_offset()

        # Konfigurasi Tema Sektor Terpilih
        map_tint = self.selected_map_data.get("tile_tint", (15, 23, 42))
        map_alt = self.selected_map_data.get("tile_alt", (22, 33, 56))
        map_barrier = self.selected_map_data.get("barrier_color", (0, 229, 255))
        is_custom_sector = (self.selected_map_data.get("id") != "neo_veridia")

        # 1. Tiling Tekstur Lantai Pelat Baja 'floor_tile.png' (128x128)
        tile_size = ARENA_GRID_SIZE  # 128 px
        start_col = max(0, int(cam_offset.x // tile_size))
        end_col = min(int(ARENA_WIDTH // tile_size) + 1, int((cam_offset.x + SCREEN_WIDTH) // tile_size + 1))
        start_row = max(0, int(cam_offset.y // tile_size))
        end_row = min(int(ARENA_HEIGHT // tile_size) + 1, int((cam_offset.y + SCREEN_HEIGHT) // tile_size + 1))

        if self.floor_tile_img is not None:
            for col in range(start_col, end_col):
                for row in range(start_row, end_row):
                    sx = col * tile_size - cam_offset.x
                    sy = row * tile_size - cam_offset.y
                    self.screen.blit(self.floor_tile_img, (sx, sy))
                    if is_custom_sector:
                        tint_surf = pygame.Surface((tile_size, tile_size), pygame.SRCALPHA)
                        tint_surf.fill((*map_tint[:3], 45))
                        self.screen.blit(tint_surf, (sx, sy))
        else:
            # Fallback jika tekstur tidak ditemukan
            for col in range(start_col, end_col):
                for row in range(start_row, end_row):
                    sx = col * tile_size - cam_offset.x
                    sy = row * tile_size - cam_offset.y
                    c = map_tint if (col + row) % 2 == 0 else map_alt
                    pygame.draw.rect(self.screen, c, (sx, sy, tile_size, tile_size))
                    pygame.draw.rect(self.screen, (30, 42, 60), (sx, sy, tile_size, tile_size), 1)

        # 2. Pagar Medan Energi Laser Berdenyut di Tepi Luar Arena
        pulse_val = 0.5 + 0.5 * math.sin(self.barrier_pulse)
        br = int(map_barrier[0] * (0.8 + 0.2 * pulse_val))
        bg = int(map_barrier[1] * (0.8 + 0.2 * pulse_val))
        bb = int(map_barrier[2] * (0.8 + 0.2 * pulse_val))
        barrier_color = (min(255, br), min(255, bg), min(255, bb))
        arena_rect_screen = pygame.Rect(-cam_offset.x, -cam_offset.y, ARENA_WIDTH, ARENA_HEIGHT)
        pygame.draw.rect(self.screen, (15, 30, 48), arena_rect_screen, 6)
        pygame.draw.rect(self.screen, barrier_color, arena_rect_screen, 2)

        # 3. EXP Gems, Nano-Coins, Peti Pasokan, & Pickups
        for gem in self.scraps:
            gem.draw(self.screen, cam_offset)
        for coin in self.coins_group:
            coin.draw(self.screen, cam_offset)
        for crate in self.crates:
            crate.draw(self.screen, cam_offset)
        for p in self.pickups:
            p.draw(self.screen, cam_offset)

        # 4. Musuh
        for e in self.enemies:
            e.draw(self.screen, cam_offset)

        # 5. Peluru Musuh
        for eb in self.enemy_bullets:
            eb.draw(self.screen, cam_offset)

        # 6. Pemain Mech & Bilah Orbit
        if self.player:
            self.player.draw(self.screen, cam_offset)
            # Render visual bilah orbit jika aktif
            for w in self.player.get_equipped_weapons():
                if isinstance(w, OrbitalBlades):
                    w.draw_orbit(self.screen, self.player.pos, cam_offset)

        # 7. Peluru Pemain
        for b in self.bullets:
            b.draw(self.screen, cam_offset)

        # 8. Partikel & Damage Text Mengambang
        self.particle_manager.draw(self.screen, cam_offset)
        self.floating_text_manager.draw(self.screen, cam_offset)

        # 9. Vignette Layar Gelap
        self.screen.blit(self.vignette_surf, (0, 0))

    def _draw_pause_overlay(self):
        """Menggambar overlay interaktif saat game dipause."""
        # 1. Lapisan Gelap Transparan
        dim_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        dim_surf.fill((8, 12, 20, 215))
        self.screen.blit(dim_surf, (0, 0))

        mouse_pos = pygame.mouse.get_pos()
        font_title = pygame.font.SysFont("Consolas", 32, bold=True)
        font_sub = pygame.font.SysFont("Consolas", 14)
        font_btn = pygame.font.SysFont("Consolas", 15, bold=True)
        font_hint = pygame.font.SysFont("Consolas", 12)

        # 2. Panel Kartu Kontrol Utama
        panel_rect = pygame.Rect(SCREEN_WIDTH // 2 - 210, SCREEN_HEIGHT // 2 - 145, 420, 290)
        pygame.draw.rect(self.screen, (15, 23, 42, 245), panel_rect, border_radius=12)
        pygame.draw.rect(self.screen, (0, 229, 255), panel_rect, 2, border_radius=12)

        # Garis aksen header panel
        pygame.draw.line(self.screen, (0, 229, 255), (panel_rect.left + 25, panel_rect.y + 48), (panel_rect.right - 25, panel_rect.y + 48), 1)

        # Judul & Subtitle
        txt = font_title.render("SYSTEM SUSPENDED [PAUSE]", True, COLOR_CYAN)
        self.screen.blit(txt, txt.get_rect(center=(SCREEN_WIDTH // 2, panel_rect.y + 26)))

        sub = font_sub.render("STATUS: OPERASIONAL MECH DIJEDA SEMENTARA", True, (148, 163, 184))
        self.screen.blit(sub, sub.get_rect(center=(SCREEN_WIDTH // 2, panel_rect.y + 64)))

        # 3. Tombol RESUME [ESC]
        h_resume = self.btn_pause_resume.collidepoint(mouse_pos)
        col_res = (0, 229, 255) if h_resume else (25, 45, 75)
        pygame.draw.rect(self.screen, col_res, self.btn_pause_resume, border_radius=8)
        pygame.draw.rect(self.screen, COLOR_CYAN, self.btn_pause_resume, 2, border_radius=8)
        txt_res = font_btn.render("RESUME BATTLE [ESC]", True, (10, 20, 30) if h_resume else COLOR_WHITE)
        self.screen.blit(txt_res, txt_res.get_rect(center=self.btn_pause_resume.center))

        # 4. Tombol AUTO-UPGRADE TOGGLE [Z]
        h_auto = self.btn_pause_auto_upg.collidepoint(mouse_pos)
        if self.auto_upgrade_enabled:
            col_auto = (245, 158, 11) if h_auto else (48, 38, 14)
            border_auto = (255, 215, 0)
            txt_auto_str = "AUTO-UPGRADE: AKTIF [Z]"
            txt_auto_col = (10, 20, 30) if h_auto else (255, 225, 120)
        else:
            col_auto = (45, 60, 85) if h_auto else (20, 28, 42)
            border_auto = (71, 85, 105)
            txt_auto_str = "AUTO-UPGRADE: NONAKTIF [Z]"
            txt_auto_col = COLOR_WHITE if h_auto else (148, 163, 184)

        pygame.draw.rect(self.screen, col_auto, self.btn_pause_auto_upg, border_radius=8)
        pygame.draw.rect(self.screen, border_auto, self.btn_pause_auto_upg, 2, border_radius=8)
        txt_auto = font_btn.render(txt_auto_str, True, txt_auto_col)
        self.screen.blit(txt_auto, txt_auto.get_rect(center=self.btn_pause_auto_upg.center))

        # 5. Tombol ABORT MISSION KE MAIN MENU [M / Q]
        h_abort = self.btn_pause_abort.collidepoint(mouse_pos)
        col_abort = (220, 38, 38) if h_abort else (45, 20, 28)
        pygame.draw.rect(self.screen, col_abort, self.btn_pause_abort, border_radius=8)
        pygame.draw.rect(self.screen, (239, 68, 68), self.btn_pause_abort, 2, border_radius=8)
        txt_abort = font_btn.render("ABORT -> MAIN MENU [M / Q]", True, COLOR_WHITE)
        self.screen.blit(txt_abort, txt_abort.get_rect(center=self.btn_pause_abort.center))

        # 6. Catatan Keamanan Data di Bagian Bawah
        hint = font_hint.render("Koin yang diperoleh & progres kill tersimpan aman ke database saat abort.", True, (100, 120, 145))
        self.screen.blit(hint, hint.get_rect(center=(SCREEN_WIDTH // 2, panel_rect.bottom - 16)))


if __name__ == "__main__":
    game = Game()
    game.run()
