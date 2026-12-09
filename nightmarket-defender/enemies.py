import math
import random

import pygame

from settings import (
    GROUND_Y, SCREEN_WIDTH,
    COLOR_POCONG, COLOR_KUNTILANAK, COLOR_GENDERUWO, COLOR_NENEK_GAYUNG,
)
from sprites import load_frames, load_item_icon, red_flash


class Enemy(pygame.sprite.Sprite):
    name = "Enemy"
    color = (200, 200, 200)
    max_hp = 40
    speed = 1.5
    damage = 8
    coin_drop = 5
    score_value = 10
    sprite_name = None
    is_boss = False  # a boss gets its own health bar on screen
    cart_share = 0.4  # the chance that one of these goes for the cart instead of the player
    anim_interval = 250
    attack_anim_interval = 200
    hurt_duration = 150
    sfx_spawn = None   # played once as it appears
    sfx_attack = None  # played when it strikes

    def __init__(self, x, y):
        super().__init__()
        # Enemy art faces left (toward the player), so frames[0] is the
        # left-facing set and frames[1] the flipped right-facing one.
        self.frames = load_frames(self.sprite_name) if self.sprite_name else None
        self.attack_frames = load_frames(f"{self.sprite_name}_attack") if self.sprite_name else None
        self.attack_anim_start = None
        self.hurt_start = None
        if self.frames:
            self.image = self.frames[0][0]
        else:
            self.image = pygame.Surface((34, 54))
            self.image.fill(self.color)
        self.anim_index = 0
        self.last_anim_time = 0
        self.rect = self.image.get_rect(midbottom=(x, y))
        # speeds are fractions of a pixel a frame, which a Rect cannot hold
        self.pos_x = float(self.rect.centerx)
        self.hp = self.max_hp
        self.last_attack_time = 0
        self.attack_cooldown = 800
        self.slow_until = 0
        # decided once, as it appears; a cart-seeker stops this far from the cart's middle
        self.targets_cart = random.random() < self.cart_share
        self.cart_reach = 0
        self.item_drop = None   # key of the free shop item this ghost carries, if any (see Economy.roll_item_drop)
        self.hit_count = 0      # hits taken since the game last paid out hit-coins
        self.announced = False  # its spawn sound has played
        self.player = None      # set each frame by the game, for enemies that react to the player
        self.events = []        # sound cues ("sfx:name.wav") for the game to play

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        self.hurt_start = pygame.time.get_ticks()
        self.hit_count += 1

    def shadow_pos(self):
        return self.rect.midbottom

    def is_alive(self):
        return self.hp > 0

    def apply_slow(self, factor, duration_ms):
        self.slow_until = pygame.time.get_ticks() + duration_ms
        self._slow_factor = factor

    def current_speed(self):
        if pygame.time.get_ticks() < self.slow_until:
            return self.speed * getattr(self, "_slow_factor", 1.0)
        return self.speed

    def move_towards(self, target_x):
        speed = self.current_speed()
        self.pos_x += max(-speed, min(speed, target_x - self.pos_x))
        self.rect.centerx = round(self.pos_x)

    def push(self, dx):
        """Shove the enemy sideways (a knockback)."""
        self.pos_x += dx
        self.rect.centerx = round(self.pos_x)

    def is_at(self, cart):
        """Whether a cart-seeker has reached the spot it breaks the cart from."""
        return abs(self.pos_x - cart.rect.centerx) <= self.cart_reach

    def can_attack(self):
        return pygame.time.get_ticks() - self.last_attack_time >= self.attack_cooldown

    def register_attack(self):
        self.last_attack_time = pygame.time.get_ticks()
        self.attack_anim_start = self.last_attack_time

    def update(self, dt, target_x, stop_within=0):
        if abs(self.pos_x - target_x) > stop_within:
            self.move_towards(target_x)
        self.animate(target_x)

    def animate(self, target_x):
        if not self.frames:
            return
        now = pygame.time.get_ticks()
        self.image = self.pose(now, 1 if target_x > self.rect.centerx else 0)
        if self.hurt_start is not None and now - self.hurt_start < self.hurt_duration:
            self.image = red_flash(self.image)

    def pose(self, now, side):
        if self.attack_frames and self.attack_anim_start is not None:
            step = (now - self.attack_anim_start) // self.attack_anim_interval
            if step < len(self.attack_frames[0]):
                return self.attack_frames[side][step]
            self.attack_anim_start = None
        if now - self.last_anim_time >= self.anim_interval:
            self.last_anim_time = now
            self.anim_index = (self.anim_index + 1) % len(self.frames[0])
        return self.frames[side][self.anim_index]

    def image_rect(self):
        """Where to draw the image: attack frames differ in size from the hitbox."""
        return self.image.get_rect(midbottom=self.rect.midbottom)


