import pygame

from settings import (
    COLOR_AUDREY, COLOR_HYORIE, COLOR_APRIL, COLOR_RICHARDO,
    GROUND_Y, SCREEN_WIDTH,
)
from sprites import load_frames, red_flash


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, damage, speed=10, color=(255, 220, 150),
                 sprite="wedang", pierces=False, scale=1.0):
        super().__init__()
        frames = load_frames(sprite)
        if frames:
            self.image = frames[0 if direction > 0 else 1][0]
            if scale != 1.0:
                size = (round(self.image.get_width() * scale), round(self.image.get_height() * scale))
                self.image = pygame.transform.scale(self.image, size)
        else:
            self.image = pygame.Surface((14, 14))
            self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.damage = damage
        self.speed = speed
        self.pierces = pierces  # passes through enemies, hurting each one once
        self.struck = set()

    def update(self, dt):
        self.rect.x += self.direction * self.speed
        if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
            self.kill()

    def strike(self, enemy):
        """Hurt an enemy it touches; returns True if that used the projectile up."""
        if enemy in self.struck:
            return False
        enemy.take_damage(self.damage)
        if self.pierces:
            self.struck.add(enemy)
            return False
        self.kill()
        return True


class Trap(pygame.sprite.Sprite):
    def __init__(self, x, y, slow_factor=0.4, duration=6000, color=(210, 190, 90), sprite="tikar"):
        super().__init__()
        frames = load_frames(sprite)
        if frames:
            # the mat lies flat, so the ground line runs through its middle
            self.image = frames[0][0]
            self.rect = self.image.get_rect(center=(x, y))
        else:
            self.image = pygame.Surface((40, 12))
            self.image.fill(color)
            self.rect = self.image.get_rect(midbottom=(x, y))
        self.slow_factor = slow_factor
        self.spawn_time = pygame.time.get_ticks()
        self.duration = duration

    def update(self, dt):
        if pygame.time.get_ticks() - self.spawn_time > self.duration:
            self.kill()

    def touch(self, enemy):
        """Called every frame for each enemy standing on the mat."""
        enemy.apply_slow(self.slow_factor, 500)


class EnchantedTrap(Trap):
    """Richardo's skill: a glowing mat that also keeps hurting whoever stands on it."""

    def __init__(self, x, y, damage, tick=300, slow_factor=0.3, duration=5000):
        super().__init__(x, y, slow_factor, duration, sprite="tikar_sakti")
        self.damage = damage
        self.tick = tick        # ms between hurts for one enemy
        self.last_hurt = {}

    def touch(self, enemy):
        super().touch(enemy)
        now = pygame.time.get_ticks()
        if now - self.last_hurt.get(enemy, -self.tick) >= self.tick:
            self.last_hurt[enemy] = now
            enemy.take_damage(self.damage)


