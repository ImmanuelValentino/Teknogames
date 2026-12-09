"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - ENTITAS PEMAIN (VAMPIRE SURVIVORS EDITION)
=============================================================================
Fitur & Peningkatan:
1. Sprite Grafis Profesional: Memuat 'assets/images/player_mech.png' dengan
   rotasi halus 360° menghadap arah tembakan.
2. Auto-Targeting Cerdas: Membidik musuh terdekat dalam jangkauan tembak secara
   otomatis tanpa mewajibkan pemain menahan klik mouse.
3. Sistem EXP & Leveling Vampire Survivors: Mengumpulkan Energy Core untuk naik
   level dan membuka modal pemilihan 3 kartu upgrade.
4. Sistem Modul Pasif: Menerapkan upgrade Cooling Unit, Reactor Booster,
   Reinforced Chassis, Thruster Overcharge, dan Nanite Magnet.
5. Perbaikan Fatal Melee Hitbox: Musuh dapat menyentuh pemain secara adil,
   memicu damage kontak melee dengan masa kebal (i-frames) tepat 0.5 detik.
=============================================================================
"""

import math
import os
import random
import pygame
from pygame.math import Vector2
from src.settings import (
    ARENA_WIDTH, ARENA_HEIGHT,
    COLOR_CYAN, COLOR_WHITE, COLOR_SHIELD, COLOR_ORANGE,
    COLOR_RED, COLOR_DARK_GRAY, COLOR_YELLOW,
    COLOR_MECH_HULL, COLOR_MECH_ARMOR, COLOR_MECH_TRIM,
    PLAYER_BASE_HP, PLAYER_BASE_SHIELD, PLAYER_SHIELD_REGEN_RATE,
    PLAYER_SHIELD_DELAY, PLAYER_BASE_SPEED, PLAYER_ACCELERATION,
    PLAYER_FRICTION, PLAYER_PICKUP_RADIUS, PLAYER_DASH_SPEED,
    PLAYER_DASH_DURATION, PLAYER_DASH_COOLDOWN, PLAYER_IFRAMES_DURATION,
    EXP_BASE_REQUIREMENT, EXP_GROWTH_FACTOR, IMG_PLAYER
)
from src.sound_fx import audio_service
from src.weapon import BaseWeapon, GatlingGun
from src.characters import get_default_character, get_character_sprite


def safe_normalize(vec: Vector2, fallback: Vector2 = None) -> Vector2:
    """Normalisasi vektor dengan aman tanpa melempar ValueError."""
    if fallback is None:
        fallback = Vector2(1, 0)
    if vec.length_squared() > 0.0001:
        return vec.normalize()
    return Vector2(fallback)


class HardpointSlot:
    """
    Slot pemasangan senjata di badan Mech.
    Memiliki koordinat offset relatif (Local Space) dari pusat Mech.
    """

    def __init__(self, index: int, name: str, local_offset: Vector2):
        self.index = index
        self.name = name
        self.local_offset = Vector2(local_offset)
        self.weapon: BaseWeapon = None

    @property
    def is_empty(self) -> bool:
        return self.weapon is None

    def mount(self, weapon: BaseWeapon):
        """Memasang senjata ke dalam slot hardpoint."""
        self.weapon = weapon
        self.weapon.hardpoint_offset = self.local_offset
        self.weapon.hardpoint_index = self.index

    def unmount(self) -> BaseWeapon:
        """Melepas senjata dari slot hardpoint."""
        w = self.weapon
        self.weapon = None
        return w


class Player(pygame.sprite.Sprite):
    """
    Class utama entitas Mech pemain.
    Mengelola pergerakan WASD, auto-aim cerdas, sistem level EXP,
    modul pasif, Overdrive Dash, dan integrasi sprite PNG profesional.
    """

    def __init__(self, start_pos: Vector2, character_data: dict = None):
        super().__init__()
        # 1. Konfigurasi Karakter Mech Terpilih
        if character_data is None:
            character_data = get_default_character()

        self.character_data = character_data
        self.character_id = character_data["id"]
        self.character_name = character_data["name"]
        self.class_name = character_data.get("class_name", "Combat Unit")

        # Vektor Fisika
        self.pos = Vector2(start_pos)
        self.vel = Vector2(0, 0)
        self.acc = Vector2(0, 0)
        self.move_dir = Vector2(0, 0)

        # Orientasi Rotasi
        self.hull_angle = 0.0          # Sudut hadap chassis (menyesuaikan arah gerak)
        self.aim_angle = 0.0           # Sudut hadap turret (menghadap target otomatis)
        self.aim_dir = Vector2(1, 0)

        # 2. Statistik Tempur Mech Dasar Disesuaikan Data Karakter & Upgrade Armory
        from src.save_manager import save_service
        upgrades = save_service.data.get("upgrades", {})

        base_stats = character_data.get("base_stats", {})
        bonus_hp = upgrades.get("hull_hp", 0) * 15.0
        self.base_max_hp = float(base_stats.get("hp", PLAYER_BASE_HP)) + bonus_hp
        self.max_hp = self.base_max_hp
        self.hp = self.max_hp

        bonus_shield = upgrades.get("shield", 0) * 12.0
        self.base_max_shield = float(base_stats.get("shield", PLAYER_BASE_SHIELD)) + bonus_shield
        self.max_shield = self.base_max_shield
        self.shield = self.max_shield
        self.shield_regen_rate = PLAYER_SHIELD_REGEN_RATE
        self.shield_delay_timer = 0.0
        self.shield_delay_max = PLAYER_SHIELD_DELAY

        bonus_speed = upgrades.get("speed", 0) * 15.0
        self.base_speed = float(base_stats.get("speed", PLAYER_BASE_SPEED)) + bonus_speed
        self.speed = self.base_speed
        self.acceleration = PLAYER_ACCELERATION
        self.friction = PLAYER_FRICTION

        bonus_magnet = upgrades.get("magnet", 0) * 35.0
        self.pickup_radius = PLAYER_PICKUP_RADIUS + bonus_magnet

        bonus_armor = upgrades.get("armor", 0) * 1.0
        self.flat_armor = float(base_stats.get("armor", 0.0)) + bonus_armor
        self.armor = self.flat_armor

        bonus_dmg = upgrades.get("damage", 0) * 0.08
        self.damage_multiplier = 1.0 + bonus_dmg
        self.cooldown_multiplier = 1.0

        bonus_greed = upgrades.get("greed", 0) * 0.15
        self.coin_multiplier = 1.0 + bonus_greed

        # 3. Special Frame Perks Sesuai Karakter
        self.fire_rate_multiplier = 1.0
        self.knockback_multiplier = 1.0
        self.dash_cooldown_mult = 1.0
        self.aoe_radius_mult = 1.0
        self.extra_pierce = 0
        self.extra_chain = 0
        self.extra_projectiles = 0
        self.crit_chance = 0.05
        self.crit_multiplier = 1.50
        self.hp_regen_rate = 0.0
        self.duration_multiplier = 1.0
        self.projectile_speed_mult = 1.0

        if self.character_id == "vanguard":
            # Perk: +10% Fire Rate untuk semua senjata balistik
            self.fire_rate_multiplier = 1.10
            self.cooldown_multiplier = 0.90
        elif self.character_id == "ironclad":
            # Perk: Knockback tembakan lebih kuat (+40%)
            self.knockback_multiplier = 1.40
        elif self.character_id == "specter":
            # Perk: Cooldown Overdrive Dash 40% lebih cepat
            self.dash_cooldown_mult = 0.60
        elif self.character_id == "nova":
            # Perk: Radius ledakan (Area of Effect) +35%
            self.aoe_radius_mult = 1.35
        elif self.character_id == "tesla":
            # Perk: +1 Pierce / Chain untuk semua serangan
            self.extra_pierce = 1
            self.extra_chain = 1

        self.base_damage_mult = self.damage_multiplier
        self.base_pickup_radius = self.pickup_radius
        self.base_aoe_mult = self.aoe_radius_mult
        self.base_pierce = self.extra_pierce
        self.base_chain = self.extra_chain

        # Tema Warna Karakter
        self.theme_colors = character_data.get("colors", {})
        self.primary_color = self.theme_colors.get("primary", COLOR_CYAN)
        self.accent_color = self.theme_colors.get("accent", (100, 116, 139))
        self.hull_color = self.theme_colors.get("hull", COLOR_MECH_HULL)

        # Sistem Dash / Overdrive Boost
        self.is_dashing = False
        self.dash_timer = 0.0
        self.dash_cooldown_timer = 0.0
        self.dash_dir = Vector2(1, 0)
        self.i_frames = 0.0            # Waktu kebal (0.5 detik saat hit)
        self.hit_flash_timer = 0.0

        # Sistem EXP, Koin, & Leveling Vampire Survivors
        self.level = 1
        self.current_exp = 0
        self.exp_to_next = EXP_BASE_REQUIREMENT
        self.total_exp_collected = 0
        self.passive_modules = {}      # dict {module_id: level}
        self.scrap = 0
        self.coins = 0

        # Visual Setup
        self.radius = 24
        self.rect = pygame.Rect(0, 0, self.radius * 2, self.radius * 2)
        self.rect.center = (int(self.pos.x), int(self.pos.y))
        self.anim_time = 0.0

        # Load Sprite Mech Berdasarkan Karakter
        self.base_sprite = None
        self._load_character_sprite()

        # Sistem Modular 6-Hardpoint
        self.hardpoints: list[HardpointSlot] = [
            HardpointSlot(0, "Main Forward Turret", Vector2(16, 0)),
            HardpointSlot(1, "Left Wing Mount", Vector2(4, -26)),
            HardpointSlot(2, "Right Wing Mount", Vector2(4, 26)),
            HardpointSlot(3, "Secondary Left", Vector2(-12, -22)),
            HardpointSlot(4, "Secondary Right", Vector2(-12, 22)),
            HardpointSlot(5, "Rear Ordnance Pod", Vector2(-18, 0))
        ]

        # 4. Pasang Starting Weapon Unik Milik Karakter di Slot Pertama (Lv 1)
        starting_weapon_cls = character_data.get("starting_weapon_class", GatlingGun)
        starting_weapon = starting_weapon_cls()
        starting_weapon.player = self
        starting_weapon.cooldown_multiplier = self.cooldown_multiplier
        starting_weapon.damage_multiplier = self.damage_multiplier
        self.hardpoints[0].mount(starting_weapon)

    @property
    def scrap_count(self) -> int:
        return self.scrap

    @scrap_count.setter
    def scrap_count(self, val: int):
        self.scrap = val

    def _load_character_sprite(self):
        """Memuat sprite spesifik karakter terpilih dengan skin kosmetik yang sedang digunakan."""
        try:
            from src.save_manager import save_service
            self.skin_id = save_service.equipped_skin
            self.base_sprite = get_character_sprite(self.character_id, skin_id=self.skin_id)
        except Exception:
            self.skin_id = "default"
            self._load_assets()

    def _load_assets(self):
        """Fallback memuat sprite default PNG jika tersedia."""
        try:
            if os.path.exists(IMG_PLAYER):
                loaded = pygame.image.load(IMG_PLAYER)
                if pygame.display.get_surface() is not None:
                    self.base_sprite = loaded.convert_alpha()
                else:
                    self.base_sprite = loaded
        except Exception:
            self.base_sprite = None

    def get_equipped_weapons(self) -> list[BaseWeapon]:
        """Mengembalikan daftar seluruh senjata yang sedang aktif terpasang."""
        return [slot.weapon for slot in self.hardpoints if not slot.is_empty]

    def equip_weapon(self, weapon: BaseWeapon, slot_index: int = None) -> bool:
        """Memasang senjata ke hardpoint kosong atau mengganti senjata."""
        weapon.player = self
        weapon.damage_multiplier = self.damage_multiplier
        weapon.cooldown_multiplier = self.cooldown_multiplier

        if slot_index is not None and 0 <= slot_index < len(self.hardpoints):
            self.hardpoints[slot_index].mount(weapon)
            return True

        for slot in self.hardpoints:
            if slot.is_empty:
                slot.mount(weapon)
                return True
        return False

    def has_weapon(self, weapon_class) -> bool:
        """Memeriksa apakah pemain sudah memiliki jenis senjata ini."""
        return any(isinstance(slot.weapon, weapon_class) for slot in self.hardpoints if not slot.is_empty)

    def get_weapon_by_type(self, weapon_class):
        """Mengambil instance senjata berdasarkan class tipe."""
        for slot in self.hardpoints:
            if not slot.is_empty and isinstance(slot.weapon, weapon_class):
                return slot.weapon
        return None

    def gain_exp(self, amount: int) -> bool:
        """
        Menambahkan EXP ke pemain.
        Mengembalikan True jika terjadi Level Up!
        """
        self.current_exp += amount
        self.total_exp_collected += amount
        leveled_up = False

        while self.current_exp >= self.exp_to_next:
            self.current_exp -= self.exp_to_next
            self.level += 1
            self.exp_to_next = int(EXP_BASE_REQUIREMENT * (EXP_GROWTH_FACTOR ** (self.level - 1)))
            leveled_up = True

        return leveled_up

    def apply_passive(self, passive_id: str, new_level: int):
        """Menerapkan peningkatan statistik 10 modul pasif secara kumulatif."""
        old_max_hp = self.max_hp
        old_max_shield = self.max_shield
        self.passive_modules[passive_id] = new_level

        # Reset dan hitung ulang seluruh pasif berbasis status awal karakter & Armory
        rc_lvl = self.passive_modules.get("reinforced_chassis", 0)
        to_lvl = self.passive_modules.get("thruster_overcharge", 0)
        nm_lvl = self.passive_modules.get("nanite_magnet", 0)
        rb_lvl = self.passive_modules.get("reactor_booster", 0)
        cu_lvl = self.passive_modules.get("cooling_unit", 0)
        od_lvl = self.passive_modules.get("overclock_duplicator", 0)
        sz_lvl = self.passive_modules.get("sub_zero_capacitor", 0)
        tm_lvl = self.passive_modules.get("targeting_matrix", 0)
        nr_lvl = self.passive_modules.get("nanite_repair_core", 0)
        bc_lvl = self.passive_modules.get("ballistic_calibrator", 0)

        self.armor = self.flat_armor + rc_lvl * 3.0
        self.max_hp = self.base_max_hp + rc_lvl * 25.0
        if self.max_hp > old_max_hp:
            self.hp = min(self.max_hp, self.hp + (self.max_hp - old_max_hp))

        self.max_shield = self.base_max_shield + nr_lvl * 15.0
        if self.max_shield > old_max_shield:
            self.shield = min(self.max_shield, self.shield + (self.max_shield - old_max_shield))

        self.hp_regen_rate = nr_lvl * 3.0
        self.speed = self.base_speed * (1.0 + to_lvl * 0.12)
        self.pickup_radius = self.base_pickup_radius * (1.0 + nm_lvl * 0.35)

        self.extra_projectiles = od_lvl
        self.aoe_radius_mult = self.base_aoe_mult * (1.0 + sz_lvl * 0.18)
        self.duration_multiplier = 1.0 + sz_lvl * 0.20
        self.projectile_speed_mult = 1.0 + bc_lvl * 0.20
        self.extra_pierce = self.base_pierce + bc_lvl
        self.extra_chain = self.base_chain + od_lvl

        self.crit_chance = min(0.75, 0.05 + tm_lvl * 0.10)
        self.crit_multiplier = 1.50 + tm_lvl * 0.25

        # Rata-rata bonus kritikal ikut memperkuat efektivitas damage senjata
        crit_avg_bonus = 1.0 + (tm_lvl * 0.12)
        self.damage_multiplier = self.base_damage_mult * (1.0 + rb_lvl * 0.20) * crit_avg_bonus

        base_cd = 0.90 if self.character_id == "vanguard" else 1.0
        self.cooldown_multiplier = max(0.30, base_cd - cu_lvl * 0.12)

        # Update properti pada semua senjata aktif
        for weapon in self.get_equipped_weapons():
            weapon.player = self
            weapon.damage_multiplier = self.damage_multiplier
            weapon.cooldown_multiplier = self.cooldown_multiplier

    def handle_input(self, keys, mouse_world_pos: Vector2, enemy_group=None):
        """
        Memproses input WASD dan Auto-Aiming Vampire Survivors:
        Senjata otomatis mengunci dan membidik musuh terdekat dalam jangkauan!
        """
        dx = 0.0
        dy = 0.0

        def is_pressed(k):
            try:
                return bool(keys[k])
            except (KeyError, IndexError):
                return False

        if is_pressed(pygame.K_w) or is_pressed(pygame.K_UP):
            dy -= 1.0
        if is_pressed(pygame.K_s) or is_pressed(pygame.K_DOWN):
            dy += 1.0
        if is_pressed(pygame.K_a) or is_pressed(pygame.K_LEFT):
            dx -= 1.0
        if is_pressed(pygame.K_d) or is_pressed(pygame.K_RIGHT):
            dx += 1.0

        raw_move = Vector2(dx, dy)
        self.move_dir = safe_normalize(raw_move, Vector2(0, 0))

        # AUTO-TARGETING VAMPIRE SURVIVORS: Cari musuh terdekat
        closest_enemy = None
        min_dist_sq = 700.0 ** 2  # Jangkauan sensor auto-targeting (700px)

        if enemy_group:
            for enemy in enemy_group:
                if not enemy.alive():
                    continue
                d_sq = (enemy.pos - self.pos).length_squared()
                if d_sq < min_dist_sq:
                    min_dist_sq = d_sq
                    closest_enemy = enemy

        if closest_enemy is not None:
            # Bidik otomatis ke musuh terdekat
            target_vec = closest_enemy.pos - self.pos
            self.aim_dir = safe_normalize(target_vec, self.aim_dir)
            self.aim_angle = math.atan2(self.aim_dir.y, self.aim_dir.x)
        elif self.move_dir.length_squared() > 0:
            # Jika tidak ada musuh, bidik ke arah lari
            self.aim_dir = Vector2(self.move_dir)
            self.aim_angle = math.atan2(self.aim_dir.y, self.aim_dir.x)
        elif mouse_world_pos is not None:
            # Fallback ke kursor mouse
            aim_vec = mouse_world_pos - self.pos
            self.aim_dir = safe_normalize(aim_vec, self.aim_dir)
            self.aim_angle = math.atan2(self.aim_dir.y, self.aim_dir.x)

    def trigger_dash(self, particle_manager=None, enemy_group=None) -> bool:
        """Memicu dorongan pendorong instan (Overdrive Dash [SPACE]) sejauh 150px."""
        if self.dash_cooldown_timer > 0.0 or self.is_dashing:
            return False

        dash_dir = self.move_dir if self.move_dir.length_squared() > 0 else self.aim_dir
        self.dash_dir = safe_normalize(dash_dir, Vector2(1, 0))

        old_pos = Vector2(self.pos)
        self.pos += self.dash_dir * 150.0

        margin = self.radius + 12
        self.pos.x = max(margin, min(self.pos.x, ARENA_WIDTH - margin))
        self.pos.y = max(margin, min(self.pos.y, ARENA_HEIGHT - margin))
        self.rect.center = (int(self.pos.x), int(self.pos.y))

        self.is_dashing = True
        self.dash_timer = PLAYER_DASH_DURATION
        # Kurangi cooldown dash jika memiliki modul thruster overcharge dan perk Specter-X
        cdr = 1.0 - min(0.4, self.passive_modules.get("thruster_overcharge", 0) * 0.1)
        self.dash_cooldown_timer = PLAYER_DASH_COOLDOWN * cdr * self.dash_cooldown_mult
        self.i_frames = 0.5
        self.vel = self.dash_dir * 420.0

        audio_service.play("dash", volume=0.9)

        if particle_manager:
            for step in range(8):
                t = step / 8.0
                trail_pos = old_pos.lerp(self.pos, t)
                particle_manager.spawn_dash_trail(trail_pos, size=24.0)
            particle_manager.spawn_explosion(self.pos, count=22, color=self.primary_color, speed_mult=1.3)

        if enemy_group:
            shockwave_r_sq = 135.0 ** 2
            for enemy in list(enemy_group):
                if not enemy.alive():
                    continue
                diff = enemy.pos - self.pos
                if diff.length_squared() < shockwave_r_sq:
                    repel_dir = safe_normalize(diff, self.dash_dir)
                    enemy.take_damage(18.0 * self.damage_multiplier, repel_dir, knockback_force=380.0,
                                      particle_manager=particle_manager)
                    enemy.push_away_from(self.pos, push_dist=60.0)

        return True

    def update(self, dt: float, particle_manager=None):
        """Pembaruan frame fisika, perisai, cooldown, dan timer."""
        self.anim_time += dt

        if self.dash_cooldown_timer > 0.0:
            self.dash_cooldown_timer -= dt

        if self.is_dashing:
            self.dash_timer -= dt
            if particle_manager:
                particle_manager.spawn_dash_trail(self.pos, size=18.0)
            if self.dash_timer <= 0.0:
                self.is_dashing = False

        if self.i_frames > 0.0:
            self.i_frames -= dt

        if self.hit_flash_timer > 0.0:
            self.hit_flash_timer -= dt

        # Fisika Gerak
        if self.is_dashing:
            self.pos += self.vel * dt
        else:
            if self.move_dir.length_squared() > 0:
                self.acc = self.move_dir * self.acceleration
                target_hull = math.atan2(self.move_dir.y, self.move_dir.x)
                angle_diff = (target_hull - self.hull_angle + math.pi) % math.tau - math.pi
                self.hull_angle += angle_diff * min(1.0, 14.0 * dt)
            else:
                self.acc = Vector2(0, 0)

            self.vel += self.acc * dt
            self.vel *= max(0.0, 1.0 - (self.friction * dt))

            if self.vel.length() > self.speed:
                self.vel.scale_to_length(self.speed)

            self.pos += self.vel * dt

            # Partikel Thruster
            if self.move_dir.length_squared() > 0 and particle_manager:
                cos_h, sin_h = math.cos(self.hull_angle), math.sin(self.hull_angle)
                for ny in [-13, 13]:
                    nozzle_x = self.pos.x + (-24 * cos_h - ny * sin_h)
                    nozzle_y = self.pos.y + (-24 * sin_h + ny * cos_h)
                    particle_manager.spawn_thruster(Vector2(nozzle_x, nozzle_y), self.hull_angle, speed=210.0)

        # Clamping
        margin = self.radius + 8
        self.pos.x = max(margin, min(self.pos.x, ARENA_WIDTH - margin))
        self.pos.y = max(margin, min(self.pos.y, ARENA_HEIGHT - margin))
        self.rect.center = (int(self.pos.x), int(self.pos.y))

        # Regenerasi Perisai & Nanite Repair Core (Pummarola)
        if self.shield_delay_timer > 0.0:
            self.shield_delay_timer -= dt
        elif self.shield < self.max_shield:
            self.shield = min(self.max_shield, self.shield + self.shield_regen_rate * dt)

        if self.hp_regen_rate > 0.0 and self.hp < self.max_hp:
            self.hp = min(self.max_hp, self.hp + self.hp_regen_rate * dt)

        # Update Cooldown Seluruh Senjata
        for slot in self.hardpoints:
            if not slot.is_empty:
                slot.weapon.update(dt)

    def fire_weapons(self, bullet_group: pygame.sprite.Group, particle_manager,
                     enemy_group=None) -> int:
        """
        Menembakkan seluruh senjata yang siap secara otomatis.
        Catatan: Pemisahan melee fisik kini murni ditangani oleh loop tabrakan
        di main.py sehingga musuh segitiga dapat menyentuh pemain secara adil!
        """
        fired_count = 0
        cos_aim = math.cos(self.aim_angle)
        sin_aim = math.sin(self.aim_angle)

        for slot in self.hardpoints:
            if slot.is_empty:
                continue

            weapon = slot.weapon
            if weapon.can_fire():
                off = slot.local_offset
                world_offset_x = off.x * cos_aim - off.y * sin_aim
                world_offset_y = off.x * sin_aim + off.y * cos_aim
                barrel_pos = self.pos + Vector2(world_offset_x, world_offset_y)

                if weapon.fire(barrel_pos, self.aim_dir, bullet_group, particle_manager,
                               enemy_group=enemy_group, player=self):
                    fired_count += 1

        return fired_count

    def take_damage(self, amount: float, particle_manager=None, camera=None) -> bool:
        """
        Menerima damage kontak melee atau proyektil musuh.
        Menetapkan masa kebal (i-frames) tepat 0.5 detik sesuai spesifikasi.
        Menerapkan reduksi armor (Armor: 2 -> damage diterima berkurang 2).
        """
        if self.i_frames > 0.0:
            return False

        effective_damage = max(1.0, amount - self.armor)
        self.shield_delay_timer = self.shield_delay_max
        self.hit_flash_timer = 0.10
        self.i_frames = PLAYER_IFRAMES_DURATION  # 0.5 Detik Masa Kebal

        if self.shield > 0.0:
            if self.shield >= effective_damage:
                self.shield -= effective_damage
                effective_damage = 0.0
            else:
                effective_damage -= self.shield
                self.shield = 0.0

        if effective_damage > 0.0:
            self.hp -= effective_damage

        audio_service.play("player_hurt", volume=0.85, min_interval_ms=180)
        if camera:
            camera.add_shake(magnitude=7.0, duration=0.25)
        if particle_manager:
            particle_manager.spawn_sparks(self.pos, count=12, color=COLOR_RED)

        return self.hp <= 0.0

    def heal(self, amount: float):
        """Memulihkan HP mech."""
        self.hp = min(self.max_hp, self.hp + amount)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        """
        Merender Mech Pemain:
        - Bayangan oval hitam transparan di lantai
        - Sprite PNG profesional 'player_mech.png' berotasi 360° menghadap aim_angle
        - Efek berkedip transparan selama masa kebal (i-frames 0.5s)
        - Lingkaran kubah perisai bercahaya berdenyut saat perisai aktif
        """
        screen_pos = self.pos - camera_offset
        cx, cy = int(screen_pos.x), int(screen_pos.y)

        # Efek kedip transparan saat i-frames
        if self.i_frames > 0.0 and int(self.i_frames * 20) % 2 == 0:
            return

        is_flash = (self.hit_flash_timer > 0.0)

        # 1. Drop Shadow
        shadow_surf = pygame.Surface((64, 40), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow_surf, (8, 12, 20, 115), (0, 0, 64, 40))
        surface.blit(shadow_surf, (cx - 32, cy - 14))

        # 2. Energy Shield Aura (Pendaran Halus Transparan)
        if self.shield > 0.0:
            shield_pulse = math.sin(self.anim_time * 3.5) * 1.5
            s_radius = int(self.radius + 6 + shield_pulse)
            shield_surf = pygame.Surface((s_radius * 2 + 10, s_radius * 2 + 10), pygame.SRCALPHA)
            s_center = (s_radius + 5, s_radius + 5)
            s_alpha = int(18 + (self.shield / max(1.0, self.max_shield)) * 32)
            glow_c = self.primary_color
            pygame.draw.circle(shield_surf, (*glow_c[:3], s_alpha // 2), s_center, s_radius)
            pygame.draw.circle(shield_surf, (*glow_c[:3], s_alpha), s_center, max(1, s_radius - 5))
            surface.blit(shield_surf, (cx - s_radius - 5, cy - s_radius - 5))

        # 3. Render Sprite Mech PNG (atau Procedural Fallback)
        if self.base_sprite is not None:
            # Rotasi sprite (sudut pygame berkebalikan dengan orientasi kartesius matematika)
            angle_deg = -math.degrees(self.aim_angle)
            rotated_sprite = pygame.transform.rotate(self.base_sprite, angle_deg)
            rect = rotated_sprite.get_rect(center=(cx, cy))

            if is_flash:
                # White Flash Overlay
                flash_surf = rotated_sprite.copy()
                flash_surf.fill((255, 255, 255, 255), special_flags=pygame.BLEND_RGB_ADD)
                surface.blit(flash_surf, rect)
            else:
                surface.blit(rotated_sprite, rect)
        else:
            # Procedural fallback solid jika sprite gagal di-load (tanpa kawat cyan)
            pygame.draw.circle(surface, COLOR_MECH_HULL, (cx, cy), self.radius)
            pygame.draw.circle(surface, COLOR_MECH_PLATE, (cx, cy), max(2, self.radius - 4))
            tip = (cx + int(self.aim_dir.x * 24), cy + int(self.aim_dir.y * 24))
            pygame.draw.line(surface, COLOR_CYAN, (cx, cy), tip, 4)
