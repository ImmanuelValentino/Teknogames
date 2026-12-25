import random

from upgrades import apply_effects

HIT_COIN = 1  # coins dropped by every hit that lands on an enemy
ITEM_DROP_CHANCE = 0.15  # the chance that a ghost appears carrying a free shop item
MAX_CARRIERS = 1         # at most this many item-carrying ghosts alive at once

# What the Wedang Ronde cart sells. Each item is bought once per level; the effects
# use the same keys as upgrades.PERKS, plus "repair_cart" and "heal".
RECIPES = {
    "sambal_pedas": {
        "label": "Sambal Pedas Neraka",
        "cost": 40,
        "description": "+25% damage semua serangan",
        "damage_multiplier": 1.25,
    },
    "kopi_jos": {
        "label": "Kopi Jos Spesial",
        "cost": 80,
        "description": "+50% damage semua serangan",
        "damage_multiplier": 1.5,
    },
    "jahe_hangat": {
        "label": "Wedang Jahe Hangat",
        "cost": 45,
        "description": "+30 HP maksimal & pulih 40 HP",
        "max_hp": 30,
        "heal": 40,
    },
    "pandan_sigap": {
        "label": "Teh Pandan Sigap",
        "cost": 45,
        "description": "+1 kecepatan lari",
        "speed": 1,
    },
    "ronde_kilat": {
        "label": "Ronde Kilat",
        "cost": 60,
        "description": "Serangan 15% lebih cepat",
        "attack_cooldown_mult": 0.85,
    },
    "wedang_uwuh": {
        "label": "Wedang Uwuh Segar",
        "cost": 70,
        "description": "Isi ulang tombol E 25% lebih cepat",
        "skill_cooldown_mult": 0.75,
    },
    "jangkauan_sereh": {
        "label": "Sereh Panjang",
        "cost": 55,
        "description": "+25% jangkauan serang",
        "reach_mult": 1.25,
    },
    "kuah_gerobak": {
        "label": "Kuah Penguat Gerobak",
        "cost": 50,
        "description": "Perbaiki gerobak +150 HP",
        "repair_cart": 150,
    },
}


class Economy:
    def __init__(self):
        self.coins = 0
        self.score = 0
        self.owned_recipes = []

    def add_kill_reward(self, enemy):
        self.coins += enemy.coin_drop
        self.score += enemy.score_value

    def add_hit_reward(self, hits):
        """Coins for hits that landed, whether or not the enemy died."""
        gained = hits * HIT_COIN
        self.coins += gained
        return gained

    def add_survival_bonus(self, seconds):
        self.score += seconds

    def can_afford(self, recipe_key):
        recipe = RECIPES[recipe_key]
        return self.coins >= recipe["cost"] and recipe_key not in self.owned_recipes

    def buy_recipe(self, recipe_key, player, cart=None):
        if not self.can_afford(recipe_key):
            return False
        self.coins -= RECIPES[recipe_key]["cost"]
        self._receive(recipe_key, player, cart)
        return True

    def _receive(self, recipe_key, player, cart=None):
        recipe = RECIPES[recipe_key]
        self.owned_recipes.append(recipe_key)
        apply_effects(player, recipe)
        if "heal" in recipe:
            player.hp = min(player.max_hp, player.hp + recipe["heal"])
        if "repair_cart" in recipe and cart is not None:
            cart.repair(recipe["repair_cart"])

    # ---------- free items carried by ghosts ----------
    def roll_item_drop(self, carried):
        """Called as a ghost appears: the key of the free item it carries, or None.
        carried: keys already carried by ghosts still alive. Never offers an item
        the player owns or one another ghost is already carrying."""
        if len(carried) >= MAX_CARRIERS or random.random() >= ITEM_DROP_CHANCE:
            return None
        pool = [key for key in RECIPES if key not in self.owned_recipes and key not in carried]
        return random.choice(pool) if pool else None

    def grant_item(self, recipe_key, player, cart=None):
        """The carrier was defeated. Returns True if the item was received; when the
        player bought it in the meantime, its price is paid out in coins instead."""
        if recipe_key in self.owned_recipes:
            self.coins += RECIPES[recipe_key]["cost"]
            return False
        self._receive(recipe_key, player, cart)
        return True
