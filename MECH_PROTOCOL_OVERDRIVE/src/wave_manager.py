"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - WAVE MANAGER & KURVA SKALASI KESULITAN
=============================================================================
Konsep Desain & Prinsip Game Programming:
1. Wave Survival Timing:
   Setiap gelombang berlangsung selama 60 detik. Timer dihitung secara presisi
   menggunakan Delta Time ($dt$).
2. Offscreen Procedural Spawning:
   Musuh di-spawn di luar batas pandang kamera pemain (Off-Camera) agar tidak
   muncul tiba-tiba di atas tubuh pemain.
3. Dynamic Difficulty Adjustment (DDA):
   Seiring bertambahnya menit dan nomor gelombang:
   - Interval spawn semakin rapat (musuh muncul lebih sering).
   - Skalasi HP musuh meningkat secara linear/eksponensial.
   - Variasi musuh terbuka secara bertahap (Swarm -> Rusher -> Tank -> Shooter -> Boss).
=============================================================================
"""

import math
import random
import pygame
from pygame.math import Vector2
from src.settings import (
    ARENA_WIDTH, ARENA_HEIGHT, SCREEN_WIDTH, SCREEN_HEIGHT,
    WAVE_DURATION, TOTAL_WAVES
)
from src.enemy import SwarmDrone, RusherBug, TankMech, ShooterTurret, BossDreadnought
from src.sound_fx import audio_service


class WaveManager:
    """
    Pengelola siklus gelombang musuh, timer 60 detik, komposisi musuh,
    dan kemunculan Boss Dreadnought di wave puncak.
    """

    def __init__(self):
        self.current_wave = 1
        self.total_waves = TOTAL_WAVES
        self.wave_duration = WAVE_DURATION
        self.time_remaining = self.wave_duration

        self.is_wave_active = False
        self.spawn_timer = 0.0
        self.boss_spawned = False
        self.boss_reference = None
        self.total_enemies_killed = 0

    def start_wave(self, wave_number: int = None):
        """Memulai ronde pertempuran wave baru."""
        if wave_number is not None:
            self.current_wave = wave_number
        self.time_remaining = self.wave_duration
        self.is_wave_active = True
        self.spawn_timer = 0.5
        self.boss_spawned = False
        self.boss_reference = None

        audio_service.play("wave_start", volume=0.8)

    def get_offscreen_spawn_pos(self, camera_offset: Vector2) -> Vector2:
        """
        Menghitung koordinat acak di luar batas tampilan layar kamera (Off-Screen),
        namun tetap berada di dalam perimeter arena pertempuran.
        """
        # Batas layar saat ini di World Space
        cam_x, cam_y = camera_offset.x, camera_offset.y
        margin = 80.0  # Jarak di luar layar

        # Pilih salah satu dari 4 sisi di luar layar (Atas, Bawah, Kiri, Kanan)
        side = random.choice(["TOP", "BOTTOM", "LEFT", "RIGHT"])

        if side == "TOP":
            x = random.uniform(cam_x - margin, cam_x + SCREEN_WIDTH + margin)
            y = cam_y - margin
        elif side == "BOTTOM":
            x = random.uniform(cam_x - margin, cam_x + SCREEN_WIDTH + margin)
            y = cam_y + SCREEN_HEIGHT + margin
        elif side == "LEFT":
            x = cam_x - margin
            y = random.uniform(cam_y - margin, cam_y + SCREEN_HEIGHT + margin)
        else:  # RIGHT
            x = cam_x + SCREEN_WIDTH + margin
            y = random.uniform(cam_y - margin, cam_y + SCREEN_HEIGHT + margin)

        # Clamping ke dalam batas arena
        x = max(50.0, min(x, ARENA_WIDTH - 50.0))
        y = max(50.0, min(y, ARENA_HEIGHT - 50.0))
        return Vector2(x, y)

    def update(self, dt: float, enemy_group: pygame.sprite.Group,
               camera_offset: Vector2) -> str:
        """
        Memperbarui timer dan memicu spawn musuh secara berkala.
        Mengembalikan status: "RUNNING", "WAVE_CLEARED", atau "VICTORY".
        """
        if not self.is_wave_active:
            return "IDLE"

        # 1. Update Timer Wave
        self.time_remaining -= dt

        # Cek kondisi pertarungan Boss di Wave Terakhir
        is_final_wave = (self.current_wave >= self.total_waves)

        if is_final_wave:
            # Spawn Boss sekali di awal wave
            if not self.boss_spawned:
                boss_pos = self.get_offscreen_spawn_pos(camera_offset)
                boss = BossDreadnought(boss_pos, wave_scale=1.0 + (self.current_wave * 0.15))
                enemy_group.add(boss)
                self.boss_reference = boss
                self.boss_spawned = True

            # Kemenangan mutlak jika Boss tewas!
            if self.boss_spawned and (self.boss_reference is None or not self.boss_reference.alive()):
                self.is_wave_active = False
                return "VICTORY"

        # Cek apakah waktu 60 detik telah habis
        if self.time_remaining <= 0.0:
            if not is_final_wave:
                self.is_wave_active = False
                # Hapus sisa musuh biasa saat wave selesai
                for enemy in list(enemy_group):
                    if not getattr(enemy, "is_boss", False):
                        enemy.kill()
                return "WAVE_CLEARED"

        # 2. Logika Interval Spawn Musuh
        # Semakin lama wave berjalan, musuh semakin sering muncul
        time_factor = max(0.2, (self.time_remaining / self.wave_duration))
        base_spawn_rate = max(0.45, 1.8 * time_factor - (self.current_wave * 0.12))

        self.spawn_timer -= dt
        if self.spawn_timer <= 0.0:
            self.spawn_timer = base_spawn_rate
            self._spawn_enemy_by_composition(enemy_group, camera_offset)

        return "RUNNING"

    def _spawn_enemy_by_composition(self, enemy_group: pygame.sprite.Group, camera_offset: Vector2):
        """Menentukan jenis musuh yang di-spawn berdasarkan tabel probabilitas tiap wave."""
        spawn_pos = self.get_offscreen_spawn_pos(camera_offset)
        scale = 1.0 + (self.current_wave - 1) * 0.22

        roll = random.random()

        if self.current_wave == 1:
            enemy = SwarmDrone(spawn_pos, scale)
        elif self.current_wave == 2:
            enemy = RusherBug(spawn_pos, scale) if roll < 0.35 else SwarmDrone(spawn_pos, scale)
        elif self.current_wave == 3:
            if roll < 0.25:
                enemy = TankMech(spawn_pos, scale)
            elif roll < 0.60:
                enemy = RusherBug(spawn_pos, scale)
            else:
                enemy = SwarmDrone(spawn_pos, scale)
        elif self.current_wave == 4:
            if roll < 0.25:
                enemy = ShooterTurret(spawn_pos, scale)
            elif roll < 0.50:
                enemy = TankMech(spawn_pos, scale)
            elif roll < 0.75:
                enemy = RusherBug(spawn_pos, scale)
            else:
                enemy = SwarmDrone(spawn_pos, scale)
        else:
            # Wave Boss: Munculkan pengawal berkala
            if roll < 0.30:
                enemy = ShooterTurret(spawn_pos, scale)
            elif roll < 0.60:
                enemy = RusherBug(spawn_pos, scale)
            else:
                enemy = SwarmDrone(spawn_pos, scale)

        enemy_group.add(enemy)
