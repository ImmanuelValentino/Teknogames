"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - PARTICLE SYSTEM & CAMERA SCREEN SHAKE
=============================================================================
Konsep Desain & Akademis:
1. Object Lifecycle & Cleanup: Setiap partikel memiliki waktu hidup (lifetime)
   terbatas dan terhapus otomatis untuk mencegah kebocoran memori (memory leak).
2. Game Juice & Visual Polish: Efek visual partikel (muzzle flash, percikan ledakan,
   jejak api pendorong mech) meningkatkan kepuasan interaksi pemain (game feel).
3. 2D Camera Viewport & Screen Shake: Mengonversi koordinat dunia (World Space)
   ke koordinat layar (Screen Space) serta menambahkan efek getaran layar saat
   terjadi benturan keras atau ledakan roket.
=============================================================================
"""

import math
import random
import pygame
from pygame.math import Vector2
from src.settings import (
    ARENA_WIDTH, ARENA_HEIGHT, SCREEN_WIDTH, SCREEN_HEIGHT,
    COLOR_CYAN, COLOR_ORANGE, COLOR_YELLOW, COLOR_RED, COLOR_WHITE, COLOR_SHIELD
)


class Particle:
    """Representasi satu partikel individual dengan fisika vektor dan peluruhan usia."""

    def __init__(self, pos: Vector2, vel: Vector2, color, size: float, lifetime: float,
                 shape: str = "circle", shrink: bool = True, gravity: float = 0.0):
        self.pos = Vector2(pos)
        self.vel = Vector2(vel)
        self.color = color
        self.initial_size = max(1.0, size)
        self.size = self.initial_size
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.shape = shape
        self.shrink = shrink
        self.gravity = gravity
        self.is_alive = True

    def update(self, dt: float):
        """Memperbarui posisi dan status peluruhan partikel berbasis delta time."""
        self.lifetime -= dt
        if self.lifetime <= 0.0:
            self.is_alive = False
            return

        # Penerapan fisika gerak dan perlambatan (drag)
        self.pos += self.vel * dt
        self.vel *= (1.0 - 1.8 * dt)  # Hambatan udara
        self.vel.y += self.gravity * dt

        # Peluruhan ukuran partikel
        if self.shrink:
            progress = max(0.0, self.lifetime / self.max_lifetime)
            self.size = max(0.5, self.initial_size * progress)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        """Menggambar partikel ke layar dengan transformasi koordinat kamera."""
        screen_pos = self.pos - camera_offset
        # Cull partikel yang berada di luar layar viewport
        if not (-50 <= screen_pos.x <= SCREEN_WIDTH + 50 and -50 <= screen_pos.y <= SCREEN_HEIGHT + 50):
            return

        alpha_ratio = max(0.0, min(1.0, self.lifetime / self.max_lifetime))
        alpha = int(255 * alpha_ratio)

        r, g, b = self.color[:3]
        draw_color = (r, g, b)

        if self.shape == "circle":
            radius = int(self.size)
            if radius > 0:
                pygame.draw.circle(surface, draw_color, (int(screen_pos.x), int(screen_pos.y)), radius)
        elif self.shape == "spark":
            # Garis percikan yang memanjang sesuai arah gerak vektor kecepatan
            tail = screen_pos - self.vel * 0.03
            pygame.draw.line(surface, draw_color, (int(tail.x), int(tail.y)), (int(screen_pos.x), int(screen_pos.y)), max(1, int(self.size)))


class Shockwave:
    """Cincin gelombang kejut (shockwave) ekspansif untuk efek ledakan AOE."""

    def __init__(self, pos: Vector2, max_radius: float = 65.0, duration: float = 0.35, color=COLOR_ORANGE):
        self.pos = Vector2(pos)
        self.radius = 4.0
        self.max_radius = max_radius
        self.duration = duration
        self.timer = 0.0
        self.color = color
        self.is_alive = True

    def update(self, dt: float):
        self.timer += dt
        progress = self.timer / self.duration
        if progress >= 1.0:
            self.is_alive = False
            return
        self.radius = 4.0 + (self.max_radius - 4.0) * (progress ** 0.6)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        screen_pos = self.pos - camera_offset
        if not (-100 <= screen_pos.x <= SCREEN_WIDTH + 100 and -100 <= screen_pos.y <= SCREEN_HEIGHT + 100):
            return

        progress = self.timer / self.duration
        alpha = int(255 * (1.0 - progress))
        if alpha <= 0:
            return

        # Menggambar cincin dengan surface transparan khusus
        diameter = int(self.radius * 2) + 6
        wave_surf = pygame.Surface((diameter, diameter), pygame.SRCALPHA)
        center = (diameter // 2, diameter // 2)
        r, g, b = self.color[:3]
        thickness = max(1, int(4 * (1.0 - progress)))
        pygame.draw.circle(wave_surf, (r, g, b, alpha), center, int(self.radius), thickness)
        surface.blit(wave_surf, (int(screen_pos.x - center[0]), int(screen_pos.y - center[1])))


class ParticleManager:
    """
    Sistem manajer untuk memproduksi, memperbarui, dan merender partikel.
    """

    def __init__(self):
        self.particles = []
        self.shockwaves = []

    def clear(self):
        self.particles.clear( )
        self.shockwaves.clear()

    def update(self, dt: float):
        # Update partikel & filter yang masih hidup
        for p in self.particles:
            p.update(dt)
        self.particles = [p for p in self.particles if p.is_alive]

        for sw in self.shockwaves:
            sw.update(dt)
        self.shockwaves = [sw for sw in self.shockwaves if sw.is_alive]

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        for sw in self.shockwaves:
            sw.draw(surface, camera_offset)
        for p in self.particles:
            p.draw(surface, camera_offset)

    def spawn_explosion(self, pos: Vector2, count: int = 24, color=COLOR_ORANGE, speed_mult: float = 1.0):
        """Memicu ledakan partikel radial multi-warna dengan shockwave ekspansif."""
        self.shockwaves.append(Shockwave(pos, max_radius=80.0 * speed_mult, duration=0.38, color=color))
        self.shockwaves.append(Shockwave(pos, max_radius=45.0 * speed_mult, duration=0.22, color=COLOR_WHITE))

        palette = [color, COLOR_YELLOW, COLOR_ORANGE, COLOR_RED, COLOR_WHITE]
        for _ in range(count):
            angle = random.uniform(0, math.tau)
            speed = random.uniform(90.0, 360.0) * speed_mult
            vel = Vector2(math.cos(angle), math.sin(angle)) * speed
            part_color = random.choice(palette)
            lifetime = random.uniform(0.28, 0.60)
            size = random.uniform(2.5, 6.5)
            shape = random.choice(["circle", "spark"])
            self.particles.append(Particle(pos, vel, part_color, size, lifetime, shape=shape))

    def spawn_sparks(self, pos: Vector2, direction: Vector2 = None, count: int = 8, color=COLOR_YELLOW):
        """Membuat percikan kecil saat peluru mengenai musuh atau armor."""
        for _ in range(count):
            if direction and direction.length_squared() > 0.0001:
                base_angle = math.atan2(direction.y, direction.x)
                angle = base_angle + random.uniform(-0.8, 0.8)
            else:
                angle = random.uniform(0, math.tau)

            speed = random.uniform(100.0, 260.0)
            vel = Vector2(math.cos(angle), math.sin(angle)) * speed
            lifetime = random.uniform(0.14, 0.30)
            size = random.uniform(1.8, 3.8)
            self.particles.append(Particle(pos, vel, color, size, lifetime, shape="spark"))

    def spawn_thruster(self, pos: Vector2, angle_rad: float, speed: float = 200.0, color=None):
        """Menghasilkan semburan gas plasma dan percikan api dari nozzle thruster."""
        spread = random.uniform(-0.25, 0.25)
        dir_angle = angle_rad + math.pi + spread
        vel = Vector2(math.cos(dir_angle), math.sin(dir_angle)) * random.uniform(speed * 0.5, speed)
        if color is not None:
            c = random.choice([color, COLOR_WHITE])
        else:
            c = random.choice([COLOR_CYAN, COLOR_WHITE, (0, 200, 255), COLOR_SHIELD])
        self.particles.append(Particle(pos, vel, c, random.uniform(3.0, 5.5), random.uniform(0.12, 0.25), shape="circle"))
        if random.random() < 0.4:
            self.particles.append(Particle(pos, vel * 1.3, COLOR_WHITE, random.uniform(1.5, 3.0), random.uniform(0.08, 0.16), shape="spark"))

    def spawn_dash_trail(self, pos: Vector2, size: float = 14.0, color=COLOR_CYAN):
        """Jejak bayangan neon (afterimage) saat pemain menggunakan Dash."""
        self.particles.append(Particle(pos, Vector2(0, 0), color, size, 0.20, shape="circle", shrink=True))

    def spawn_muzzle_flash(self, pos: Vector2, angle_rad: float, color=COLOR_YELLOW):
        """Kilatan moncong senjata saat melepaskan tembakan."""
        for _ in range(4):
            spread = random.uniform(-0.4, 0.4)
            vel = Vector2(math.cos(angle_rad + spread), math.sin(angle_rad + spread)) * random.uniform(60, 180)
            lifetime = random.uniform(0.06, 0.12)
            size = random.uniform(2.0, 4.0)
            self.particles.append(Particle(pos, vel, color, size, lifetime, shape="spark"))


class Camera:
    """
    Kamera 2D Viewport dengan pelacakan halus (Smooth Follow) dan efek Screen Shake.
    """

    def __init__(self, screen_w: int = SCREEN_WIDTH, screen_h: int = SCREEN_HEIGHT):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.offset = Vector2(0, 0)
        self.target_pos = Vector2(0, 0)

        # Parameter Screen Shake
        self.shake_duration = 0.0
        self.shake_magnitude = 0.0
        self.shake_offset = Vector2(0, 0)

    def follow(self, target_pos: Vector2, dt: float, smoothing: float = 10.0):
        """
        Mengikuti posisi target secara halus menggunakan interpolasi lerp.
        Juga memastikan kamera tidak keluar dari batas arena (clamping).
        """
        # Posisi ideal kamera (pusat layar berada di target)
        desired_x = target_pos.x - self.screen_w / 2
        desired_y = target_pos.y - self.screen_h / 2

        # Clamping batas arena
        desired_x = max(0, min(desired_x, ARENA_WIDTH - self.screen_w))
        desired_y = max(0, min(desired_y, ARENA_HEIGHT - self.screen_h))

        # Smooth Lerp
        t = min(1.0, smoothing * dt)
        self.offset.x += (desired_x - self.offset.x) * t
        self.offset.y += (desired_y - self.offset.y) * t

        # Update efek screen shake
        if self.shake_duration > 0:
            self.shake_duration -= dt
            progress = max(0.0, self.shake_duration)
            current_mag = self.shake_magnitude * (progress ** 1.2)
            self.shake_offset.x = random.uniform(-current_mag, current_mag)
            self.shake_offset.y = random.uniform(-current_mag, current_mag)
        else:
            self.shake_offset = Vector2(0, 0)

    def add_shake(self, magnitude: float = 6.0, duration: float = 0.25):
        """Memicu getaran layar saat terjadi ledakan atau benturan dahsyat."""
        self.shake_magnitude = max(self.shake_magnitude, magnitude)
        self.shake_duration = max(self.shake_duration, duration)

    def get_render_offset(self) -> Vector2:
        """Mengembalikan offset kamera akhir beserta pergeseran getaran (shake)."""
        return self.offset + self.shake_offset

    def to_screen(self, world_pos: Vector2) -> Vector2:
        """Konversi koordinat dunia ke koordinat layar."""
        return world_pos - self.get_render_offset()

    def to_world(self, screen_pos: Vector2) -> Vector2:
        """Konversi koordinat layar (misal: kursor mouse) ke koordinat arena."""
        return screen_pos + self.get_render_offset()
