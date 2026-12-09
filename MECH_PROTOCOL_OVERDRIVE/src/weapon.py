"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - SISTEM SENJATA, EVOLUSI, & PROYEKTIL
=============================================================================
Fitur & Peningkatan Vampire Survivors:
1. Sprite Proyektil PNG: Menggunakan 'assets/images/bullet_laser.png'.
2. Sistem Level Senjata (Lv 1 - 5) dengan scaling stat multi-proyektil & AoE.
3. Senjata Baru:
   - Orbital Blades: Bilah energi plasma berputar mengelilingi mech.
   - Tesla Coil: Sambaran petir berkala ke musuh-musuh sekitar.
4. Sistem Evolusi Senjata (Weapon Evolution):
   - OVERDRIVE ROTARY: Gatling Gun Lv 5 + Cooling Unit (Tembakan 2.5x cepat).
   - SUPERNOVA CANNON: Plasma Launcher Lv 5 + Reactor Booster (Ledakan radiasi masif).
=============================================================================
"""

from abc import ABC, abstractmethod
import math
import os
import random
import pygame
from pygame.math import Vector2
from src.settings import (
    COLOR_CYAN, COLOR_YELLOW, COLOR_ORANGE, COLOR_MAGENTA,
    COLOR_RED, COLOR_WHITE, COLOR_SHIELD, IMG_BULLET_LASER
)
from src.sound_fx import audio_service

# Cache sprite peluru
_LASER_SPRITE = None


def get_laser_sprite():
    global _LASER_SPRITE
    if _LASER_SPRITE is None and os.path.exists(IMG_BULLET_LASER):
        try:
            _LASER_SPRITE = pygame.image.load(IMG_BULLET_LASER).convert_alpha()
        except Exception:
            _LASER_SPRITE = None
    return _LASER_SPRITE


def safe_normalize(vec: Vector2, fallback: Vector2 = None) -> Vector2:
    """Normalisasi vektor dengan aman tanpa melempar ValueError."""
    if fallback is None:
        fallback = Vector2(1, 0)
    if vec.length_squared() > 0.0001:
        return vec.normalize()
    return Vector2(fallback)


class Bullet(pygame.sprite.Sprite):
    """
    Proyektil peluru yang ditembakkan senjata pemain.
    Menggunakan sprite 'bullet_laser.png' atau rendering laser solid.
    """

    def __init__(self, pos: Vector2, direction: Vector2, speed: float, damage: float,
                 pierce: int = 1, color=COLOR_YELLOW, size: float = 4.0, lifetime: float = 2.0,
                 knockback: float = 140.0, is_missile: bool = False, aoe_radius: float = 0.0,
                 is_supernova: bool = False, is_homing: bool = False, enemy_group=None,
                 turn_rate: float = 6.5, is_plasma_ball: bool = False,
                 is_boomerang: bool = False, is_ricochet: bool = False,
                 bounces_left: int = 0, player_ref=None):
        super().__init__()
        self.pos = Vector2(pos)
        self.direction = safe_normalize(direction, Vector2(1, 0))
        self.initial_dir = Vector2(self.direction)
        # Mundurkan prev_pos 35px di belakang moncong agar musuh yang menempel langsung kena
        self.prev_pos = self.pos - self.direction * 35.0
        self.speed = speed
        self.velocity = self.direction * self.speed
        self.damage = damage
        self.pierce = pierce
        self.color = color
        self.size = size
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.knockback = knockback
        self.is_missile = is_missile
        self.aoe_radius = aoe_radius
        self.is_supernova = is_supernova
        self.is_homing = is_homing
        self.enemy_group = enemy_group
        self.turn_rate = turn_rate
        self.is_plasma_ball = is_plasma_ball
        self.is_boomerang = is_boomerang
        self.is_ricochet = is_ricochet
        self.bounces_left = bounces_left
        self.player_ref = player_ref
        self.elapsed = 0.0
        self.boomerang_returned = False
        self.spin_angle = 0.0

        self.radius = max(6, int(size * 1.5))
        self.hit_enemies = set()

        self.angle = math.atan2(self.direction.y, self.direction.x)
        self.laser_sprite = get_laser_sprite()

        self.image = pygame.Surface((self.radius * 2 + 8, self.radius * 2 + 8), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def update(self, dt: float, particle_manager=None):
        self.prev_pos = Vector2(self.pos)
        self.elapsed += dt
        self.spin_angle += 14.0 * dt
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
            return

        # Boomerang behavior (Vampire Survivors Cross / Heaven Sword style)
        if self.is_boomerang:
            # Melaju maju selama ~0.36 detik lalu berbalik arah makin cepat
            vel_factor = 1.0 - (self.elapsed / 0.36)
            vel_factor = max(-1.45, vel_factor)
            if vel_factor < 0.0 and not self.boomerang_returned:
                self.boomerang_returned = True
                self.hit_enemies.clear()  # Dapat menebas musuh lagi saat perjalanan balik!
            self.velocity = self.initial_dir * (self.speed * vel_factor)
            if abs(vel_factor) > 0.05:
                self.direction = safe_normalize(self.velocity, self.initial_dir)

        # Ricochet behavior (Vampire Survivors Runetracer / NO FUTURE style)
        elif self.is_ricochet and self.bounces_left > 0:
            center_x = self.player_ref.pos.x if self.player_ref else self.pos.x
            center_y = self.player_ref.pos.y if self.player_ref else self.pos.y
            bound_w, bound_h = 560.0, 320.0
            bounced = False
            if (self.pos.x < center_x - bound_w and self.velocity.x < 0) or (self.pos.x > center_x + bound_w and self.velocity.x > 0):
                self.velocity.x = -self.velocity.x
                bounced = True
            if (self.pos.y < center_y - bound_h and self.velocity.y < 0) or (self.pos.y > center_y + bound_h and self.velocity.y > 0):
                self.velocity.y = -self.velocity.y
                bounced = True
            if bounced:
                self.bounces_left -= 1
                self.hit_enemies.clear()
                self.direction = safe_normalize(self.velocity, self.direction)
                self.angle = math.atan2(self.direction.y, self.direction.x)
                if particle_manager:
                    particle_manager.spawn_sparks(self.pos, count=8, color=self.color)

        # Homing behavior: kemudikan proyektil ke arah musuh terdekat
        elif self.is_homing and self.enemy_group:
            closest_enemy = None
            min_dist_sq = 550.0 ** 2
            for enemy in self.enemy_group:
                if not enemy.alive() or enemy in self.hit_enemies:
                    continue
                d_sq = (enemy.pos - self.pos).length_squared()
                if d_sq < min_dist_sq:
                    min_dist_sq = d_sq
                    closest_enemy = enemy

            if closest_enemy:
                target_vec = closest_enemy.pos - self.pos
                desired_ang = math.atan2(target_vec.y, target_vec.x)
                angle_diff = (desired_ang - self.angle + math.pi) % math.tau - math.pi
                max_turn = self.turn_rate * dt
                turn = max(-max_turn, min(max_turn, angle_diff))
                self.angle += turn
                self.direction = Vector2(math.cos(self.angle), math.sin(self.angle))
                self.velocity = self.direction * self.speed

        self.pos += self.velocity * dt
        self.rect.center = (int(self.pos.x), int(self.pos.y))

        if self.is_missile and particle_manager and random.random() < 0.6:
            p_color = self.color if self.is_homing else COLOR_ORANGE
            particle_manager.spawn_thruster(self.pos - self.direction * 10, self.angle + math.pi, speed=60.0, color=p_color)

        if (self.is_plasma_ball or self.is_boomerang or self.is_ricochet) and particle_manager and random.random() < 0.35:
            particle_manager.spawn_sparks(self.pos, count=1, color=self.color)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        cx, cy = int(screen_pos.x), int(screen_pos.y)

        if self.is_boomerang:
            # Cakram Bumerang / Seraphim Glaive 4-Bilah Berputar
            r = int(self.radius * 1.45)
            pygame.draw.circle(surface, (*self.color[:3], 90), (cx, cy), r + 3, 2)
            for i in range(4):
                ang = self.spin_angle + i * (math.pi / 2.0)
                tip_x = cx + int(math.cos(ang) * r)
                tip_y = cy + int(math.sin(ang) * r)
                side_x = cx + int(math.cos(ang + 0.45) * (r * 0.45))
                side_y = cy + int(math.sin(ang + 0.45) * (r * 0.45))
                pygame.draw.polygon(surface, self.color, [(cx, cy), (side_x, side_y), (tip_x, tip_y)])
            pygame.draw.circle(surface, COLOR_WHITE, (cx, cy), max(3, int(r * 0.35)))
            return

        if self.is_ricochet:
            # Berkas Prisma Pantul (Runetracer / NO FUTURE)
            cos_a, sin_a = math.cos(self.angle), math.sin(self.angle)
            length = self.size * 4.5
            p1 = (cx + int(length * cos_a), cy + int(length * sin_a))
            p2 = (cx - int(length * cos_a), cy - int(length * sin_a))
            pygame.draw.line(surface, self.color, p2, p1, int(self.size * 2.2))
            pygame.draw.line(surface, COLOR_WHITE, p2, p1, max(2, int(self.size)))
            pygame.draw.circle(surface, COLOR_WHITE, p1, 4)
            return

        if self.is_supernova:
            # Bola antimateri raksasa berputar
            pulse_r = int(self.radius * 2.2 + 3 * math.sin(pygame.time.get_ticks() * 0.02))
            pygame.draw.circle(surface, (255, 60, 0, 180), (cx, cy), pulse_r)
            pygame.draw.circle(surface, COLOR_YELLOW, (cx, cy), int(pulse_r * 0.7))
            pygame.draw.circle(surface, COLOR_WHITE, (cx, cy), int(pulse_r * 0.4))
            return

        if self.is_plasma_ball:
            # Bola plasma ungu/magenta berdenyut
            pulse_r = int(self.radius * 1.5 + 2 * math.sin(pygame.time.get_ticks() * 0.015))
            pygame.draw.circle(surface, (*self.color[:3], 130), (cx, cy), pulse_r + 4)
            pygame.draw.circle(surface, self.color, (cx, cy), pulse_r)
            pygame.draw.circle(surface, (255, 230, 255), (cx, cy), max(2, int(pulse_r * 0.5)))
            return

        if self.is_homing:
            # Rudal mikro berpemandu (ujung hijau terang + sirip kendali)
            cos_a, sin_a = math.cos(self.angle), math.sin(self.angle)
            tip = (cx + int(10 * cos_a), cy + int(10 * sin_a))
            tail = (cx - int(8 * cos_a), cy - int(8 * sin_a))
            pygame.draw.line(surface, (30, 45, 35), tail, tip, 5)
            pygame.draw.line(surface, self.color, tail, tip, 3)
            pygame.draw.circle(surface, COLOR_WHITE, tip, 2)
            return

        if self.is_missile:
            # Rudal berpahat
            cos_a, sin_a = math.cos(self.angle), math.sin(self.angle)
            tip = (cx + int(12 * cos_a), cy + int(12 * sin_a))
            tail = (cx - int(10 * cos_a), cy - int(10 * sin_a))
            pygame.draw.line(surface, (50, 50, 60), tail, tip, 6)
            pygame.draw.line(surface, COLOR_RED, tail, tip, 3)
            pygame.draw.circle(surface, COLOR_WHITE, tip, 3)
            return

        if self.laser_sprite is not None and self.color == COLOR_YELLOW:
            # Gunakan sprite PNG berotasi
            angle_deg = -math.degrees(self.angle)
            rotated = pygame.transform.rotate(self.laser_sprite, angle_deg)
            rect = rotated.get_rect(center=(cx, cy))
            surface.blit(rotated, rect)
        else:
            # Procedural fallback laser
            cos_a, sin_a = math.cos(self.angle), math.sin(self.angle)
            length = self.size * 3.5
            p1 = (cx + int(length * cos_a), cy + int(length * sin_a))
            p2 = (cx - int(length * cos_a), cy - int(length * sin_a))
            pygame.draw.line(surface, self.color, p2, p1, int(self.size * 2))
            pygame.draw.line(surface, COLOR_WHITE, p2, p1, max(2, int(self.size * 0.8)))


class BaseWeapon(ABC):
    """Class dasar abstrak untuk seluruh senjata pemain."""

    def __init__(self, name: str, base_damage: float, fire_rate: float,
                 bullet_speed: float, spread_deg: float = 0.0, pierce: int = 1,
                 knockback: float = 120.0, bullet_color=COLOR_YELLOW,
                 description: str = "", icon_name: str = "gun"):
        self.name = name
        self.base_damage = base_damage
        self.fire_rate = fire_rate
        self.bullet_speed = bullet_speed
        self.spread_deg = spread_deg
        self.pierce = pierce
        self.knockback = knockback
        self.bullet_color = bullet_color
        self.description = description
        self.icon_name = icon_name

        self.level = 1
        self.max_level = 5
        self.is_evolved = False

        self.cooldown_timer = 0.0
        self.hardpoint_offset = Vector2(0, 0)
        self.hardpoint_index = 0

        self.damage_multiplier = 1.0
        self.cooldown_multiplier = 1.0

    @property
    def current_damage(self) -> float:
        # Damage scaling per level (+20% per level)
        level_bonus = 1.0 + (self.level - 1) * 0.22
        return self.base_damage * level_bonus * self.damage_multiplier

    @property
    def cooldown(self) -> float:
        base_cd = 1.0 / max(0.1, self.fire_rate)
        # Cooldown reduction scaling per level
        level_cdr = max(0.65, 1.0 - (self.level - 1) * 0.06)
        return max(0.04, base_cd * level_cdr * self.cooldown_multiplier)

    def can_fire(self) -> bool:
        return self.cooldown_timer <= 0.0

    def update(self, dt: float):
        if self.cooldown_timer > 0.0:
            self.cooldown_timer -= dt

    def upgrade(self) -> bool:
        if self.level < self.max_level:
            self.level += 1
            return True
        return False

    @abstractmethod
    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        pass


class GatlingGun(BaseWeapon):
    """
    Senjata Utama Rapid-Fire Kinetic Gatling Gun.
    Evolusi ke: OVERDRIVE ROTARY.
    """

    def __init__(self):
        super().__init__(
            name="Gatling Gun",
            base_damage=16.0,
            fire_rate=6.5,
            bullet_speed=860.0,
            spread_deg=6.0,
            pierce=1,
            knockback=140.0,
            bullet_color=COLOR_YELLOW,
            description="Meriam putar berkecepatan tinggi yang memuntahkan peluru secara konstan ke musuh terdekat.",
            icon_name="gatling"
        )
        self.barrel_count = 1

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            if self.level == 3:
                self.barrel_count = 2
            elif self.level == 5:
                self.barrel_count = 3
                self.pierce = 2
        return success

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        if not self.can_fire():
            return False

        pl = kwargs.get("player") or getattr(self, "player", None)
        extra_p = getattr(pl, "extra_pierce", 0) if pl else 0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0

        base_angle = math.atan2(aim_dir.y, aim_dir.x)
        angles = [0.0] if self.barrel_count == 1 else ([-5.0, 5.0] if self.barrel_count == 2 else [-8.0, 0.0, 8.0])

        for off_deg in angles:
            spr = math.radians(off_deg + random.uniform(-self.spread_deg, self.spread_deg))
            cs, sn = math.cos(spr), math.sin(spr)
            final_dir = safe_normalize(Vector2(
                aim_dir.x * cs - aim_dir.y * sn,
                aim_dir.x * sn + aim_dir.y * cs
            ), aim_dir)

            bullet = Bullet(
                pos=barrel_pos,
                direction=final_dir,
                speed=self.bullet_speed,
                damage=self.current_damage,
                pierce=self.pierce + extra_p,
                color=self.bullet_color,
                size=4.5,
                lifetime=1.8,
                knockback=self.knockback * kb_mult
            )
            bullet_group.add(bullet)

        if particle_manager:
            particle_manager.spawn_muzzle_flash(barrel_pos, base_angle, color=COLOR_YELLOW)
        audio_service.play("shoot_gatling", volume=0.55)

        self.cooldown_timer = self.cooldown
        return True


class OverdriveRotary(BaseWeapon):
    """
    EVOLUSI SENJATA 1: OVERDRIVE ROTARY (Gatling Gun Lv 5 + Cooling Unit).
    Menembak 4 berkas laser tanpa henti 2.5x lebih cepat dengan penetrasi tak terbatas!
    """

    def __init__(self):
        super().__init__(
            name="OVERDRIVE ROTARY",
            base_damage=28.0,
            fire_rate=14.0,
            bullet_speed=1100.0,
            spread_deg=8.0,
            pierce=5,
            knockback=190.0,
            bullet_color=COLOR_CYAN,
            description="[EVOLUTION] Senjata super rotary tanpa jeda dengan 4 laras hyper-velocity laser!",
            icon_name="rotary_evo"
        )
        self.is_evolved = True
        self.level = 5

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        if not self.can_fire():
            return False

        pl = kwargs.get("player") or getattr(self, "player", None)
        extra_p = getattr(pl, "extra_pierce", 0) if pl else 0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0

        for off_deg in [-10.0, -3.0, 3.0, 10.0]:
            spr = math.radians(off_deg + random.uniform(-3.0, 3.0))
            cs, sn = math.cos(spr), math.sin(spr)
            final_dir = safe_normalize(Vector2(
                aim_dir.x * cs - aim_dir.y * sn,
                aim_dir.x * sn + aim_dir.y * cs
            ), aim_dir)

            bullet = Bullet(
                pos=barrel_pos,
                direction=final_dir,
                speed=self.bullet_speed,
                damage=self.current_damage,
                pierce=self.pierce + extra_p,
                color=COLOR_CYAN,
                size=5.5,
                lifetime=2.0,
                knockback=self.knockback * kb_mult
            )
            bullet_group.add(bullet)

        if particle_manager:
            particle_manager.spawn_muzzle_flash(barrel_pos, math.atan2(aim_dir.y, aim_dir.x), color=COLOR_CYAN)
        audio_service.play("shoot_laser", volume=0.7)

        self.cooldown_timer = self.cooldown
        return True


class PlasmaLauncher(BaseWeapon):
    """
    Peluncur mortir plasma dengan ledakan area masif (AoE).
    Evolusi ke: SUPERNOVA CANNON.
    """

    def __init__(self):
        super().__init__(
            name="Plasma Launcher",
            base_damage=75.0,
            fire_rate=1.1,
            bullet_speed=520.0,
            spread_deg=4.0,
            pierce=1,
            knockback=300.0,
            bullet_color=COLOR_ORANGE,
            description="Meluncurkan bola plasma berat yang meledak menghasilkan damage area masif.",
            icon_name="plasma"
        )
        self.aoe_radius = 85.0

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            self.aoe_radius += 18.0
        return success

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        if not self.can_fire():
            return False

        pl = kwargs.get("player") or getattr(self, "player", None)
        extra_p = getattr(pl, "extra_pierce", 0) if pl else 0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0
        aoe_mult = getattr(pl, "aoe_radius_mult", 1.0) if pl else 1.0

        missile = Bullet(
            pos=barrel_pos,
            direction=aim_dir,
            speed=self.bullet_speed,
            damage=self.current_damage,
            pierce=1 + extra_p,
            color=self.bullet_color,
            size=6.5,
            lifetime=2.5,
            knockback=self.knockback * kb_mult,
            is_missile=True,
            aoe_radius=self.aoe_radius * aoe_mult
        )
        bullet_group.add(missile)

        if particle_manager:
            particle_manager.spawn_muzzle_flash(barrel_pos, math.atan2(aim_dir.y, aim_dir.x), color=COLOR_ORANGE)
        audio_service.play("shoot_missile", volume=0.85)

        self.cooldown_timer = self.cooldown
        return True


# Alias kompatibilitas
MissilePod = PlasmaLauncher


class SupernovaCannon(BaseWeapon):
    """
    EVOLUSI SENJATA 2: SUPERNOVA CANNON (Plasma Launcher Lv 5 + Reactor Booster).
    Menembakkan bola antimateri nuklir yang meledak dahsyat dan meninggalkan zona api radiasi!
    """

    def __init__(self):
        super().__init__(
            name="SUPERNOVA CANNON",
            base_damage=160.0,
            fire_rate=1.4,
            bullet_speed=560.0,
            spread_deg=0.0,
            pierce=1,
            knockback=450.0,
            bullet_color=COLOR_RED,
            description="[EVOLUTION] Meriam fusi supernova dengan ledakan antimateri dahsyat beradius raksasa.",
            icon_name="supernova_evo"
        )
        self.is_evolved = True
        self.level = 5
        self.aoe_radius = 160.0

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        if not self.can_fire():
            return False

        pl = kwargs.get("player") or getattr(self, "player", None)
        extra_p = getattr(pl, "extra_pierce", 0) if pl else 0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0
        aoe_mult = getattr(pl, "aoe_radius_mult", 1.0) if pl else 1.0

        bullet = Bullet(
            pos=barrel_pos,
            direction=aim_dir,
            speed=self.bullet_speed,
            damage=self.current_damage,
            pierce=1 + extra_p,
            color=COLOR_RED,
            size=9.0,
            lifetime=2.2,
            knockback=self.knockback * kb_mult,
            is_missile=True,
            aoe_radius=self.aoe_radius * aoe_mult,
            is_supernova=True
        )
        bullet_group.add(bullet)

        if particle_manager:
            particle_manager.spawn_explosion(barrel_pos, count=12, color=COLOR_ORANGE, speed_mult=0.6)
        audio_service.play("shoot_missile", volume=1.0)

        self.cooldown_timer = self.cooldown
        return True


class OrbitalBlades(BaseWeapon):
    """
    Bilah plasma berputar mengelilingi bodi Mech.
    Memotong musuh yang mendekat secara berkelanjutan.
    """

    def __init__(self):
        super().__init__(
            name="Orbital Blades",
            base_damage=26.0,
            fire_rate=1.0,
            bullet_speed=0.0,
            description="Bilah perisai energi yang berputar mengelilingi mech dan memotong musuh yang mendekat.",
            icon_name="blades"
        )
        self.blade_count = 2
        self.orbit_angle = 0.0
        self.orbit_radius = 70.0
        self.hit_cooldowns = {}

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            if self.level in [3, 5]:
                self.blade_count += 1
            self.orbit_radius += 6.0
        return success

    def update(self, dt: float):
        super().update(dt)
        self.orbit_angle += 3.8 * dt

        # Kurangi timer cooldown hit per musuh
        to_del = []
        for e, t in self.hit_cooldowns.items():
            self.hit_cooldowns[e] = t - dt
            if self.hit_cooldowns[e] <= 0:
                to_del.append(e)
        for e in to_del:
            del self.hit_cooldowns[e]

    def check_enemy_collisions(self, player_pos: Vector2, enemy_group, particle_manager):
        """Memotong musuh yang menyentuh orbit bilah energi."""
        step = math.tau / self.blade_count
        blade_positions = []
        for i in range(self.blade_count):
            ang = self.orbit_angle + i * step
            bx = player_pos.x + math.cos(ang) * self.orbit_radius
            by = player_pos.y + math.sin(ang) * self.orbit_radius
            blade_positions.append(Vector2(bx, by))

        for enemy in list(enemy_group):
            if not enemy.alive() or self.hit_cooldowns.get(enemy, 0.0) > 0.0:
                continue
            for b_pos in blade_positions:
                if (enemy.pos - b_pos).length_squared() < ((enemy.radius + 14.0) ** 2):
                    knock = safe_normalize(enemy.pos - player_pos, Vector2(1, 0))
                    enemy.take_damage(self.current_damage, knock, knockback_force=200.0, particle_manager=particle_manager)
                    self.hit_cooldowns[enemy] = 0.35
                    if particle_manager:
                        particle_manager.spawn_sparks(b_pos, direction=knock, count=6, color=COLOR_CYAN)
                    break

    def draw_orbit(self, surface: pygame.Surface, player_pos: Vector2, camera_offset: Vector2):
        """Menggambar bilah-bilah energi yang berputar."""
        screen_player = player_pos - camera_offset
        step = math.tau / self.blade_count

        for i in range(self.blade_count):
            ang = self.orbit_angle + i * step
            bx = int(screen_player.x + math.cos(ang) * self.orbit_radius)
            by = int(screen_player.y + math.sin(ang) * self.orbit_radius)

            # Gambar bilah sabit energi cyan-putih
            pygame.draw.circle(surface, (0, 229, 255, 90), (bx, by), 12)
            pygame.draw.circle(surface, COLOR_CYAN, (bx, by), 8)
            pygame.draw.circle(surface, COLOR_WHITE, (bx, by), 4)

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        return False  # Senjata pasif kontinu


class TeslaCoil(BaseWeapon):
    """
    Kumparan Listrik Tesla yang menyambar musuh-musuh sekitar secara berkala.
    """

    def __init__(self):
        super().__init__(
            name="Tesla Coil",
            base_damage=42.0,
            fire_rate=0.9,
            bullet_speed=0.0,
            description="Memancarkan sengatan kilat plasma berantai ke beberapa musuh di sekitar secara berkala.",
            icon_name="tesla"
        )
        self.target_count = 2
        self.zap_range = 380.0

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            if self.level in [3, 5]:
                self.target_count += 1
            self.zap_range += 35.0
        return success

    def trigger_zap(self, player_pos: Vector2, enemy_group, particle_manager, surface, camera_offset):
        """Menyengat sejumlah musuh terdekat dengan petir."""
        if not self.can_fire():
            return

        nearby = []
        for e in enemy_group:
            if e.alive():
                dist = (e.pos - player_pos).length()
                if dist <= self.zap_range:
                    nearby.append((dist, e))

        if not nearby:
            return

        nearby.sort(key=lambda x: x[0])
        targets = nearby[:self.target_count]

        for _, enemy in targets:
            knock = safe_normalize(enemy.pos - player_pos, Vector2(1, 0))
            enemy.take_damage(self.current_damage, knock, knockback_force=160.0, particle_manager=particle_manager)

            # Gambar kilatan petir zigzag
            p1 = player_pos - camera_offset
            p2 = enemy.pos - camera_offset
            mid = (p1 + p2) / 2.0 + Vector2(random.uniform(-18, 18), random.uniform(-18, 18))
            pygame.draw.line(surface, COLOR_CYAN, (int(p1.x), int(p1.y)), (int(mid.x), int(mid.y)), 3)
            pygame.draw.line(surface, COLOR_WHITE, (int(mid.x), int(mid.y)), (int(p2.x), int(p2.y)), 2)

            if particle_manager:
                particle_manager.spawn_sparks(enemy.pos, count=8, color=COLOR_CYAN)

        audio_service.play("shoot_laser", volume=0.7)
        self.cooldown_timer = self.cooldown

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, enemy_group=None, player=None) -> bool:
        return False


class FlakShotgun(BaseWeapon):
    """
    Starting Weapon IRONCLAD: Flak Shotgun.
    Tembakan menyebar 5 peluru jarak dekat berdaya tolak kinetik dahsyat.
    """

    def __init__(self):
        super().__init__(
            name="Flak Shotgun",
            base_damage=22.0,
            fire_rate=1.45,
            bullet_speed=720.0,
            spread_deg=22.0,
            pierce=1,
            knockback=250.0,
            bullet_color=COLOR_ORANGE,
            description="Tembakan menyebar 5 peluru jarak dekat dengan daya tolak kinetik dahsyat.",
            icon_name="shotgun"
        )
        self.pellet_count = 5

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            if self.level == 3:
                self.pellet_count = 6
            elif self.level == 5:
                self.pellet_count = 7
                self.pierce = 2
        return success

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, enemy_group=None, player=None) -> bool:
        if not self.can_fire():
            return False

        pl = player or getattr(self, "player", None)
        extra_p = getattr(pl, "extra_pierce", 0) if pl else 0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0

        base_angle = math.atan2(aim_dir.y, aim_dir.x)
        spread_step = 36.0 / max(1, self.pellet_count - 1)
        half_spread = 18.0

        for i in range(self.pellet_count):
            deg = -half_spread + i * spread_step + random.uniform(-2.5, 2.5)
            rad = base_angle + math.radians(deg)
            p_dir = safe_normalize(Vector2(math.cos(rad), math.sin(rad)), aim_dir)

            bullet = Bullet(
                pos=barrel_pos,
                direction=p_dir,
                speed=self.bullet_speed * random.uniform(0.92, 1.08),
                damage=self.current_damage,
                pierce=self.pierce + extra_p,
                color=self.bullet_color,
                size=4.5,
                lifetime=0.62,
                knockback=self.knockback * kb_mult
            )
            bullet_group.add(bullet)

        if particle_manager:
            particle_manager.spawn_muzzle_flash(barrel_pos, base_angle, color=COLOR_ORANGE)
            particle_manager.spawn_sparks(barrel_pos, direction=aim_dir, count=8, color=COLOR_ORANGE)
        audio_service.play("shoot_gatling", volume=0.75)

        self.cooldown_timer = self.cooldown
        return True


class HomingMissiles(BaseWeapon):
    """
    Starting Weapon SPECTER-X: Homing Missiles.
    Rudal berpemandu yang otomatis membelok mengejar musuh terdekat.
    """

    def __init__(self):
        super().__init__(
            name="Homing Missiles",
            base_damage=34.0,
            fire_rate=1.85,
            bullet_speed=530.0,
            spread_deg=10.0,
            pierce=1,
            knockback=150.0,
            bullet_color=(57, 255, 20),
            description="Rudal berpemandu yang otomatis membelok mengejar musuh terdekat.",
            icon_name="homing"
        )
        self.missile_count = 1

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            if self.level == 3:
                self.missile_count = 2
            elif self.level == 5:
                self.missile_count = 3
        return success

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, enemy_group=None, player=None) -> bool:
        if not self.can_fire():
            return False

        pl = player or getattr(self, "player", None)
        extra_p = getattr(pl, "extra_pierce", 0) if pl else 0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0
        aoe_mult = getattr(pl, "aoe_radius_mult", 1.0) if pl else 1.0

        base_angle = math.atan2(aim_dir.y, aim_dir.x)
        offsets = [0.0] if self.missile_count == 1 else ([-12.0, 12.0] if self.missile_count == 2 else [-18.0, 0.0, 18.0])

        for off_deg in offsets:
            rad = base_angle + math.radians(off_deg + random.uniform(-3.0, 3.0))
            p_dir = safe_normalize(Vector2(math.cos(rad), math.sin(rad)), aim_dir)

            bullet = Bullet(
                pos=barrel_pos,
                direction=p_dir,
                speed=self.bullet_speed,
                damage=self.current_damage,
                pierce=self.pierce + extra_p,
                color=self.bullet_color,
                size=5.5,
                lifetime=2.4,
                knockback=self.knockback * kb_mult,
                is_missile=True,
                aoe_radius=42.0 * aoe_mult,
                is_homing=True,
                enemy_group=enemy_group
            )
            bullet_group.add(bullet)

        if particle_manager:
            particle_manager.spawn_muzzle_flash(barrel_pos, base_angle, color=self.bullet_color)
        audio_service.play("shoot_missile", volume=0.7)

        self.cooldown_timer = self.cooldown
        return True


class PlasmaCannon(BaseWeapon):
    """
    Starting Weapon NOVA PRIME: Plasma Cannon.
    Bola energi lambat yang meledak besar menghasilkan damage radiasi area masif.
    """

    def __init__(self):
        super().__init__(
            name="Plasma Cannon",
            base_damage=85.0,
            fire_rate=1.1,
            bullet_speed=430.0,
            spread_deg=3.0,
            pierce=1,
            knockback=320.0,
            bullet_color=(192, 75, 255),
            description="Bola energi lambat yang meledak besar menghasilkan damage radiasi area masif.",
            icon_name="plasma_cannon"
        )
        self.aoe_radius = 95.0

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            self.aoe_radius += 20.0
            if self.level == 5:
                self.pierce = 2
        return success

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, enemy_group=None, player=None) -> bool:
        if not self.can_fire():
            return False

        pl = player or getattr(self, "player", None)
        extra_p = getattr(pl, "extra_pierce", 0) if pl else 0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0
        aoe_mult = getattr(pl, "aoe_radius_mult", 1.0) if pl else 1.0

        bullet = Bullet(
            pos=barrel_pos,
            direction=aim_dir,
            speed=self.bullet_speed,
            damage=self.current_damage,
            pierce=self.pierce + extra_p,
            color=self.bullet_color,
            size=7.5,
            lifetime=2.5,
            knockback=self.knockback * kb_mult,
            is_missile=True,
            aoe_radius=self.aoe_radius * aoe_mult,
            is_plasma_ball=True
        )
        bullet_group.add(bullet)

        if particle_manager:
            particle_manager.spawn_muzzle_flash(barrel_pos, math.atan2(aim_dir.y, aim_dir.x), color=self.bullet_color)
        audio_service.play("shoot_missile", volume=0.85)

        self.cooldown_timer = self.cooldown
        return True


class ArcLightning(TeslaCoil):
    """
    Starting Weapon TESLA-VOLT: Arc Lightning.
    Petir menyambar yang melompat ke 3-4 musuh terdekat.
    """

    def __init__(self):
        super().__init__()
        self.name = "Arc Lightning"
        self.base_damage = 44.0
        self.fire_rate = 1.0
        self.target_count = 3
        self.zap_range = 400.0
        self.bullet_color = (255, 235, 59)
        self.description = "Petir menyambar yang melompat ke 3-4 musuh terdekat menghasilkan efek kejut listrik."
        self.icon_name = "arc_lightning"

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            if self.level in [3, 5]:
                self.target_count += 1
            self.zap_range += 40.0
        return success

    def trigger_zap(self, player_pos: Vector2, enemy_group, particle_manager, surface, camera_offset, player=None):
        if not self.can_fire():
            return

        pl = player or getattr(self, "player", None)
        extra_chain = getattr(pl, "extra_chain", 0) if pl else 0
        total_targets = self.target_count + extra_chain

        alive_enemies = [e for e in enemy_group if e.alive()]
        if not alive_enemies:
            return

        alive_enemies.sort(key=lambda e: (e.pos - player_pos).length_squared())
        first_candidates = [e for e in alive_enemies if (e.pos - player_pos).length() <= self.zap_range]
        if not first_candidates:
            return

        chained_targets = [first_candidates[0]]
        remaining = [e for e in alive_enemies if e != first_candidates[0]]

        while len(chained_targets) < total_targets and remaining:
            last_target = chained_targets[-1]
            remaining.sort(key=lambda e: (e.pos - last_target.pos).length_squared())
            next_target = remaining[0]
            if (next_target.pos - last_target.pos).length() <= 300.0:
                chained_targets.append(next_target)
                remaining.pop(0)
            else:
                break

        current_source_pos = player_pos
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0
        for enemy in chained_targets:
            knock = safe_normalize(enemy.pos - current_source_pos, Vector2(1, 0))
            enemy.take_damage(self.current_damage, knock, knockback_force=170.0 * kb_mult, particle_manager=particle_manager)

            p1 = current_source_pos - camera_offset
            p2 = enemy.pos - camera_offset
            mid = (p1 + p2) / 2.0 + Vector2(random.uniform(-16, 16), random.uniform(-16, 16))
            pygame.draw.line(surface, (255, 235, 59), (int(p1.x), int(p1.y)), (int(mid.x), int(mid.y)), 3)
            pygame.draw.line(surface, COLOR_WHITE, (int(mid.x), int(mid.y)), (int(p2.x), int(p2.y)), 2)

            if particle_manager:
                particle_manager.spawn_sparks(enemy.pos, count=8, color=(255, 235, 59))

            current_source_pos = enemy.pos

        audio_service.play("shoot_laser", volume=0.75)
        self.cooldown_timer = self.cooldown


class ThunderlordMatrix(ArcLightning):
    """
    EVOLUSI SENJATA 3: THUNDERLORD MATRIX (Tesla Coil / Arc Lightning Lv 5 + Overclock Duplicator).
    Terinspirasi dari Thunder Loop (Vampire Survivors):
    Menyambar hingga 8 musuh sekaligus dengan petir berantai emas-cyan dan ledakan elektromagnetik!
    """

    def __init__(self):
        super().__init__()
        self.name = "THUNDERLORD MATRIX"
        self.base_damage = 95.0
        self.fire_rate = 1.45
        self.target_count = 7
        self.zap_range = 520.0
        self.bullet_color = (0, 255, 230)
        self.description = "[EVOLUTION] Badai petir berantai ganda yang menyambar 8 target dengan ledakan kejut plasma!"
        self.icon_name = "thunder_evo"
        self.is_evolved = True
        self.level = 5


class AegisVortex(OrbitalBlades):
    """
    EVOLUSI SENJATA 4: AEGIS VORTEX (Orbital Blades Lv 5 + Sub-Zero Capacitor).
    Terinspirasi dari Unholy Vespers (Vampire Survivors):
    6 bilah gergaji plasma merah-sian yang berputar tanpa henti dengan kecepatan ganda!
    """

    def __init__(self):
        super().__init__()
        self.name = "AEGIS VORTEX"
        self.base_damage = 54.0
        self.blade_count = 6
        self.orbit_radius = 105.0
        self.bullet_color = (255, 45, 110)
        self.description = "[EVOLUTION] Cincin badai 6 gergaji plasma abadi berkecepatan tinggi yang mencabik semua musuh!"
        self.icon_name = "aegis_evo"
        self.is_evolved = True
        self.level = 5

    def update(self, dt: float):
        super().update(dt)
        self.orbit_angle += 3.2 * dt  # Putaran ekstra cepat

    def draw_orbit(self, surface: pygame.Surface, player_pos: Vector2, camera_offset: Vector2):
        screen_player = player_pos - camera_offset
        cx, cy = int(screen_player.x), int(screen_player.y)
        pygame.draw.circle(surface, (255, 45, 110, 45), (cx, cy), int(self.orbit_radius), 2)
        step = math.tau / self.blade_count
        for i in range(self.blade_count):
            ang = self.orbit_angle + i * step
            bx = int(screen_player.x + math.cos(ang) * self.orbit_radius)
            by = int(screen_player.y + math.sin(ang) * self.orbit_radius)
            pygame.draw.circle(surface, (255, 45, 110), (bx, by), 14)
            pygame.draw.circle(surface, COLOR_CYAN, (bx, by), 9)
            pygame.draw.circle(surface, COLOR_WHITE, (bx, by), 4)


class GravityChakram(BaseWeapon):
    """
    SENJATA BARU 1 (Vampire Survivors: Cross): GRAVITY CHAKRAM.
    Melempar cakram energi berputar yang melesat maju lalu berbalik arah (boomerang)
    menembus seluruh barisan musuh di layar!
    Evolusi ke: SERAPHIM GLAIVE (dengan Targeting Matrix / Clover).
    """

    def __init__(self):
        super().__init__(
            name="Gravity Chakram",
            base_damage=36.0,
            fire_rate=1.35,
            bullet_speed=640.0,
            spread_deg=10.0,
            pierce=12,
            knockback=190.0,
            bullet_color=(0, 245, 212),
            description="Cakram bumerang kuantum yang melesat maju lalu membalik menebas barisan musuh.",
            icon_name="chakram"
        )
        self.disc_count = 1

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            if self.level in [3, 5]:
                self.disc_count += 1
        return success

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        if not self.can_fire():
            return False

        pl = kwargs.get("player") or getattr(self, "player", None)
        extra_proj = getattr(pl, "extra_projectiles", 0) if pl else 0
        vel_mult = getattr(pl, "projectile_speed_mult", 1.0) if pl else 1.0
        dur_mult = getattr(pl, "duration_multiplier", 1.0) if pl else 1.0
        kb_mult = getattr(pl, "knockback_multiplier", 1.0) if pl else 1.0
        total_discs = self.disc_count + extra_proj

        base_angle = math.atan2(aim_dir.y, aim_dir.x)
        for i in range(total_discs):
            offset = (i - (total_discs - 1) / 2.0) * 18.0
            rad = base_angle + math.radians(offset)
            p_dir = safe_normalize(Vector2(math.cos(rad), math.sin(rad)), aim_dir)
            bullet = Bullet(
                pos=barrel_pos,
                direction=p_dir,
                speed=self.bullet_speed * vel_mult,
                damage=self.current_damage,
                pierce=self.pierce,
                color=self.bullet_color,
                size=7.0,
                lifetime=2.4 * dur_mult,
                knockback=self.knockback * kb_mult,
                is_boomerang=True
            )
            bullet_group.add(bullet)

        audio_service.play("shoot_laser", volume=0.65)
        self.cooldown_timer = self.cooldown
        return True


class SeraphimGlaive(GravityChakram):
    """
    EVOLUSI SENJATA 5: SERAPHIM GLAIVE (Gravity Chakram Lv 5 + Targeting Matrix).
    Terinspirasi dari Heaven Sword (Vampire Survivors):
    Bilah bumerang raksasa berlapis emas yang menebas kritis dengan ukuran & jumlah masif!
    """

    def __init__(self):
        super().__init__()
        self.name = "SERAPHIM GLAIVE"
        self.base_damage = 92.0
        self.fire_rate = 1.75
        self.disc_count = 3
        self.pierce = 99
        self.bullet_color = (255, 215, 0)
        self.description = "[EVOLUTION] 3 Glaive bumerang raksasa emas yang menebas bolak-balik dengan damage kritikal!"
        self.icon_name = "seraphim_evo"
        self.is_evolved = True
        self.level = 5


class RicochetPrism(BaseWeapon):
    """
    SENJATA BARU 2 (Vampire Survivors: Runetracer): RICOCHET PRISM.
    Menembakkan berkas laser berlian yang menembus semua musuh dan memantul
    berkali-kali di tepi layar pertempuran!
    Evolusi ke: QUANTUM PRISM MATRIX (dengan Sub-Zero Capacitor / Spellbinder).
    """

    def __init__(self):
        super().__init__(
            name="Ricochet Prism",
            base_damage=30.0,
            fire_rate=1.25,
            bullet_speed=760.0,
            spread_deg=25.0,
            pierce=99,
            knockback=130.0,
            bullet_color=(244, 114, 182),
            description="Sinar prisma berlian yang menembus seluruh musuh dan memantul di tepian layar.",
            icon_name="prism"
        )
        self.beam_count = 1
        self.bounces = 4

    def upgrade(self) -> bool:
        success = super().upgrade()
        if success:
            self.bounces += 1
            if self.level in [3, 5]:
                self.beam_count += 1
        return success

    def fire(self, barrel_pos: Vector2, aim_dir: Vector2, bullet_group: pygame.sprite.Group,
             particle_manager, *args, **kwargs) -> bool:
        if not self.can_fire():
            return False

        pl = kwargs.get("player") or getattr(self, "player", None)
        extra_proj = getattr(pl, "extra_projectiles", 0) if pl else 0
        vel_mult = getattr(pl, "projectile_speed_mult", 1.0) if pl else 1.0
        dur_mult = getattr(pl, "duration_multiplier", 1.0) if pl else 1.0
        total_beams = self.beam_count + extra_proj

        base_angle = math.atan2(aim_dir.y, aim_dir.x)
        for i in range(total_beams):
            ang = base_angle + math.radians(i * (360.0 / max(1, total_beams)) + random.uniform(-12, 12))
            p_dir = safe_normalize(Vector2(math.cos(ang), math.sin(ang)), aim_dir)
            bullet = Bullet(
                pos=barrel_pos,
                direction=p_dir,
                speed=self.bullet_speed * vel_mult,
                damage=self.current_damage,
                pierce=99,
                color=self.bullet_color,
                size=5.5,
                lifetime=2.8 * dur_mult,
                knockback=self.knockback,
                is_ricochet=True,
                bounces_left=self.bounces,
                player_ref=pl
            )
            bullet_group.add(bullet)

        audio_service.play("shoot_laser", volume=0.65)
        self.cooldown_timer = self.cooldown
        return True


class QuantumPrismMatrix(RicochetPrism):
    """
    EVOLUSI SENJATA 6: QUANTUM PRISM MATRIX (Ricochet Prism Lv 5 + Sub-Zero Capacitor).
    Terinspirasi dari NO FUTURE (Vampire Survivors):
    Memuntahkan 4 sinar laser kuantum berkecepatan tinggi yang memantul 8x dengan ledakan plasma!
    """

    def __init__(self):
        super().__init__()
        self.name = "QUANTUM PRISM MATRIX"
        self.base_damage = 68.0
        self.fire_rate = 1.8
        self.beam_count = 4
        self.bounces = 8
        self.bullet_color = (0, 255, 255)
        self.description = "[EVOLUTION] 4 Sinar laser kuantum pantul berkecepatan tinggi yang memenuhi seluruh layar!"
        self.icon_name = "prism_evo"
        self.is_evolved = True
        self.level = 5


class NanoSwarmAura(OrbitalBlades):
    """
    SENJATA BARU 3 (Vampire Survivors: Garlic): NANO SWARM AURA.
    Menciptakan medan elektromagnetik nanite di sekeliling Mech yang terus-menerus
    memberikan damage area dan mendorong mundur kerumunan musuh yang mendekat!
    Evolusi ke: CRIMSON SINGULARITY (dengan Nanite Repair Core / Pummarola).
    """

    def __init__(self):
        super().__init__()
        self.name = "Nano Swarm Aura"
        self.base_damage = 19.0
        self.fire_rate = 2.5
        self.orbit_radius = 98.0
        self.bullet_color = (56, 189, 248)
        self.description = "Medan energi nanite di sekeliling Mech yang menyengat & menolak kerumunan musuh secara kontinu."
        self.icon_name = "aura"
        self.pulse_phase = 0.0
        self.lifesteal_per_hit = 0.0

    def upgrade(self) -> bool:
        success = BaseWeapon.upgrade(self)
        if success:
            self.orbit_radius += 14.0
        return success

    def update(self, dt: float):
        BaseWeapon.update(self, dt)
        self.pulse_phase += 5.0 * dt
        to_del = []
        for e, t in self.hit_cooldowns.items():
            self.hit_cooldowns[e] = t - dt
            if self.hit_cooldowns[e] <= 0:
                to_del.append(e)
        for e in to_del:
            del self.hit_cooldowns[e]

    def check_enemy_collisions(self, player_pos: Vector2, enemy_group, particle_manager):
        pl = getattr(self, "player", None)
        aoe_mult = getattr(pl, "aoe_radius_mult", 1.0) if pl else 1.0
        eff_radius = self.orbit_radius * aoe_mult
        r_sq = (eff_radius + 12.0) ** 2

        for enemy in list(enemy_group):
            if not enemy.alive() or self.hit_cooldowns.get(enemy, 0.0) > 0.0:
                continue
            if (enemy.pos - player_pos).length_squared() <= r_sq:
                knock = safe_normalize(enemy.pos - player_pos, Vector2(1, 0))
                enemy.take_damage(self.current_damage, knock, knockback_force=155.0, particle_manager=particle_manager)
                self.hit_cooldowns[enemy] = 0.38
                if self.lifesteal_per_hit > 0.0 and pl:
                    pl.heal(self.lifesteal_per_hit)

    def draw_orbit(self, surface: pygame.Surface, player_pos: Vector2, camera_offset: Vector2):
        pl = getattr(self, "player", None)
        aoe_mult = getattr(pl, "aoe_radius_mult", 1.0) if pl else 1.0
        eff_r = int(self.orbit_radius * aoe_mult + 4 * math.sin(self.pulse_phase))
        screen_player = player_pos - camera_offset
        cx, cy = int(screen_player.x), int(screen_player.y)

        aura_surf = pygame.Surface((eff_r * 2 + 8, eff_r * 2 + 8), pygame.SRCALPHA)
        center = (eff_r + 4, eff_r + 4)
        pygame.draw.circle(aura_surf, (*self.bullet_color[:3], 26), center, eff_r)
        pygame.draw.circle(aura_surf, (*self.bullet_color[:3], 120), center, eff_r, 2)
        pygame.draw.circle(aura_surf, (*self.bullet_color[:3], 65), center, int(eff_r * 0.68), 1)
        surface.blit(aura_surf, (cx - eff_r - 4, cy - eff_r - 4))


class CrimsonSingularity(NanoSwarmAura):
    """
    EVOLUSI SENJATA 7: CRIMSON SINGULARITY (Nano Swarm Aura Lv 5 + Nanite Repair Core).
    Terinspirasi dari Soul Eater (Vampire Survivors):
    Medan gravitasi merah gelap yang menguras nyawa musuh dan memulihkan HP Mech!
    """

    def __init__(self):
        super().__init__()
        self.name = "CRIMSON SINGULARITY"
        self.base_damage = 46.0
        self.orbit_radius = 155.0
        self.bullet_color = (244, 63, 94)
        self.description = "[EVOLUTION] Medan gravitasi merah darah yang menghancurkan kerumunan & menyerap HP musuh!"
        self.icon_name = "singularity_evo"
        self.is_evolved = True
        self.level = 5
        self.lifesteal_per_hit = 0.6


class CryoMortar(OrbitalBlades):
    """
    SENJATA BARU 4 (Vampire Survivors: Santa Water): CRYO MORTAR.
    Menjatuhkan kapsul kriogenik ke kerumunan musuh yang menciptakan zona kolam es
    radioaktif di lantai, memberikan damage beruntun & memperlambat gerak musuh 40%!
    Evolusi ke: ABSOLUTE ZERO VORTEX (dengan Nanite Magnet / Attractorb).
    """

    def __init__(self):
        super().__init__()
        self.name = "Cryo Mortar"
        self.base_damage = 28.0
        self.fire_rate = 0.65
        self.bullet_color = (56, 189, 248)
        self.description = "Menciptakan zona kolam kriogenik di lantai yang membekukan & membakar HP musuh di atasnya."
        self.icon_name = "cryo"
        self.pool_count = 2
        self.pool_radius = 72.0
        self.pool_duration = 3.4
        self.active_pools = []  # list of dicts: {pos, timer, max_timer, radius, hit_cd}
        self.creeping_vortex = False

    def upgrade(self) -> bool:
        success = BaseWeapon.upgrade(self)
        if success:
            self.pool_radius += 10.0
            if self.level in [3, 5]:
                self.pool_count += 1
        return success

    def update(self, dt: float):
        BaseWeapon.update(self, dt)
        for pool in list(self.active_pools):
            pool["timer"] -= dt
            if pool["timer"] <= 0:
                self.active_pools.remove(pool)
                continue
            for e in list(pool["hit_cd"].keys()):
                pool["hit_cd"][e] -= dt
                if pool["hit_cd"][e] <= 0:
                    del pool["hit_cd"][e]

    def check_enemy_collisions(self, player_pos: Vector2, enemy_group, particle_manager):
        pl = getattr(self, "player", None)
        aoe_mult = getattr(pl, "aoe_radius_mult", 1.0) if pl else 1.0
        dur_mult = getattr(pl, "duration_multiplier", 1.0) if pl else 1.0
        extra_proj = getattr(pl, "extra_projectiles", 0) if pl else 0

        # Spawn kolam kriogenik baru ketika cooldown selesai
        if self.can_fire():
            total_pools = self.pool_count + extra_proj
            alive_enemies = [e for e in enemy_group if e.alive()]
            for i in range(total_pools):
                if alive_enemies and random.random() < 0.75:
                    target = random.choice(alive_enemies)
                    drop_pos = Vector2(target.pos) + Vector2(random.uniform(-35, 35), random.uniform(-35, 35))
                else:
                    ang = random.uniform(0, math.tau)
                    dist = random.uniform(90.0, 260.0)
                    drop_pos = player_pos + Vector2(math.cos(ang) * dist, math.sin(ang) * dist)

                self.active_pools.append({
                    "pos": drop_pos,
                    "timer": self.pool_duration * dur_mult,
                    "max_timer": self.pool_duration * dur_mult,
                    "radius": self.pool_radius * aoe_mult,
                    "hit_cd": {}
                })
            audio_service.play("shoot_missile", volume=0.55)
            self.cooldown_timer = self.cooldown

        # Proses damage & slow pada semua kolam aktif
        for pool in self.active_pools:
            if self.creeping_vortex:
                # La Borra style: kolam bergerak mendekati pemain!
                diff = player_pos - pool["pos"]
                if diff.length_squared() > 25.0:
                    pool["pos"] += safe_normalize(diff) * 1.4

            r_sq = (pool["radius"] + 12.0) ** 2
            for enemy in list(enemy_group):
                if not enemy.alive():
                    continue
                if (enemy.pos - pool["pos"]).length_squared() <= r_sq:
                    # Perlambat kecepatan gerak musuh saat di dalam kolam es
                    enemy.speed = enemy.base_speed * 0.62
                    if pool["hit_cd"].get(enemy, 0.0) <= 0.0:
                        enemy.take_damage(self.current_damage, Vector2(0, 0), knockback_force=20.0, particle_manager=particle_manager)
                        pool["hit_cd"][enemy] = 0.32

    def draw_orbit(self, surface: pygame.Surface, player_pos: Vector2, camera_offset: Vector2):
        for pool in self.active_pools:
            sp = pool["pos"] - camera_offset
            cx, cy = int(sp.x), int(sp.y)
            r = int(pool["radius"])
            alpha_ratio = min(1.0, pool["timer"] / max(0.1, pool["max_timer"] * 0.35))
            pool_surf = pygame.Surface((r * 2 + 8, r * 2 + 8), pygame.SRCALPHA)
            center = (r + 4, r + 4)
            pygame.draw.circle(pool_surf, (*self.bullet_color[:3], int(48 * alpha_ratio)), center, r)
            pygame.draw.circle(pool_surf, (*self.bullet_color[:3], int(165 * alpha_ratio)), center, r, 2)
            pygame.draw.circle(pool_surf, (255, 255, 255, int(90 * alpha_ratio)), center, int(r * 0.55), 1)
            surface.blit(pool_surf, (cx - r - 4, cy - r - 4))


class AbsoluteZeroVortex(CryoMortar):
    """
    EVOLUSI SENJATA 8: ABSOLUTE ZERO VORTEX (Cryo Mortar Lv 5 + Nanite Magnet).
    Terinspirasi dari La Borra (Vampire Survivors):
    Badai kolam plasma kriogenik raksasa yang bergerak mendekati Mech dan membekukan segalanya!
    """

    def __init__(self):
        super().__init__()
        self.name = "ABSOLUTE ZERO VORTEX"
        self.base_damage = 64.0
        self.fire_rate = 0.85
        self.pool_count = 4
        self.pool_radius = 110.0
        self.pool_duration = 4.5
        self.bullet_color = (0, 245, 255)
        self.description = "[EVOLUTION] 4 Pusaran badai es kriogenik raksasa yang merayap mengikuti Mech!"
        self.icon_name = "vortex_evo"
        self.is_evolved = True
        self.level = 5
        self.creeping_vortex = True


def create_weapon_by_name(name: str) -> BaseWeapon:
    """Factory helper untuk menginstansiasi senjata berdasarkan nama."""
    n = name.strip().lower()
    if "gatling" in n:
        return GatlingGun()
    elif "flak" in n or "shotgun" in n:
        return FlakShotgun()
    elif "homing" in n or "missile" in n:
        return HomingMissiles()
    elif "plasma cannon" in n:
        return PlasmaCannon()
    elif "plasma" in n:
        return PlasmaLauncher()
    elif "thunderlord" in n:
        return ThunderlordMatrix()
    elif "arc" in n or "lightning" in n:
        return ArcLightning()
    elif "tesla" in n:
        return TeslaCoil()
    elif "aegis" in n:
        return AegisVortex()
    elif "blade" in n or "orbit" in n:
        return OrbitalBlades()
    elif "seraphim" in n or "glaive" in n:
        return SeraphimGlaive()
    elif "chakram" in n or "gravity" in n:
        return GravityChakram()
    elif "quantum prism" in n:
        return QuantumPrismMatrix()
    elif "prism" in n or "ricochet" in n:
        return RicochetPrism()
    elif "singularity" in n or "crimson" in n:
        return CrimsonSingularity()
    elif "aura" in n or "swarm" in n:
        return NanoSwarmAura()
    elif "absolute zero" in n or "vortex" in n:
        return AbsoluteZeroVortex()
    elif "cryo" in n or "mortar" in n:
        return CryoMortar()
    elif "rotary" in n:
        return OverdriveRotary()
    elif "supernova" in n:
        return SupernovaCannon()
    return GatlingGun()


# Aliases kompatibilitas
PlasmaShotgun = FlakShotgun
LaserBeam = GatlingGun
TeslaArc = ArcLightning
