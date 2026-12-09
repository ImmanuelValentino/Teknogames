"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - SISTEM AI MUSUH, EXP GEMS, & SUPPLY CRATES
=============================================================================
Fitur & Peningkatan Vampire Survivors:
1. Sprite Grafis PNG Profesional: Memuat 'enemy_scout.png', 'enemy_brute.png',
   'enemy_boss.png', dan 'supply_crate.png'.
2. Sistem Energy Cores / EXP Gems:
   - Blue Gem (1 EXP) dijatuhkan oleh Scout.
   - Green Gem (5 EXP) dijatuhkan oleh Brute & Shooter.
   - Gold Gem (25 EXP) dijatuhkan oleh Elite & Boss.
3. Supply Crate (Peti Emas): Dijatuhkan oleh musuh Elite pada menit ke-3 & ke-7,
   memberikan upgrade gratis seketika.
4. Perbaikan Kontak Melee: Musuh menyerang pemain dengan damage nyata tanpa
   terhalang repelling paksa, memicu 0.5s i-frame pada pemain.
=============================================================================
"""

import math
import os
import random
import pygame
from pygame.math import Vector2
from src.settings import (
    ARENA_WIDTH, ARENA_HEIGHT,
    COLOR_CYAN, COLOR_MAGENTA, COLOR_RED, COLOR_ORANGE,
    COLOR_YELLOW, COLOR_GREEN, COLOR_WHITE, COLOR_DARK_GRAY,
    COLOR_ENEMY_BLOOD, COLOR_ENEMY_PURPLE, COLOR_ENEMY_BRONZE, COLOR_ENEMY_CORE,
    ENEMY_SPEED_SWARM, ENEMY_SPEED_RUSHER, ENEMY_SPEED_TANK, ENEMY_SPEED_SHOOTER,
    KNOCKBACK_FORCE_BASE, EXP_VALUE_BLUE, EXP_VALUE_GREEN, EXP_VALUE_GOLD,
    IMG_SCOUT, IMG_BRUTE, IMG_BOSS, IMG_GEM_BLUE, IMG_GEM_GREEN, IMG_GEM_GOLD,
    IMG_SUPPLY_CRATE
)
from src.sound_fx import audio_service

# Cache surface aset gambar
_SPRITE_CACHE = {}


def get_cached_sprite(path: str):
    """Mengambil atau memuat sprite PNG secara efisien dari cache."""
    if path not in _SPRITE_CACHE:
        if os.path.exists(path):
            try:
                loaded = pygame.image.load(path)
                if pygame.display.get_surface() is not None:
                    _SPRITE_CACHE[path] = loaded.convert_alpha()
                else:
                    _SPRITE_CACHE[path] = loaded
            except Exception:
                _SPRITE_CACHE[path] = None
        else:
            _SPRITE_CACHE[path] = None
    return _SPRITE_CACHE[path]


def safe_normalize(vec: Vector2, fallback: Vector2 = None) -> Vector2:
    """Mengembalikan vektor satuan normalisasi dengan aman tanpa melempar ValueError."""
    if fallback is None:
        fallback = Vector2(1, 0)
    if vec.length_squared() > 0.0001:
        return vec.normalize()
    return Vector2(fallback)


class ExpGem(pygame.sprite.Sprite):
    """
    Energy Core / EXP Gem yang dijatuhkan musuh.
    Mendukung fisika tarikan magnet (magnetism attraction) saat didekati pemain.
    """

    def __init__(self, pos: Vector2, gem_type: str = "blue"):
        super().__init__()
        self.pos = Vector2(pos)
        self.gem_type = gem_type

        if gem_type == "blue":
            self.value = EXP_VALUE_BLUE
            self.radius = 8
            self.color = COLOR_CYAN
            self.sprite_path = IMG_GEM_BLUE
        elif gem_type == "green":
            self.value = EXP_VALUE_GREEN
            self.radius = 10
            self.color = COLOR_GREEN
            self.sprite_path = IMG_GEM_GREEN
        else:  # gold
            self.value = EXP_VALUE_GOLD
            self.radius = 12
            self.color = COLOR_YELLOW
            self.sprite_path = IMG_GEM_GOLD

        self.vel = Vector2(0, 0)
        self.attracted = False
        self.rotation_angle = random.uniform(0, math.tau)
        self.pulse = random.uniform(0, math.tau)

        self.image = pygame.Surface((self.radius * 2 + 8, self.radius * 2 + 8), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def update(self, dt: float, player_pos: Vector2, pickup_radius: float):
        self.pulse += 4.0 * dt
        self.rotation_angle += 3.0 * dt
        diff = player_pos - self.pos
        dist_sq = diff.length_squared()

        # Deteksi jangkauan magnetik pemain
        if dist_sq < (pickup_radius ** 2):
            self.attracted = True

        if self.attracted and dist_sq > 1:
            dist = math.sqrt(dist_sq)
            pull_speed = max(420.0, 1050.0 - dist * 1.2)
            direction = safe_normalize(diff, Vector2(1, 0))
            self.vel = direction * pull_speed
            self.pos += self.vel * dt
            self.rect.center = (int(self.pos.x), int(self.pos.y))

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        cx, cy = int(screen_pos.x), int(screen_pos.y)

        sprite = get_cached_sprite(self.sprite_path)
        if sprite is not None:
            # Denyut skala kecil lembut
            scale = 1.0 + 0.12 * math.sin(self.pulse)
            w = int(sprite.get_width() * scale)
            h = int(sprite.get_height() * scale)
            scaled = pygame.transform.scale(sprite, (w, h))
            rect = scaled.get_rect(center=(cx, cy))
            surface.blit(scaled, rect)
        else:
            # Procedural fallback
            r = self.radius
            pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
            pygame.draw.polygon(surface, self.color, pts)
            pygame.draw.polygon(surface, COLOR_WHITE, pts, 1)


class Scrap(ExpGem):
    """Alias kompatibilitas untuk ExpGem."""
    def __init__(self, pos: Vector2, value: int = 1):
        gem_type = "blue" if value < 5 else ("green" if value < 20 else "gold")
        super().__init__(pos, gem_type=gem_type)


class CoinDrop(pygame.sprite.Sprite):
    """
    Nano-Coin yang dijatuhkan musuh untuk meta-progression Armory.
    Mendukung tarikan magnet dan animasi berputar kilau emas 3D.
    """

    def __init__(self, pos: Vector2, value: int = 1):
        super().__init__()
        self.pos = Vector2(pos)
        self.value = value
        self.radius = 8 if value <= 2 else (11 if value <= 10 else 14)
        self.vel = Vector2(0, 0)
        self.attracted = False
        self.spin_timer = random.uniform(0.0, math.tau)
        self.pulse = random.uniform(0.0, math.tau)

        self.image = pygame.Surface((self.radius * 2 + 8, self.radius * 2 + 8), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def update(self, dt: float, player_pos: Vector2, pickup_radius: float):
        self.pulse += 5.0 * dt
        self.spin_timer += 4.5 * dt
        diff = player_pos - self.pos
        dist_sq = diff.length_squared()

        # Deteksi jangkauan magnetik pemain
        if dist_sq < (pickup_radius ** 2):
            self.attracted = True

        if self.attracted and dist_sq > 1:
            dist = math.sqrt(dist_sq)
            pull_speed = max(450.0, 1150.0 - dist * 1.2)
            direction = safe_normalize(diff, Vector2(1, 0))
            self.vel = direction * pull_speed
            self.pos += self.vel * dt
            self.rect.center = (int(self.pos.x), int(self.pos.y))

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        cx, cy = int(screen_pos.x), int(screen_pos.y)

        # Efek koin berputar pipih 3D
        scale_x = abs(math.cos(self.spin_timer))
        coin_w = max(3, int(self.radius * 2 * scale_x))
        coin_h = self.radius * 2

        # Pendar cahaya emas
        glow_r = int(self.radius + 3 + 2 * math.sin(self.pulse))
        glow_surf = pygame.Surface((glow_r * 2 + 4, glow_r * 2 + 4), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (255, 215, 0, 85), (glow_r + 2, glow_r + 2), glow_r)
        surface.blit(glow_surf, (cx - glow_r - 2, cy - glow_r - 2))

        # Keping koin emas
        coin_rect = pygame.Rect(cx - coin_w // 2, cy - coin_h // 2, coin_w, coin_h)
        pygame.draw.ellipse(surface, (255, 195, 0), coin_rect)
        pygame.draw.ellipse(surface, (255, 245, 150), coin_rect, 1)

        # Aksen lambang chip di tengah koin
        if coin_w > 8:
            pygame.draw.line(surface, (180, 120, 0), (cx, cy - 3), (cx, cy + 3), 1)


class SupplyCrate(pygame.sprite.Sprite):
    """
    Peti Logistik Emas (Treasure Chest) yang dijatuhkan oleh musuh Elite.
    Memberikan upgrade gratis dan koin saat diambil oleh pemain.
    """

    def __init__(self, pos: Vector2):
        super().__init__()
        self.pos = Vector2(pos)
        self.radius = 18
        self.pulse = 0.0
        self.sprite = get_cached_sprite(IMG_SUPPLY_CRATE)

        self.image = pygame.Surface((44, 44), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def update(self, dt: float, player_pos: Vector2 = None, pickup_radius: float = None):
        self.pulse += 5.0 * dt

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        cx, cy = int(screen_pos.x), int(screen_pos.y)

        # Aura cahaya emas melingkar berdenyut
        glow_r = int(22 + 4 * math.sin(self.pulse))
        glow_surf = pygame.Surface((glow_r * 2 + 4, glow_r * 2 + 4), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (255, 215, 0, 70), (glow_r + 2, glow_r + 2), glow_r)
        pygame.draw.circle(glow_surf, (255, 255, 255, 120), (glow_r + 2, glow_r + 2), glow_r, 2)
        surface.blit(glow_surf, (cx - glow_r - 2, cy - glow_r - 2))

        if self.sprite is not None:
            rect = self.sprite.get_rect(center=(cx, cy))
            surface.blit(self.sprite, rect)
        else:
            pygame.draw.rect(surface, (255, 215, 0), (cx - 16, cy - 12, 32, 24), border_radius=4)
            pygame.draw.rect(surface, (255, 255, 255), (cx - 16, cy - 12, 32, 24), 2, border_radius=4)


class HealthPickup(pygame.sprite.Sprite):
    """Item pemulih HP darurat pemain."""

    def __init__(self, pos: Vector2, heal_amount: float = 30.0):
        super().__init__()
        self.pos = Vector2(pos)
        self.heal_amount = heal_amount
        self.radius = 12
        self.pulse = 0.0

        self.image = pygame.Surface((self.radius * 2 + 6, self.radius * 2 + 6), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def update(self, dt: float, player_pos: Vector2, pickup_radius: float):
        self.pulse += 5.0 * dt
        diff = player_pos - self.pos
        if diff.length_squared() < (pickup_radius ** 2):
            self.pos += safe_normalize(diff, Vector2(1, 0)) * (450.0 * dt)
            self.rect.center = (int(self.pos.x), int(self.pos.y))

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        cx, cy = int(screen_pos.x), int(screen_pos.y)

        pulse_scale = 1.0 + 0.15 * math.sin(self.pulse)
        r = int(self.radius * pulse_scale)
        pygame.draw.circle(surface, (15, 45, 25), (cx, cy), r + 2)
        pygame.draw.circle(surface, COLOR_GREEN, (cx, cy), r, 2)

        # Palang medis (+)
        w, h = 4, 12
        pygame.draw.rect(surface, COLOR_GREEN, (cx - w // 2, cy - h // 2, w, h))
        pygame.draw.rect(surface, COLOR_GREEN, (cx - h // 2, cy - w // 2, h, w))
        pygame.draw.rect(surface, COLOR_WHITE, (cx - 1, cy - 4, 2, 8))


class EnemyBullet(pygame.sprite.Sprite):
    """Proyektil musuh bersenjata atau Boss."""

    def __init__(self, pos: Vector2, direction: Vector2, speed: float = 340.0,
                 damage: float = 12.0, color=COLOR_RED, size: float = 5.0):
        super().__init__()
        self.pos = Vector2(pos)
        self.direction = safe_normalize(direction, Vector2(1, 0))
        self.speed = speed
        self.velocity = self.direction * self.speed
        self.damage = damage
        self.color = color
        self.radius = max(4, int(size))
        self.lifetime = 3.5

        self.image = pygame.Surface((self.radius * 2 + 8, self.radius * 2 + 8), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))
        self._render_surface()

    def _render_surface(self):
        r = self.radius
        center = (r + 4, r + 4)
        pygame.draw.circle(self.image, (self.color[0] // 3, self.color[1] // 3, self.color[2] // 3), center, r + 2)
        pygame.draw.circle(self.image, self.color, center, r)
        pygame.draw.circle(self.image, COLOR_WHITE, center, max(1, r - 2))

    def update(self, dt: float):
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
            return
        self.pos += self.velocity * dt
        self.rect.center = (int(self.pos.x), int(self.pos.y))

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        rect_screen = self.image.get_rect(center=(int(screen_pos.x), int(screen_pos.y)))
        surface.blit(self.image, rect_screen)


class BaseEnemy(pygame.sprite.Sprite):
    """
    Class dasar abstrak untuk seluruh entitas musuh.
    Mengintegrasikan sprite PNG, hit flash putih, knockback, dan drop EXP gems.
    """

    def __init__(self, pos: Vector2, max_hp: float, speed: float, damage: float,
                 radius: float, exp_type: str = "blue", color=COLOR_RED,
                 elapsed_minutes: float = 0.0, player_level: int = 1):
        super().__init__()
        self.pos = Vector2(pos)
        self.vel = Vector2(0, 0)
        self.base_hp = max_hp
        self.base_damage = damage

        # Penentuan Tier Evolusi Musuh Berdasarkan Durasi Waktu Main:
        # Tier 1 (0-5 menit): Mark I - Culun / Standar
        # Tier 2 (5-10 menit): Mark II - Cyber-Mutated (Berduri, Cepat, Armor Energi)
        # Tier 3 (10+ menit): Mark III - Apex Overdrive (Menyeramkan, Aura Merah, Sangat Agresif)
        if elapsed_minutes < 5.0:
            self.evolution_tier = 1
            tier_hp_mult = 1.0
            tier_dmg_mult = 1.0
            tier_spd_mult = 1.0
        elif elapsed_minutes < 10.0:
            self.evolution_tier = 2
            tier_hp_mult = 1.50
            tier_dmg_mult = 1.35
            tier_spd_mult = 1.15
        else:
            self.evolution_tier = 3
            tier_hp_mult = 2.25
            tier_dmg_mult = 1.80
            tier_spd_mult = 1.28

        # Skalasi Stat: Bergantung pada Durasi Waktu Main & Tier Evolusi (bukan player level!)
        hp_scale = (1.0 + (elapsed_minutes * 0.20)) * tier_hp_mult
        self.max_hp = self.base_hp * hp_scale
        self.hp = self.max_hp
        self.damage = int(self.base_damage * tier_dmg_mult + elapsed_minutes * 0.8)

        self.speed = speed * tier_spd_mult
        self.base_speed = self.speed
        self.radius = radius
        self.exp_type = exp_type
        self.color = color
        self.scrap_value = EXP_VALUE_BLUE if exp_type == "blue" else (EXP_VALUE_GREEN if exp_type == "green" else EXP_VALUE_GOLD)

        self.knockback_vel = Vector2(0, 0)
        self.hit_flash_timer = 0.0
        self.facing_angle = 0.0
        self.anim_timer = random.uniform(0.0, 10.0)

        # Sprite image path (dispesifikasikan oleh class turunan)
        self.sprite_path = None

        self.image = pygame.Surface((int(radius * 2.6), int(radius * 2.6)), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def apply_separation(self, neighbors: list, radius: float = 35.0) -> Vector2:
        """Separasi Boids agar gerombolan musuh tidak saling bertumpuk kaku."""
        separation = Vector2(0, 0)
        count = 0
        r_sq = radius ** 2

        for other in neighbors:
            if other is self:
                continue
            diff = self.pos - other.pos
            d_sq = diff.length_squared()
            if 0.0001 < d_sq < r_sq:
                dist = math.sqrt(d_sq)
                separation += (diff / dist) / (dist / radius)
                count += 1

        if count > 0:
            separation /= count
            if separation.length_squared() > 0.0001:
                separation = separation.normalize()
        return separation

    def take_damage(self, amount: float, knockback_dir: Vector2 = None,
                    knockback_force: float = 0.0, particle_manager=None,
                    floating_text_manager=None) -> bool:
        """Mengurangi HP, memicu hit flash putih, dan menerapkan dorongan knockback."""
        self.hp -= amount
        self.hit_flash_timer = 0.055

        if knockback_dir:
            safe_dir = safe_normalize(knockback_dir, Vector2(0, 0))
            push_dist = 18.0 if knockback_force <= 0 else min(24.0, max(14.0, knockback_force * 0.10))
            self.pos += safe_dir * push_dist
            self.knockback_vel += safe_dir * max(knockback_force, 180.0)

        if floating_text_manager:
            floating_text_manager.add_text(self.pos, int(amount), color=COLOR_YELLOW)

        if particle_manager:
            particle_manager.spawn_sparks(self.pos, direction=knockback_dir, count=6, color=self.color)

        audio_service.play("hit", volume=0.35)
        return self.hp <= 0.0

    def push_away_from(self, origin_pos: Vector2, push_dist: float = 50.0):
        """Pemisahan posisi fisik dari pemain agar tidak saling bertumpuk kaku."""
        diff = self.pos - origin_pos
        push_dir = safe_normalize(diff, Vector2(random.choice([-1.0, 1.0]), random.choice([-1.0, 1.0])))
        self.pos = origin_pos + push_dir * (self.radius + push_dist)
        self.knockback_vel = push_dir * 300.0

        self.pos.x = max(self.radius, min(self.pos.x, ARENA_WIDTH - self.radius))
        self.pos.y = max(self.radius, min(self.pos.y, ARENA_HEIGHT - self.radius))
        self.rect.center = (int(self.pos.x), int(self.pos.y))

    def coin_drop_amount(self) -> int:
        """Jumlah koin dasar yang dijatuhkan musuh ini saat hancur."""
        return 1 if random.random() < 0.35 else 0

    def die(self, particle_manager, scrap_group, pickup_group=None, crate_group=None, coins_group=None):
        """Memicu ledakan kematian, menjatuhkan EXP Gem, dan Nano-Coins ke arena."""
        if particle_manager:
            particle_manager.spawn_explosion(self.pos, count=16, color=self.color, speed_mult=1.1)

        audio_service.play("explosion", volume=0.55)

        # Drop EXP Gem
        scrap_group.add(ExpGem(self.pos, gem_type=self.exp_type))

        # Drop Nano-Coin
        if coins_group is not None:
            c_val = self.coin_drop_amount()
            if c_val > 0:
                coins_group.add(CoinDrop(self.pos, value=c_val))

        # Peluang kecil menjatuhkan Nanite Repair Kit
        if pickup_group is not None and random.random() < 0.04:
            pickup_group.add(HealthPickup(self.pos, heal_amount=25.0))

        self.kill()

    def update(self, dt: float, player_pos: Vector2, all_enemies=None,
               enemy_bullet_group=None, particle_manager=None):
        self.anim_timer += dt

        if self.hit_flash_timer > 0.0:
            self.hit_flash_timer -= dt

        if self.knockback_vel.length_squared() > 1:
            self.pos += self.knockback_vel * dt
            self.knockback_vel *= max(0.0, 1.0 - 11.0 * dt)

        # Batas arena
        self.pos.x = max(self.radius, min(self.pos.x, ARENA_WIDTH - self.radius))
        self.pos.y = max(self.radius, min(self.pos.y, ARENA_HEIGHT - self.radius))
        self.rect.center = (int(self.pos.x), int(self.pos.y))

    def draw_health_bar(self, surface: pygame.Surface, screen_pos: Vector2):
        """Menggambar bar HP mini di atas kepala musuh jika HP berkurang."""
        if self.hp >= self.max_hp or self.hp <= 0:
            return

        bar_w = int(self.radius * 2.2)
        bar_h = 4
        bx = int(screen_pos.x - bar_w / 2)
        by = int(screen_pos.y - self.radius - 8)

        hp_ratio = max(0.0, min(1.0, self.hp / self.max_hp))
        fill_w = int(bar_w * hp_ratio)

        pygame.draw.rect(surface, (20, 20, 30), (bx, by, bar_w, bar_h))
        pygame.draw.rect(surface, COLOR_RED, (bx, by, fill_w, bar_h))

    def draw_sprite(self, surface: pygame.Surface, screen_pos: Vector2, scale: float = 1.0):
        """Merender sprite PNG musuh dengan rotasi, solid white hit flash, dan efek evolusi tier."""
        cx, cy = int(screen_pos.x), int(screen_pos.y)
        is_hit = (self.hit_flash_timer > 0.0)

        # Skala visual bertambah seiring tier evolusi
        effective_scale = scale * (1.0 if self.evolution_tier == 1 else (1.16 if self.evolution_tier == 2 else 1.32))

        # Bayangan lantai
        shadow_w = int(self.radius * 1.8 * effective_scale)
        shadow_h = int(self.radius * 0.8 * effective_scale)
        pygame.draw.ellipse(surface, (10, 12, 18, 100),
                            (cx - shadow_w // 2, cy + int(self.radius * 0.6), shadow_w, shadow_h))

        # 1. Efek Visual Khusus Tier Evolusi Musuh
        if self.evolution_tier == 2:
            # Mark II (Cyber-Mutated): Spikes / Duri Armor bercahaya oranye membara
            spike_r = int(self.radius * 1.25)
            for ang in [math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4]:
                sx = cx + int(spike_r * math.cos(self.facing_angle + ang))
                sy = cy + int(spike_r * math.sin(self.facing_angle + ang))
                pygame.draw.circle(surface, (255, 140, 20), (sx, sy), 3)

        elif self.evolution_tier == 3:
            # Mark III (Apex Overdrive): Aura Merah Crimson Menyeramkan & Tanduk Energi
            apex_r = int(self.radius * 1.38)
            apex_surf = pygame.Surface((apex_r * 2 + 6, apex_r * 2 + 6), pygame.SRCALPHA)
            pygame.draw.circle(apex_surf, (220, 20, 60, 90), (apex_r + 3, apex_r + 3), apex_r)
            surface.blit(apex_surf, (cx - apex_r - 3, cy - apex_r - 3))
            # Tanduk predator merah
            for ang in [-math.pi / 3, math.pi / 3]:
                sx = cx + int(apex_r * math.cos(self.facing_angle + ang))
                sy = cy + int(apex_r * math.sin(self.facing_angle + ang))
                pygame.draw.circle(surface, (255, 30, 80), (sx, sy), 4)

        sprite = get_cached_sprite(self.sprite_path) if self.sprite_path else None
        if sprite is not None:
            if effective_scale != 1.0:
                w = int(sprite.get_width() * effective_scale)
                h = int(sprite.get_height() * effective_scale)
                sprite = pygame.transform.scale(sprite, (w, h))

            # Rotasi sprite menghadap facing_angle
            angle_deg = -math.degrees(self.facing_angle)
            rotated = pygame.transform.rotate(sprite, angle_deg)
            rect = rotated.get_rect(center=(cx, cy))

            if is_hit:
                flash_surf = rotated.copy()
                flash_surf.fill((255, 255, 255, 255), special_flags=pygame.BLEND_RGB_ADD)
                surface.blit(flash_surf, rect)
            else:
                surface.blit(rotated, rect)
        else:
            # Fallback procedural
            color = COLOR_WHITE if is_hit else self.color
            pygame.draw.circle(surface, color, (cx, cy), int(self.radius * effective_scale))


class SwarmDrone(BaseEnemy):
    """
    Musuh Scout Drone (Segitiga Oranye Tajam).
    Cepat, bergerak dalam kawanan, menjatuhkan Blue EXP Gem (1 EXP).
    """

    def __init__(self, pos: Vector2, wave_scale: float = 1.0, elapsed_minutes: float = 0.0, player_level: int = 1):
        super().__init__(
            pos=pos,
            max_hp=24.0 * wave_scale,
            speed=ENEMY_SPEED_SWARM + random.uniform(-6.0, 6.0),
            damage=8.0,
            radius=15.0,
            exp_type="blue",
            color=COLOR_ENEMY_BLOOD,
            elapsed_minutes=elapsed_minutes,
            player_level=player_level
        )
        self.sprite_path = IMG_SCOUT

    def update(self, dt: float, player_pos: Vector2, all_enemies=None,
               enemy_bullet_group=None, particle_manager=None):
        # Optimasi Performa Tinggi (250+ musuh): Gerakkan langsung ke arah player tanpa perulangan Boids O(N^2)
        to_player = player_pos - self.pos
        move_vec = safe_normalize(to_player, Vector2(0, 0))

        self.vel = move_vec * self.speed
        self.pos += self.vel * dt
        if move_vec.length_squared() > 0.0001:
            self.facing_angle = math.atan2(move_vec.y, move_vec.x)

        super().update(dt, player_pos, all_enemies, enemy_bullet_group, particle_manager)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        self.draw_sprite(surface, screen_pos)
        self.draw_health_bar(surface, screen_pos)


class RusherBug(BaseEnemy):
    """
    Musuh Cyber-Mantis Ungu Cepat dengan serbuan kilat.
    Menjatuhkan Blue atau Green EXP Gem.
    """

    def __init__(self, pos: Vector2, wave_scale: float = 1.0, elapsed_minutes: float = 0.0, player_level: int = 1):
        super().__init__(
            pos=pos,
            max_hp=65.0 * wave_scale,
            speed=ENEMY_SPEED_RUSHER,
            damage=15.0,
            radius=19.0,
            exp_type="green",
            color=COLOR_ENEMY_PURPLE,
            elapsed_minutes=elapsed_minutes,
            player_level=player_level
        )
        self.sprite_path = IMG_BRUTE
        self.state = "CHASE"
        self.state_timer = 0.0
        self.rush_dir = Vector2(0, 0)

    def update(self, dt: float, player_pos: Vector2, all_enemies=None,
               enemy_bullet_group=None, particle_manager=None):
        diff = player_pos - self.pos
        dist = diff.length()

        if self.state == "CHASE":
            self.speed = ENEMY_SPEED_RUSHER
            if dist > 0.0001:
                move_vec = safe_normalize(diff)
                self.vel = move_vec * self.speed
                self.pos += self.vel * dt
                self.facing_angle = math.atan2(move_vec.y, move_vec.x)
            if dist < 260.0:
                self.state = "PREPARE"
                self.state_timer = 0.45
                self.rush_dir = safe_normalize(diff)

        elif self.state == "PREPARE":
            self.state_timer -= dt
            if particle_manager and random.random() < 0.4:
                particle_manager.spawn_sparks(self.pos, count=3, color=COLOR_MAGENTA)
            if self.state_timer <= 0.0:
                self.state = "RUSH"
                self.state_timer = 0.65
                self.speed = 420.0

        elif self.state == "RUSH":
            self.state_timer -= dt
            self.pos += self.rush_dir * self.speed * dt
            if particle_manager and random.random() < 0.5:
                particle_manager.spawn_thruster(self.pos, math.atan2(self.rush_dir.y, self.rush_dir.x), speed=120.0)
            if self.state_timer <= 0.0:
                self.state = "COOLDOWN"
                self.state_timer = 1.0

        elif self.state == "COOLDOWN":
            self.state_timer -= dt
            if self.state_timer <= 0.0:
                self.state = "CHASE"

        super().update(dt, player_pos, all_enemies, enemy_bullet_group, particle_manager)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        self.draw_sprite(surface, screen_pos, scale=0.85)
        self.draw_health_bar(surface, screen_pos)


class TankMech(BaseEnemy):
    """
    Musuh Brute Lapis Baja Tebal.
    Tahan damage, menjatuhkan Green EXP Gem (5 EXP).
    """

    def __init__(self, pos: Vector2, wave_scale: float = 1.0, elapsed_minutes: float = 0.0, player_level: int = 1):
        super().__init__(
            pos=pos,
            max_hp=200.0 * wave_scale,
            speed=ENEMY_SPEED_TANK,
            damage=25.0,
            radius=26.0,
            exp_type="green",
            color=COLOR_ENEMY_BRONZE,
            elapsed_minutes=elapsed_minutes,
            player_level=player_level
        )
        self.sprite_path = IMG_BRUTE

    def update(self, dt: float, player_pos: Vector2, all_enemies=None,
               enemy_bullet_group=None, particle_manager=None):
        diff = player_pos - self.pos
        move_vec = safe_normalize(diff)
        self.facing_angle = math.atan2(move_vec.y, move_vec.x)
        self.pos += move_vec * self.speed * dt

        super().update(dt, player_pos, all_enemies, enemy_bullet_group, particle_manager)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        self.draw_sprite(surface, screen_pos, scale=1.0)
        self.draw_health_bar(surface, screen_pos)


class ShooterTurret(BaseEnemy):
    """
    Drone Penembak Laser Jarak Jauh.
    Menjatuhkan Green EXP Gem (5 EXP).
    """

    def __init__(self, pos: Vector2, wave_scale: float = 1.0, elapsed_minutes: float = 0.0, player_level: int = 1):
        super().__init__(
            pos=pos,
            max_hp=80.0 * wave_scale,
            speed=ENEMY_SPEED_SHOOTER,
            damage=10.0,
            radius=20.0,
            exp_type="green",
            color=COLOR_RED,
            elapsed_minutes=elapsed_minutes,
            player_level=player_level
        )
        self.sprite_path = IMG_SCOUT
        self.shoot_cooldown = 2.4
        self.shoot_timer = random.uniform(1.0, 2.0)
        self.preferred_dist = 380.0

    def update(self, dt: float, player_pos: Vector2, all_enemies=None,
               enemy_bullet_group=None, particle_manager=None):
        diff = player_pos - self.pos
        dist = diff.length()
        move_vec = safe_normalize(diff)
        self.facing_angle = math.atan2(move_vec.y, move_vec.x)

        if dist < self.preferred_dist - 50:
            self.pos -= move_vec * self.speed * dt
        elif dist > self.preferred_dist + 50:
            self.pos += move_vec * self.speed * dt

        self.shoot_timer -= dt
        if self.shoot_timer <= 0.0 and enemy_bullet_group is not None:
            self.shoot_timer = self.shoot_cooldown
            aim_vec = safe_normalize(diff)
            bullet = EnemyBullet(pos=self.pos, direction=aim_vec, speed=360.0, damage=14.0, color=COLOR_RED)
            enemy_bullet_group.add(bullet)
            if particle_manager:
                particle_manager.spawn_muzzle_flash(self.pos, self.facing_angle, color=COLOR_RED)

        super().update(dt, player_pos, all_enemies, enemy_bullet_group, particle_manager)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        self.draw_sprite(surface, screen_pos, scale=1.1)
        self.draw_health_bar(surface, screen_pos)


class EliteEnemy(BaseEnemy):
    """
    Musuh Elite Mini-Boss (Muncul di Menit ke-03:00 dan 07:00).
    Memiliki HP tebal, aura emas bercahaya, dan MENJATUHKAN SUPPLY CRATE (Peti Emas)
    serta Gold EXP Gem saat mati!
    """

    def __init__(self, pos: Vector2, name: str = "Elite Cyber Titan", hp_mult: float = 1.0,
                 elapsed_minutes: float = 0.0, player_level: int = 1):
        super().__init__(
            pos=pos,
            max_hp=950.0 * hp_mult,
            speed=120.0,
            damage=30.0,
            radius=36.0,
            exp_type="gold",
            color=COLOR_YELLOW,
            elapsed_minutes=elapsed_minutes,
            player_level=player_level
        )
        self.name = name
        self.is_elite = True
        self.sprite_path = IMG_BRUTE
        self.aura_pulse = 0.0
        audio_service.play("boss_alert", volume=0.9)

    def update(self, dt: float, player_pos: Vector2, all_enemies=None,
               enemy_bullet_group=None, particle_manager=None):
        self.aura_pulse += 4.0 * dt
        diff = player_pos - self.pos
        move_vec = safe_normalize(diff)
        self.facing_angle = math.atan2(move_vec.y, move_vec.x)
        self.pos += move_vec * self.speed * dt

        super().update(dt, player_pos, all_enemies, enemy_bullet_group, particle_manager)

    def die(self, particle_manager, scrap_group, pickup_group=None, crate_group=None, coins_group=None):
        """Menjatuhkan Supply Crate (Peti Emas), Gold EXP Gem, dan puluhan Nano-Coins saat hancur."""
        if particle_manager:
            particle_manager.spawn_explosion(self.pos, count=36, color=COLOR_YELLOW, speed_mult=1.5)

        audio_service.play("explosion", volume=0.8)

        # Drop Gold Gem
        scrap_group.add(ExpGem(self.pos, gem_type="gold"))

        # Drop Supply Crate (Peti Emas)
        if crate_group is not None:
            crate_group.add(SupplyCrate(self.pos))

        # Drop hujan Nano-Coins (30 - 50 koin)
        if coins_group is not None:
            for _ in range(random.randint(6, 10)):
                offset = Vector2(random.uniform(-35, 35), random.uniform(-35, 35))
                coins_group.add(CoinDrop(self.pos + offset, value=5))

        self.kill()

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        cx, cy = int(screen_pos.x), int(screen_pos.y)

        # Aura emas berdenyut di sekeliling Elite
        aura_r = int(self.radius + 12 + 4 * math.sin(self.aura_pulse))
        aura_surf = pygame.Surface((aura_r * 2 + 6, aura_r * 2 + 6), pygame.SRCALPHA)
        pygame.draw.circle(aura_surf, (255, 215, 0, 75), (aura_r + 3, aura_r + 3), aura_r)
        pygame.draw.circle(aura_surf, (255, 255, 255, 120), (aura_r + 3, aura_r + 3), aura_r, 2)
        surface.blit(aura_surf, (cx - aura_r - 3, cy - aura_r - 3))

        self.draw_sprite(surface, screen_pos, scale=1.4)
        self.draw_health_bar(surface, screen_pos)


class BossDreadnought(BaseEnemy):
    """
    Boss Flagship Raksasa (Menit ke-10:00 / Wave 5).
    Menembakkan proyektil radial supernova dan memanggil kawanan drone.
    """

    def __init__(self, pos: Vector2, wave_scale: float = 1.0, elapsed_minutes: float = 0.0, player_level: int = 1):
        super().__init__(
            pos=pos,
            max_hp=2400.0 * wave_scale,
            speed=75.0,
            damage=35.0,
            radius=56.0,
            exp_type="gold",
            color=COLOR_RED,
            elapsed_minutes=elapsed_minutes,
            player_level=player_level
        )
        self.is_boss = True
        self.sprite_path = IMG_BOSS
        self.attack_timer = 2.0
        self.core_rotation = 0.0
        audio_service.play("boss_alert", volume=1.0)

    def update(self, dt: float, player_pos: Vector2, all_enemies=None,
               enemy_bullet_group=None, particle_manager=None):
        self.core_rotation += 2.0 * dt
        diff = player_pos - self.pos
        move_vec = safe_normalize(diff)
        self.facing_angle = math.atan2(move_vec.y, move_vec.x)
        self.pos += move_vec * self.speed * dt

        self.attack_timer -= dt
        if self.attack_timer <= 0.0:
            self.attack_timer = random.uniform(2.8, 4.2)
            pattern = random.choice(["RADIAL", "BURST_AIM", "SPAWN_MINIONS"])

            if pattern == "RADIAL" and enemy_bullet_group is not None:
                bullet_count = 16
                for i in range(bullet_count):
                    ang = (math.tau / bullet_count) * i + self.core_rotation
                    dir_vec = Vector2(math.cos(ang), math.sin(ang))
                    b = EnemyBullet(self.pos, dir_vec, speed=260.0, damage=12.0, color=COLOR_MAGENTA, size=6.0)
                    enemy_bullet_group.add(b)
                if particle_manager:
                    particle_manager.spawn_explosion(self.pos, count=12, color=COLOR_MAGENTA, speed_mult=0.5)

            elif pattern == "BURST_AIM" and enemy_bullet_group is not None:
                base_dir = safe_normalize(diff)
                for spread_deg in [-18, 0, 18]:
                    s_rad = math.radians(spread_deg)
                    cs, sn = math.cos(s_rad), math.sin(s_rad)
                    shot_dir = Vector2(base_dir.x * cs - base_dir.y * sn, base_dir.x * sn + base_dir.y * cs)
                    b = EnemyBullet(self.pos, safe_normalize(shot_dir), speed=380.0, damage=18.0, color=COLOR_RED, size=7.0)
                    enemy_bullet_group.add(b)

            elif pattern == "SPAWN_MINIONS" and all_enemies is not None:
                for _ in range(3):
                    spawn_offset = Vector2(random.uniform(-70, 70), random.uniform(-70, 70))
                    all_enemies.add(SwarmDrone(self.pos + spawn_offset))

        super().update(dt, player_pos, all_enemies, enemy_bullet_group, particle_manager)

    def die(self, particle_manager, scrap_group, pickup_group=None, crate_group=None, coins_group=None):
        """Ledakan spektakuler Flagship Boss, menjatuhkan multi-crate, gold gems, dan 150-250 Nano-Coins!"""
        if particle_manager:
            particle_manager.spawn_explosion(self.pos, count=64, color=COLOR_RED, speed_mult=2.2)

        audio_service.play("explosion", volume=1.0)

        # Drop multiple Gold Gems
        for _ in range(4):
            offset = Vector2(random.uniform(-40, 40), random.uniform(-40, 40))
            scrap_group.add(ExpGem(self.pos + offset, gem_type="gold"))

        # Drop Supply Crate
        if crate_group is not None:
            crate_group.add(SupplyCrate(self.pos))

        # Drop Hujan 150 - 250 Nano-Coins
        if coins_group is not None:
            for _ in range(16):
                offset = Vector2(random.uniform(-65, 65), random.uniform(-65, 65))
                coins_group.add(CoinDrop(self.pos + offset, value=12))

        self.kill()

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        self.draw_sprite(surface, screen_pos, scale=1.0)
        self.draw_health_bar(surface, screen_pos)
