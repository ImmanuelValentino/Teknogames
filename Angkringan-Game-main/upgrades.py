"""Permanent power-ups offered between levels: pick 1 of 3. They stack and last the whole run."""
import random

PERKS = {
    "alat_besar": {
        "label": "Alat Lebih Besar",
        "description": "Senjata/alat membesar: tembakan lebih lebar, ayunan sedikit lebih jauh",
        "size_mult": 1.35,
    },
    "jangkauan_jauh": {
        "label": "Jangkauan Jauh",
        "description": "+30% jangkauan serang (jarak tembak lebih laju)",
        "reach_mult": 1.3,
    },
    "sepatu_lincah": {
        "label": "Sepatu Lincah",
        "description": "+1 kecepatan lari",
        "speed": 1,
    },
    "tenaga_dalam": {
        "label": "Tenaga Dalam",
        "description": "+20% damage semua serangan",
        "damage_multiplier": 1.2,
    },
    "tangan_cepat": {
        "label": "Tangan Cepat",
        "description": "Jeda serangan 15% lebih singkat",
        "attack_cooldown_mult": 0.85,
    },
    "badan_baja": {
        "label": "Badan Baja",
        "description": "+30 HP maksimal",
        "max_hp": 30,
    },
    "jurus_ringan": {
        "label": "Jurus Ringan",
        "description": "Isi ulang tombol E 20% lebih cepat",
        "skill_cooldown_mult": 0.8,
    },
}


def choose(count=3):
    return random.sample(list(PERKS), count)


def apply_effects(player, effects):
    """Shared by perks and shop items: only the keys present are applied."""
    if "size_mult" in effects:
        player.size_mult *= effects["size_mult"]
    if "reach_mult" in effects:
        player.reach_mult *= effects["reach_mult"]
    if "speed" in effects:
        player.speed += effects["speed"]
    if "damage_multiplier" in effects:
        player.damage_multiplier *= effects["damage_multiplier"]
    if "attack_cooldown_mult" in effects:
        player.attack_cooldown = int(player.attack_cooldown * effects["attack_cooldown_mult"])
    if "skill_cooldown_mult" in effects:
        player.skill_cooldown = int(player.skill_cooldown * effects["skill_cooldown_mult"])
    if "max_hp" in effects:
        player.max_hp += effects["max_hp"]
        player.hp += effects["max_hp"]


def apply_perks(player, keys):
    for key in keys:
        apply_effects(player, PERKS[key])
