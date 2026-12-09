"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - CONTINUOUS SURVIVAL SPAWNER MANAGER
=============================================================================
Konsep Desain & Arsitektur Vampire Survivors:
1. Continuous Game Clock:
   Waktu berjalan terus tanpa henti dari 00:00 sampai 15:00.
2. Swarm Chaos Spawner (Cap 250 Musuh):
   - Menit 0-2: Target 30 - 60 musuh aktif di layar.
   - Menit 3-5: Target 80 - 150 musuh aktif di layar.
   - Menit 6+: Target 150 - 250 musuh aktif di layar secara konstan!
3. Swarm Burst (Setiap 30 Detik):
   Mengepung pemain dengan 20 - 40 musuh sekaligus dalam formasi Cincin/Pincer.
4. Skalasi HP & Damage Dinamis Berdasarkan Waktu & Level Pemain:
   enemy_hp = base_hp * (1.0 + (elapsed_minutes * 0.45) + (player_level * 0.08))
   enemy_damage = base_damage + (elapsed_minutes * 2)
5. Elite & Boss Encounters:
   - Menit 03:00: Elite Cyber Titan (Menjatuhkan Peti Emas).
   - Menit 07:00: Elite Goliath War-Mech (Menjatuhkan Peti Emas).
   - Menit 10:00: Final Boss Dreadnought Flagship.