class Player(pygame.sprite.Sprite):
    name = "Player"
    role = "Base"
    color = (200, 200, 200)
    max_hp = 100
    speed = 4
    attack_cooldown = 500
    sprite_name = None
    anim_interval = 150
    attack_anim_interval = 100
    hurt_duration = 250
    # the second skill (E): stronger than the attack, but it has to recharge
    skill_name = "Jurus"
    skill_cooldown = 22000
    skill_anim_interval = 150

    def __init__(self, x, y):
        super().__init__()
        self.frames = load_frames(self.sprite_name) if self.sprite_name else None
        self.attack_frames = load_frames(f"{self.sprite_name}_attack") if self.sprite_name else None
        self.skill_frames = load_frames(f"{self.sprite_name}_skill") if self.sprite_name else None
        # the attack or skill being played: (its frames, when it began, ms per frame)
        self.action = None
        self.last_skill_time = None
        # frame 0 is the damaged pose, frame 1 the knocked-out one
        self.down_frames = load_frames(f"{self.sprite_name}_down") if self.sprite_name else None
        self.hurt_start = None
        if self.frames:
            self.image = self.frames[0][0]
        else:
            self.image = pygame.Surface((36, 56))
            self.image.fill(self.color)
        self.anim_index = 0
        self.last_anim_time = 0
        self.rect = self.image.get_rect(midbottom=(x, y))
        self.hp = self.max_hp
        self.facing = 1
        self.last_attack_time = 0
        self.damage_multiplier = 1.0
        self.reach_mult = 1.0   # perks: longer melee reach / faster shots
        self.size_mult = 1.0    # perks: bigger tool (shots grow, swings reach a bit further)

    def move(self, dx):
        self.rect.x += dx * self.speed
        self.rect.x = max(0, min(self.rect.x, SCREEN_WIDTH - self.rect.width))
        if dx != 0:
            self.facing = 1 if dx > 0 else -1
        self.animate(moving=dx != 0)

    def animate(self, moving):
        if not self.frames:
            return
        now = pygame.time.get_ticks()
        hurt = self.hurt_start is not None and now - self.hurt_start < self.hurt_duration
        self.image = self.pose(now, moving, hurt)
        if hurt:
            self.image = red_flash(self.image)

    def pose(self, now, moving, hurt):
        side = 0 if self.facing > 0 else 1
        if self.down_frames and not self.is_alive():
            # the last hit: flinch, then drop
            return self.down_frames[side][0 if hurt else 1]
        if self.action:
            frames, began, interval = self.action
            step = (now - began) // interval
            if step < len(frames[0]):
                return frames[side][step]
            self.action = None
        if self.down_frames and hurt:
            return self.down_frames[side][0]
        if not moving:
            self.anim_index = 0
        elif now - self.last_anim_time >= self.anim_interval:
            self.last_anim_time = now
            self.anim_index = (self.anim_index + 1) % len(self.frames[0])
        return self.frames[side][self.anim_index]

    def image_rect(self):
        """Where to draw the image: attack frames are wider than the hitbox."""
        return self.image.get_rect(midbottom=self.rect.midbottom)

    def can_attack(self):
        return pygame.time.get_ticks() - self.last_attack_time >= self.attack_cooldown

    def attack(self, enemies, projectiles, traps):
        """Override in subclasses. Returns True if an attack was performed."""
        if not self.can_attack():
            return False
        self.last_attack_time = pygame.time.get_ticks()
        if self.attack_frames:
            self.action = (self.attack_frames, self.last_attack_time, self.attack_anim_interval)
        return True

    def skill_charge(self):
        """0..1: how far the skill has recharged since its last use."""
        if self.last_skill_time is None:
            return 1.0
        return min(1.0, (pygame.time.get_ticks() - self.last_skill_time) / self.skill_cooldown)

    def use_skill(self, enemies, projectiles, traps):
        """Override in subclasses. Returns True if the skill was used."""
        if self.skill_charge() < 1:
            return False
        self.last_skill_time = pygame.time.get_ticks()
        if self.skill_frames:
            self.action = (self.skill_frames, self.last_skill_time, self.skill_anim_interval)
        return True

    def melee_range(self, base):
        return base * self.reach_mult * (1 + 0.5 * (self.size_mult - 1))

    def reach(self, length):
        """The strip of the lane in front of the player, length px long."""
        strip = pygame.Rect(0, self.rect.top - 30, length, self.rect.height + 50)
        if self.facing > 0:
            strip.left = self.rect.centerx
        else:
            strip.right = self.rect.centerx
        return strip

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        self.hurt_start = pygame.time.get_ticks()

    def is_alive(self):
        return self.hp > 0


class Audrey(Player):
    name = "Audrey"
    sprite_name = "audrey"
    role = "Racik Sate (Melee Brawler)"
    color = COLOR_AUDREY
    max_hp = 120
    speed = 4
    attack_cooldown = 450
    knockback = 45
    attack_range = 95  # the fan's swing reaches ~87px past her centre
    damage = 18
    skill_name = "Semburan Api"
    skill_range = 185
    skill_damage = 45

    def attack(self, enemies, projectiles, traps):
        if not super().attack(enemies, projectiles, traps):
            return False
        # a forward swing matching the fan's visible reach, not a box around her
        swing = self.reach(self.melee_range(self.attack_range))
        for enemy in enemies:
            if swing.colliderect(enemy.rect):
                enemy.take_damage(self.damage * self.damage_multiplier)
                enemy.push(self.facing * self.knockback)  # the fan's gust blows them back
        return True

    def use_skill(self, enemies, projectiles, traps):
        """A sweep of flame from the fan burns everything in front of her."""
        if not super().use_skill(enemies, projectiles, traps):
            return False
        flame = self.reach(self.melee_range(self.skill_range))
        for enemy in enemies:
            if flame.colliderect(enemy.rect):
                enemy.take_damage(self.skill_damage * self.damage_multiplier)
        return True