class Vanish(pygame.sprite.Sprite):
    """A defeated enemy's last pose, flashing red as it drifts up and fades."""
    duration = 450

    def __init__(self, enemy):
        super().__init__()
        self.pose = red_flash(enemy.image)
        self.image = self.pose
        self.rect = enemy.image_rect()
        self.start = pygame.time.get_ticks()

    def update(self, dt):
        left = 1 - (pygame.time.get_ticks() - self.start) / self.duration
        if left <= 0:
            self.kill()
            return
        self.image = self.pose.copy()
        self.image.set_alpha(int(255 * left))
        self.rect.y -= 1


class CoinPop(pygame.sprite.Sprite):
    """A little gold coin and '+n' that floats up from an enemy that was just hit."""
    duration = 600

    def __init__(self, pos, amount):
        super().__init__()
        from ui import FONT_SMALL, draw_coin, GOLD, SHADOW
        label = FONT_SMALL.render(f"+{amount}", True, GOLD)
        shade = FONT_SMALL.render(f"+{amount}", True, SHADOW)
        self.image = pygame.Surface((label.get_width() + 24, 22), pygame.SRCALPHA)
        draw_coin(self.image, (10, 11))
        self.image.blit(shade, (22, 3))
        self.image.blit(label, (21, 1))
        self.rect = self.image.get_rect(midbottom=pos)
        self.start = pygame.time.get_ticks()
        self.base = self.image.copy()

    def update(self, dt):
        left = 1 - (pygame.time.get_ticks() - self.start) / self.duration
        if left <= 0:
            self.kill()
            return
        self.image = self.base.copy()
        self.image.set_alpha(int(255 * min(1.0, left * 1.6)))
        self.rect.y -= 1


class ItemPop(pygame.sprite.Sprite):
    """The free item a defeated ghost was carrying: its icon, name and effect float up and fade."""
    duration = 2600

    def __init__(self, pos, key, recipe):
        super().__init__()
        from ui import FONT_SMALL, GOLD, CREAM, PANEL_EDGE
        icon = load_item_icon(key, 44)
        title = FONT_SMALL.render(f"GRATIS! {recipe['label']}", True, GOLD)
        desc = FONT_SMALL.render(recipe["description"], True, CREAM)
        pad = 10
        text_x = pad + (52 if icon else 0)
        width = text_x + max(title.get_width(), desc.get_width()) + pad
        self.base = pygame.Surface((width, 56), pygame.SRCALPHA)
        panel = pygame.Surface(self.base.get_size(), pygame.SRCALPHA)
        pygame.draw.rect(panel, (24, 16, 18, 230), panel.get_rect(), border_radius=10)
        self.base.blit(panel, (0, 0))
        pygame.draw.rect(self.base, PANEL_EDGE, self.base.get_rect(), 2, border_radius=10)
        if icon:
            self.base.blit(icon, (pad - 2, 6))
        self.base.blit(title, (text_x, 8))
        self.base.blit(desc, (text_x, 31))
        self.image = self.base
        self.rect = self.image.get_rect(midbottom=pos)
        self.rect.clamp_ip(pygame.Rect(8, 8, SCREEN_WIDTH - 16, 10000))  # keep it fully on screen
        self.start = pygame.time.get_ticks()
        self.y = float(self.rect.y)

    def update(self, dt):
        age = pygame.time.get_ticks() - self.start
        if age >= self.duration:
            self.kill()
            return
        self.y -= 0.35
        self.rect.y = round(self.y)
        left = 1 - age / self.duration
        if left < 0.3:  # it holds, then fades out
            self.image = self.base.copy()
            self.image.set_alpha(int(255 * left / 0.3))


class Pocong(Enemy):
    name = "Pocong"
    sprite_name = "pocong"
    color = COLOR_POCONG
    max_hp = 70
    speed = 1.0
    damage = 10
    coin_drop = 6
    score_value = 12
    cart_share = 0.5
    attack_anim_interval = 400
    sfx_spawn = "pocong_moan.wav"
    sfx_attack = "pocong_hop.wav"


class Kuntilanak(Enemy):
    name = "Kuntilanak"
    sprite_name = "kuntilanak"
    color = COLOR_KUNTILANAK
    max_hp = 30
    speed = 2.6
    damage = 6
    coin_drop = 4
    score_value = 10
    cart_share = 0.3
    sfx_spawn = "kuntilanak_laugh.wav"
    sfx_attack = "kuntilanak_shriek.wav"