=============================================================================
"""

import math
import random
import pygame
from pygame.math import Vector2
from src.settings import (
    ARENA_WIDTH, ARENA_HEIGHT,
    SURVIVAL_MAX_TIME, ELITE_SPAWN_1, ELITE_SPAWN_2, BOSS_SPAWN_TIME
)
from src.enemy import SwarmDrone, RusherBug, TankMech, ShooterTurret, EliteEnemy, BossDreadnought
from src.sound_fx import audio_service


class SurvivalManager:
    """Mengelola siklus waktu continuous survival, kurva swarm 250 musuh, dan swarm burst."""

    def __init__(self):
        self.elapsed_time = 0.0
        self.total_enemies_killed = 0
        self.spawn_timer = 0.0
        self.swarm_burst_timer = 30.0   # Memicu gelombang kepungan setiap 30 detik

        # Status kemunculan Elite & Boss
        self.elite_1_spawned = False
        self.elite_2_spawned = False
        self.boss_spawned = False
        self.boss_defeated = False

        # Status Pengumuman Evolusi Waktu
        self.evolution_announced_tier2 = False
        self.evolution_announced_tier3 = False
        self.map_data = None

        # Notifikasi teks layar
        self.announcement_text = ""
        self.announcement_timer = 0.0

        # Cap maksimum musuh aktif (250 musuh Vampire Survivors Swarm)
        self.max_active_enemies = 250

    @property
    def formatted_time(self) -> str:
        """Mengembalikan format waktu digital MM:SS."""
        mins = int(self.elapsed_time // 60)
        secs = int(self.elapsed_time % 60)
        return f"{mins:02d}:{secs:02d}"

    @property
    def current_wave(self) -> int:
        """Kompatibilitas: mengembalikan perkiraan menit survival sebagai level."""
        return min(10, int(self.elapsed_time // 60) + 1)

    def start_game(self, map_data: dict = None):
        """Memulai sesi continuous survival dari 00:00 dengan data peta terpilih."""
        self.elapsed_time = 0.0
        self.total_enemies_killed = 0
        self.spawn_timer = 0.0
        self.swarm_burst_timer = 30.0
        self.elite_1_spawned = False
        self.elite_2_spawned = False
        self.boss_spawned = False
        self.boss_defeated = False
        self.evolution_announced_tier2 = False
        self.evolution_announced_tier3 = False
        self.map_data = map_data

        map_name = map_data.get("name", "SECTOR 01: NEO-VERIDIA") if map_data else "SECTOR 01: NEO-VERIDIA"
        self.announcement_text = f"SURVIVAL PROTOCOL INITIATED - {map_name}"
        self.announcement_timer = 4.5

    def update(self, dt: float, enemies_group: pygame.sprite.Group,
               player_pos: Vector2, player_level: int = 1) -> str:
        """
        Pembaruan per frame:
        Mengembalikan 'PLAYING', 'VICTORY', atau alert status.
        """
        self.elapsed_time += dt
        minutes = self.elapsed_time / 60.0

        if self.announcement_timer > 0.0:
            self.announcement_timer -= dt
            if self.announcement_timer <= 0.0:
                self.announcement_text = ""

        # Pengumuman Evolusi Musuh Berdasarkan Durasi Waktu Main
        if minutes >= 5.0 and not self.evolution_announced_tier2:
            self.evolution_announced_tier2 = True
            self.announcement_text = "MUTATION DETECTED: HOSTILES EVOLVED TO MARK-II CYBER WARRIORS!"
            self.announcement_timer = 5.5
            audio_service.play("boss_alert", volume=0.8)

        if minutes >= 10.0 and not self.evolution_announced_tier3:
            self.evolution_announced_tier3 = True
            self.announcement_text = "CRITICAL WARNING: HOSTILES ENTERED APEX OVERDRIVE STAGE!"
            self.announcement_timer = 6.0
            audio_service.play("boss_alert", volume=1.0)

        # 1. Cek Kemunculan Elite 1 (Menit 03:00 / 180s)
        if not self.elite_1_spawned and self.elapsed_time >= ELITE_SPAWN_1:
            self.elite_1_spawned = True
            spawn_pos = self._get_offscreen_pos(player_pos)
            elite = EliteEnemy(spawn_pos, name="Elite Cyber Titan", hp_mult=1.0,
                               elapsed_minutes=minutes, player_level=player_level)
            enemies_group.add(elite)
            self.announcement_text = "WARNING: ELITE CYBER TITAN DETECTED!"
            self.announcement_timer = 5.0
            audio_service.play("boss_alert", volume=0.9)

        # 2. Cek Kemunculan Elite 2 (Menit 07:00 / 420s)
        if not self.elite_2_spawned and self.elapsed_time >= ELITE_SPAWN_2:
            self.elite_2_spawned = True
            spawn_pos = self._get_offscreen_pos(player_pos)
            elite = EliteEnemy(spawn_pos, name="Elite Goliath War-Mech", hp_mult=1.6,
                               elapsed_minutes=minutes, player_level=player_level)
            enemies_group.add(elite)
            self.announcement_text = "WARNING: ELITE GOLIATH WAR-MECH INBOUND!"
            self.announcement_timer = 5.0
            audio_service.play("boss_alert", volume=1.0)

        # 3. Cek Kemunculan Final Boss Dreadnought Flagship (Menit 10:00 / 600s)
        if not self.boss_spawned and self.elapsed_time >= BOSS_SPAWN_TIME:
            self.boss_spawned = True
            spawn_pos = self._get_offscreen_pos(player_pos)
            boss = BossDreadnought(spawn_pos, wave_scale=1.4,
                                   elapsed_minutes=minutes, player_level=player_level)
            enemies_group.add(boss)
            self.announcement_text = "ALERT: FLAGSHIP DREADNOUGHT HAS ENTERED THE SECTOR!"
            self.announcement_timer = 6.0
            audio_service.play("boss_alert", volume=1.0)

        # 4. Cek Kondisi Kemenangan (Waktu 15 Menit Tercapai atau Boss Dikalahkan)
        if self.boss_spawned:
            has_boss = any(getattr(e, "is_boss", False) for e in enemies_group)
            if not has_boss and not self.boss_defeated:
                self.boss_defeated = True
                return "VICTORY"

        if self.elapsed_time >= SURVIVAL_MAX_TIME:
            return "VICTORY"

        # 5. Mekanik Swarm Burst: Setiap 30 Detik Sekali (20-40 Musuh Cincin/Dinding)
        self.swarm_burst_timer -= dt
        if self.swarm_burst_timer <= 0.0:
            self.swarm_burst_timer = 30.0
            self._trigger_swarm_burst(enemies_group, player_pos, player_level)

        # 6. Spawner Reguler Berdasarkan Target Musuh Aktif di Layar
        cur_count = len(enemies_group)
        if minutes < 2.0:
            target_min, target_max = 30, 60
            batch_size = 4
            spawn_interval = 0.75
        elif minutes < 5.0:
            target_min, target_max = 80, 150
            batch_size = 6
            spawn_interval = 0.50
        else:
            target_min, target_max = 150, 250
            batch_size = 10
            spawn_interval = 0.35

        self.spawn_timer -= dt
        # Jika jumlah musuh masih di bawah target minimum, percepat spawn!
        if cur_count < target_min:
            if self.spawn_timer <= 0.0:
                self.spawn_timer = 0.18
                self._spawn_wave_batch(enemies_group, player_pos, batch_size=batch_size, player_level=player_level)
        elif cur_count < target_max:
            if self.spawn_timer <= 0.0:
                self.spawn_timer = spawn_interval
                self._spawn_wave_batch(enemies_group, player_pos, batch_size=batch_size, player_level=player_level)

        return "PLAYING"

    def _trigger_swarm_burst(self, enemies_group: pygame.sprite.Group,
                             player_pos: Vector2, player_level: int = 1):
        """
        Mekanik Swarm Burst Setiap 30 Detik:
        Spawn kawanan 20-40 musuh sekaligus yang mengepung dari tepi luar layar
        dalam bentuk formasi cincin atau dinding horizontal/vertikal.
        """
        burst_count = random.randint(24, 38)
        available_slots = max(0, self.max_active_enemies - len(enemies_group))
        to_spawn = min(burst_count, max(16, available_slots))

        if to_spawn <= 0:
            return

        self.announcement_text = "SURGE DETECTED: MASSIVE SWARM INVASION BURST!"
        self.announcement_timer = 3.5
        audio_service.play("boss_alert", volume=0.7)

        minutes = self.elapsed_time / 60.0
        formation_type = random.choice(["RING", "RING", "PINCER"])

        if formation_type == "RING":
            # Formasi Cincin Mengepung Pemain 360 Derajat
            ring_radius = random.uniform(700.0, 840.0)
            base_angle = random.uniform(0, math.tau)
            for i in range(to_spawn):
                ang = base_angle + (math.tau / to_spawn) * i + random.uniform(-0.06, 0.06)
                sx = player_pos.x + math.cos(ang) * ring_radius
                sy = player_pos.y + math.sin(ang) * ring_radius
                sx = max(60.0, min(sx, ARENA_WIDTH - 60.0))
                sy = max(60.0, min(sy, ARENA_HEIGHT - 60.0))
                spawn_pos = Vector2(sx, sy)

                # Komposisi: 75% Swarm, 15% Rusher, 10% Tank/Shooter
                roll = random.random()
                if roll < 0.75:
                    enemy = SwarmDrone(spawn_pos, elapsed_minutes=minutes, player_level=player_level)
                elif roll < 0.90:
                    enemy = RusherBug(spawn_pos, elapsed_minutes=minutes, player_level=player_level)
                else:
                    enemy = TankMech(spawn_pos, elapsed_minutes=minutes, player_level=player_level)
                enemies_group.add(enemy)
        else:
            # Formasi Pincer Dinding Dua Sisi
            is_horizontal = random.choice([True, False])
            offset_dist = 780.0
            for i in range(to_spawn):
                t = (i / max(1, to_spawn - 1)) - 0.5
                spread = t * 1100.0
                side = 1.0 if (i % 2 == 0) else -1.0
                if is_horizontal:
                    sx = player_pos.x + spread
                    sy = player_pos.y + side * offset_dist
                else:
                    sx = player_pos.x + side * offset_dist
                    sy = player_pos.y + spread
                sx = max(60.0, min(sx, ARENA_WIDTH - 60.0))
                sy = max(60.0, min(sy, ARENA_HEIGHT - 60.0))
                spawn_pos = Vector2(sx, sy)

                enemy = SwarmDrone(spawn_pos, elapsed_minutes=minutes, player_level=player_level)
                enemies_group.add(enemy)

    def _get_offscreen_pos(self, player_pos: Vector2) -> Vector2:
        """Menghasilkan koordinat spawn aman di luar layar pandang pemain."""
        angle = random.uniform(0, math.tau)
        distance = random.uniform(680.0, 880.0)
        x = player_pos.x + math.cos(angle) * distance
        y = player_pos.y + math.sin(angle) * distance
        # Clamp ke dalam arena
        x = max(60.0, min(x, ARENA_WIDTH - 60.0))
        y = max(60.0, min(y, ARENA_HEIGHT - 60.0))
        return Vector2(x, y)

    def _spawn_wave_batch(self, enemies_group: pygame.sprite.Group, player_pos: Vector2,
                          batch_size: int = 4, player_level: int = 1):
        """Menghitung komposisi musuh berdasarkan menit dan menambahkan batch musuh."""
        minutes = self.elapsed_time / 60.0

        if minutes < 2.0:
            pool = [SwarmDrone, SwarmDrone, SwarmDrone, RusherBug]
        elif minutes < 5.0:
            pool = [SwarmDrone, SwarmDrone, RusherBug, TankMech, ShooterTurret]
        else:
            pool = [SwarmDrone, SwarmDrone, RusherBug, TankMech, ShooterTurret, TankMech]

        for _ in range(batch_size):
            if len(enemies_group) >= self.max_active_enemies:
                break
            enemy_cls = random.choice(pool)
            spawn_pos = self._get_offscreen_pos(player_pos)
            enemy = enemy_cls(spawn_pos, elapsed_minutes=minutes, player_level=player_level)
            if self.map_data and "modifiers" in self.map_data:
                hp_m = self.map_data["modifiers"].get("enemy_hp_mult", 1.0)
                spd_m = self.map_data["modifiers"].get("enemy_speed_mult", 1.0)
                enemy.max_hp *= hp_m
                enemy.hp = enemy.max_hp
                enemy.speed *= spd_m
                enemy.base_speed = enemy.speed
            enemies_group.add(enemy)