class Hyorie(Player):
    name = "Hyorie"
    sprite_name = "hyorie"
    role = "Barista Wedang (Ranged)"
    color = COLOR_HYORIE
    max_hp = 90
    speed = 4
    attack_cooldown = 600
    damage = 26
    skill_name = "Wedang Mendidih"
    skill_damage = 34

    def attack(self, enemies, projectiles, traps):
        if not super().attack(enemies, projectiles, traps):
            return False
        x = self.rect.centerx + self.facing * 20
        y = self.rect.centery
        projectiles.add(Projectile(x, y, self.facing, self.damage * self.damage_multiplier,
                                   speed=10 * self.reach_mult, scale=self.size_mult))
        return True

    def use_skill(self, enemies, projectiles, traps):
        """A big splash of boiling wedang that passes through every enemy in its way."""
        if not super().use_skill(enemies, projectiles, traps):
            return False
        projectiles.add(Projectile(self.rect.centerx + self.facing * 30, self.rect.centery, self.facing,
                                   self.skill_damage * self.damage_multiplier, speed=13 * self.reach_mult,
                                   sprite="wedang_big", pierces=True, scale=self.size_mult))
        return True


class April(Player):
    name = "April"
    sprite_name = "april"
    role = "Cleaner"
    color = COLOR_APRIL
    max_hp = 110
    speed = 5
    attack_cooldown = 400
    attack_anim_interval = 150
    attack_range = 60
    damage = 10
    knockback = 30
    skill_name = "Semburan Sambal"
    skill_range = 125
    skill_damage = 22
    skill_knockback = 110

    def attack(self, enemies, projectiles, traps):
        if not super().attack(enemies, projectiles, traps):
            return False
        hit_box = self.rect.inflate(self.melee_range(self.attack_range), 20)
        for enemy in enemies:
            if hit_box.colliderect(enemy.rect):
                enemy.take_damage(self.damage * self.damage_multiplier)
                enemy.push(self.facing * self.knockback)
        return True

    def use_skill(self, enemies, projectiles, traps):
        """A burst of sambal that scorches the enemies in front of her and blows them far back."""
        if not super().use_skill(enemies, projectiles, traps):
            return False
        burst = self.reach(self.melee_range(self.skill_range))
        for enemy in enemies:
            if burst.colliderect(enemy.rect):
                enemy.take_damage(self.skill_damage * self.damage_multiplier)
                enemy.push(self.facing * self.skill_knockback)
        return True


class Richardo(Player):
    name = "Richardo"
    sprite_name = "richardo"
    role = "Kasir/Marksman (Ranged)"
    color = COLOR_RICHARDO
    max_hp = 100
    speed = 4
    attack_cooldown = 350       # rapid fire to keep up with fast ghosts
    attack_anim_interval = 100
    damage = 14
    projectile_speed = 16
    skill_name = "Tikar Sakti"
    skill_anim_interval = 220
    skill_damage = 10   # per tick, to each enemy standing on the mat

    def attack(self, enemies, projectiles, traps):
        """Flings a gust of wind off the woven mat; it flies straight and is spent on the first ghost it hits."""
        if not super().attack(enemies, projectiles, traps):
            return False
        x = self.rect.centerx + self.facing * 30
        projectiles.add(Projectile(x, self.rect.centery, self.facing,
                                   self.damage * self.damage_multiplier,
                                   speed=self.projectile_speed * self.reach_mult, sprite="tikar_sakti",
                                   scale=self.size_mult))
        return True

    def use_skill(self, enemies, projectiles, traps):
        """Lays a glowing mat that slows enemies more and hurts them for as long as they stand on it."""
        if not super().use_skill(enemies, projectiles, traps):
            return False
        x = self.rect.centerx + self.facing * 40
        traps.add(EnchantedTrap(x, GROUND_Y, damage=self.skill_damage * self.damage_multiplier))
        return True


CHARACTERS = [Audrey, Hyorie, April, Richardo]