class Genderuwo(Enemy):
    """The final boss: huge, armoured and hard to bring down. It stalks the player and
    keeps leaping back and forth over them, untouchable in the air, to close the distance."""
    name = "Genderuwo"
    sprite_name = "genderuwo"
    color = COLOR_GENDERUWO
    is_boss = True
    cart_share = 1.0  # it has come to flatten the angkringan
    max_hp = 1100
    defense = 0.65    # takes only this share of every hit
    speed = 1.15
    damage = 22
    coin_drop = 80
    score_value = 250
    sfx_spawn = "genderuwo_roar.wav"
    sfx_attack = "genderuwo_stomp.wav"

    notice_range = 420   # it only goes after the player this close
    jump_cooldown = 2600
    jump_windup = 350
    jump_time = 750
    jump_height = 170
    land_damage = 18
    land_radius = 85

    def __init__(self, x, y):
        super().__init__(x, y)
        self.jump_state = None  # None, "windup" or "air"
        self.jump_started = 0
        self.jump_from = 0.0
        self.jump_to = 0.0
        self.next_jump = pygame.time.get_ticks() + 2500
        self.lift = 0

    @property
    def airborne(self):
        return self.jump_state == "air"

    def take_damage(self, amount):
        if self.airborne:  # it cannot be hit mid-leap
            return
        super().take_damage(max(1, amount * self.defense))

    def shadow_pos(self):
        return (self.rect.centerx, GROUND_Y)

    def start_windup(self, now):
        p = self.player
        side = 1 if p.rect.centerx > self.pos_x else -1
        # land on the far side of the player
        self.jump_to = max(60.0, min(SCREEN_WIDTH - 60.0, p.rect.centerx + side * 110))
        self.jump_from = self.pos_x
        self.jump_state = "windup"
        self.jump_started = now
        self.events.append("sfx:genderuwo_roar.wav")

    def update(self, dt, target_x, stop_within=0):
        now = pygame.time.get_ticks()
        p = self.player
        if self.jump_state == "windup":
            if now - self.jump_started >= self.jump_windup:
                self.jump_state = "air"
                self.jump_started = now
        elif self.jump_state == "air":
            t = min(1.0, (now - self.jump_started) / self.jump_time)
            self.pos_x = self.jump_from + (self.jump_to - self.jump_from) * t
            self.lift = int(4 * self.jump_height * t * (1 - t))
            self.rect.centerx = round(self.pos_x)
            self.rect.bottom = GROUND_Y - self.lift
            if t >= 1.0:
                self.jump_state = None
                self.lift = 0
                self.rect.bottom = GROUND_Y
                self.next_jump = now + self.jump_cooldown
                self.events.append("sfx:genderuwo_stomp.wav")
                if p and abs(p.rect.centerx - self.pos_x) <= self.land_radius and p.rect.bottom >= GROUND_Y - 30:
                    p.take_damage(self.land_damage)
        else:
            near = p is not None and abs(p.rect.centerx - self.pos_x) < self.notice_range
            if near and now >= self.next_jump:
                self.start_windup(now)
            elif near:
                # hunt the player instead of the cart while they are close
                self.move_towards(p.rect.centerx)
            elif abs(self.pos_x - target_x) > stop_within:
                self.move_towards(target_x)
        self.animate(self.jump_to if self.jump_state else (p.rect.centerx if p and abs(p.rect.centerx - self.pos_x) < self.notice_range else target_x))

    def can_attack(self):
        return not self.jump_state and super().can_attack()


class NenekGayung(Enemy):
    """Splashes a small puddle-damage aura around itself periodically."""
    name = "Nenek Gayung"
    sprite_name = "nenek_gayung"
    color = COLOR_NENEK_GAYUNG
    max_hp = 50
    speed = 1.4
    damage = 5
    coin_drop = 7
    score_value = 15
    splash_radius = 60
    splash_damage = 4
    splash_cooldown = 2000
    sfx_spawn = "nenek_trickle.wav"
    sfx_attack = "nenek_splash.wav"

    def __init__(self, x, y):
        super().__init__(x, y)
        self.last_splash_time = 0

    def try_splash(self, player):
        now = pygame.time.get_ticks()
        if now - self.last_splash_time < self.splash_cooldown:
            return False
        dist = abs(self.rect.centerx - player.rect.centerx)
        if dist <= self.splash_radius:
            player.take_damage(self.splash_damage)
            self.last_splash_time = now
            self.attack_anim_start = now
            return True
        self.last_splash_time = now
        return False


ENEMY_TYPES = [Pocong, Kuntilanak, Genderuwo, NenekGayung]
