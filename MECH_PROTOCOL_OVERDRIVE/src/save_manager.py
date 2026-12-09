# -*- coding: utf-8 -*-
"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - PERSISTENT DATABASE & SAVE MANAGER
=============================================================================
Menyimpan dan memuat seluruh data progres persisten pemain ke file 'save_data.json':
1. Mata Uang (Nano-Coins) yang dikumpulkan dari membunuh monster & elite.
2. Upgrade Permanen Stat Dasar di Armory (Max HP, Shield, Speed, Damage, Magnet, Armor, Greed).
3. Daily & Weekly Quests (Tracking misi harian dan mingguan dengan reward koin).
4. Rekor Skor Tertinggi (High Score) & Statistik Karir.
5. Peta/Sektor yang terbuka (Unlocked Maps).
=============================================================================
"""

import json
import os
import time
from datetime import datetime, date

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAVE_FILE = os.path.join(BASE_DIR, "save_data.json")

# Definisi Upgrade Permanen di Armory
UPGRADE_DEFINITIONS = {
    "hull_hp": {
        "name": "Reinforced Nanite Hull",
        "desc": "+15 Max Hull HP per level",
        "max_level": 5,
        "base_cost": 150,
        "cost_multiplier": 1.8,
        "stat_key": "hp",
        "bonus_per_level": 15.0
    },
    "shield": {
        "name": "Phase Shield Capacitor",
        "desc": "+12 Max Shield Energy per level",
        "max_level": 5,
        "base_cost": 120,
        "cost_multiplier": 1.7,
        "stat_key": "shield",
        "bonus_per_level": 12.0
    },
    "speed": {
        "name": "Overdrive Servomotors",
        "desc": "+15 Movement Speed per level",
        "max_level": 5,
        "base_cost": 200,
        "cost_multiplier": 2.0,
        "stat_key": "speed",
        "bonus_per_level": 15.0
    },
    "damage": {
        "name": "High-Output Reactor",
        "desc": "+8% All Weapon Damage per level",
        "max_level": 5,
        "base_cost": 250,
        "cost_multiplier": 2.2,
        "stat_key": "damage",
        "bonus_per_level": 0.08
    },
    "magnet": {
        "name": "Graviton Scrap Harvester",
        "desc": "+35px Magnet Pickup Radius per level",
        "max_level": 5,
        "base_cost": 100,
        "cost_multiplier": 1.6,
        "stat_key": "magnet",
        "bonus_per_level": 35.0
    },
    "armor": {
        "name": "Heavy Reactive Plating",
        "desc": "+1 Flat Damage Reduction per level",
        "max_level": 3,
        "base_cost": 300,
        "cost_multiplier": 2.5,
        "stat_key": "armor",
        "bonus_per_level": 1.0
    },
    "greed": {
        "name": "Nano-Coin Scavenger Protocol",
        "desc": "+15% Extra Coins Dropped per level",
        "max_level": 5,
        "base_cost": 180,
        "cost_multiplier": 1.9,
        "stat_key": "greed",
        "bonus_per_level": 0.15
    }
}


class SaveManager:
    """Manajer penyimpanan persisten lokal berbasis JSON dengan auto-refresh quest."""

    def __init__(self):
        self.data = self._get_default_data()
        self.load()
        self._check_quest_resets()

    def _get_default_data(self) -> dict:
        return {
            "coins": 250,  # Modal awal bonus kadet
            "high_score": 0,
            "total_kills": 0,
            "total_elites_killed": 0,
            "total_playtime_sec": 0.0,
            "selected_map": "neo_veridia",
            "unlocked_maps": ["neo_veridia", "magma_core", "void_wasteland"],
            "upgrades": {k: 0 for k in UPGRADE_DEFINITIONS},
            "owned_skins": ["default"],
            "equipped_skin": "default",
            "auto_upgrade_enabled": False,
            "last_daily_date": str(date.today()),
            "last_weekly_date": str(date.today()),
            "daily_quests": self._generate_daily_quests(),
            "weekly_quests": self._generate_weekly_quests()
        }

    def _generate_daily_quests(self) -> list:
        return [
            {
                "id": "daily_slay_150",
                "title": "Purge Protocol",
                "desc": "Hancurkan 150 Musuh dalam pertempuran apa pun",
                "type": "kills",
                "target": 150,
                "progress": 0,
                "reward": 200,
                "claimed": False
            },
            {
                "id": "daily_survive_5min",
                "title": "Endurance Test",
                "desc": "Bertahan hidup setidaknya 5:00 menit dalam 1 sesi",
                "type": "survive_time",
                "target": 300,  # detik
                "progress": 0,
                "reward": 250,
                "claimed": False
            },
            {
                "id": "daily_coins_100",
                "title": "Resource Extraction",
                "desc": "Kumpulkan 100 Nano-Coins di medan tempur",
                "type": "coins",
                "target": 100,
                "progress": 0,
                "reward": 180,
                "claimed": False
            }
        ]

    def _generate_weekly_quests(self) -> list:
        return [
            {
                "id": "weekly_slay_10_elites",
                "title": "Titan Hunter",
                "desc": "Kalahkan 10 Musuh Elite / Titan di arena mana pun",
                "type": "elite_kills",
                "target": 10,
                "progress": 0,
                "reward": 1200,
                "claimed": False
            },
            {
                "id": "weekly_reach_lvl25",
                "title": "Overclock Master",
                "desc": "Capai Level 25 atau lebih dalam sebuah sesi permainan",
                "type": "level",
                "target": 25,
                "progress": 0,
                "reward": 1000,
                "claimed": False
            },
            {
                "id": "weekly_total_playtime",
                "title": "Sector Hegemony",
                "desc": "Bertahan hidup total akumulasi 25 menit di semua arena",
                "type": "total_time",
                "target": 1500,  # 25 menit dalam detik
                "progress": 0,
                "reward": 1500,
                "claimed": False
            }
        ]

    def _check_quest_resets(self):
        """Mengecek apakah hari atau minggu sudah berganti untuk mereset quest."""
        today_str = str(date.today())
        # Cek harian
        if self.data.get("last_daily_date") != today_str:
            self.data["last_daily_date"] = today_str
            self.data["daily_quests"] = self._generate_daily_quests()
            self.save()

        # Cek mingguan (reset setiap 7 hari kalender)
        try:
            last_w = datetime.strptime(self.data.get("last_weekly_date", today_str), "%Y-%m-%d").date()
            if (date.today() - last_w).days >= 7:
                self.data["last_weekly_date"] = today_str
                self.data["weekly_quests"] = self._generate_weekly_quests()
                self.save()
        except Exception:
            self.data["last_weekly_date"] = today_str
            self.data["weekly_quests"] = self._generate_weekly_quests()
            self.save()

    def load(self):
        """Memuat data dari file JSON lokal."""
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    # Merge dengan default jika ada key baru
                    for k, v in self.data.items():
                        if k not in loaded:
                            loaded[k] = v
                    for k in UPGRADE_DEFINITIONS:
                        if k not in loaded["upgrades"]:
                            loaded["upgrades"][k] = 0
                    if "owned_skins" not in loaded or not loaded["owned_skins"]:
                        loaded["owned_skins"] = ["default"]
                    if "equipped_skin" not in loaded:
                        loaded["equipped_skin"] = "default"
                    if "auto_upgrade_enabled" not in loaded:
                        loaded["auto_upgrade_enabled"] = False
                    self.data = loaded
            except Exception as e:
                print(f"[SaveManager] Warning: Gagal membaca {SAVE_FILE}, membuat baru: {e}")
                self.save()
        else:
            self.save()

    def save(self):
        """Menyimpan data terkini ke file JSON lokal."""
        try:
            with open(SAVE_FILE, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=4)
        except Exception as e:
            print(f"[SaveManager] Error saat menyimpan data: {e}")

    def get(self, key: str, default=None):
        """Mengambil nilai konfigurasi atau statistik dari data."""
        return self.data.get(key, default)

    def set(self, key: str, value, auto_save: bool = True):
        """Menyimpan nilai konfigurasi dan secara opsional langsung menulis ke file JSON."""
        self.data[key] = value
        if auto_save:
            self.save()

    # --- Manajemen Koin ---
    @property
    def coins(self) -> int:
        return self.data.get("coins", 0)

    def add_coins(self, amount: int):
        self.data["coins"] = max(0, self.data.get("coins", 0) + int(amount))
        self.save()

    def spend_coins(self, amount: int) -> bool:
        if self.coins >= amount:
            self.data["coins"] -= amount
            self.save()
            return True
        return False

    # --- Manajemen Upgrade Stat ---
    def get_upgrade_level(self, key: str) -> int:
        return self.data.get("upgrades", {}).get(key, 0)

    def get_upgrade_cost(self, key: str) -> int:
        defn = UPGRADE_DEFINITIONS.get(key)
        if not defn:
            return 999999
        cur_lvl = self.get_upgrade_level(key)
        if cur_lvl >= defn["max_level"]:
            return -1  # Maxed
        cost = int(defn["base_cost"] * (defn["cost_multiplier"] ** cur_lvl))
        return cost

    def purchase_upgrade(self, key: str) -> bool:
        cost = self.get_upgrade_cost(key)
        if cost > 0 and self.spend_coins(cost):
            self.data["upgrades"][key] = self.get_upgrade_level(key) + 1
            self.save()
            return True
        return False

    def quick_upgrade_all(self) -> tuple[int, int]:
        """Secara otomatis membeli upgrade stat termurah sampai koin habis."""
        total_spent = 0
        upgrades_bought = 0

        while True:
            cheapest_key = None
            cheapest_cost = 9999999

            for key in UPGRADE_DEFINITIONS:
                cost = self.get_upgrade_cost(key)
                if cost > 0 and cost <= self.coins and cost < cheapest_cost:
                    cheapest_cost = cost
                    cheapest_key = key

            if cheapest_key is not None:
                if self.purchase_upgrade(cheapest_key):
                    total_spent += cheapest_cost
                    upgrades_bought += 1
                else:
                    break
            else:
                break

        return (total_spent, upgrades_bought)

    # --- Manajemen Skin Kosmetik ---
    @property
    def owned_skins(self) -> list[str]:
        return self.data.get("owned_skins", ["default"])

    @property
    def equipped_skin(self) -> str:
        return self.data.get("equipped_skin", "default")

    def is_skin_owned(self, skin_id: str) -> bool:
        return skin_id == "default" or skin_id in self.owned_skins

    def buy_skin(self, skin_id: str) -> bool:
        from src.skins import get_skin
        skin = get_skin(skin_id)
        if not skin or self.is_skin_owned(skin_id):
            return False
        price = skin.get("price", 0)
        if self.spend_coins(price):
            if skin_id not in self.data["owned_skins"]:
                self.data["owned_skins"].append(skin_id)
            self.data["equipped_skin"] = skin_id
            self.save()
            return True
        return False

    def equip_skin(self, skin_id: str) -> bool:
        if self.is_skin_owned(skin_id):
            self.data["equipped_skin"] = skin_id
            self.save()
            return True
        return False

    # --- Update Misi Setelah Sesi Permainan ---
    def record_run_stats(self, kills: int, elites: int, time_survived: float,
                         coins_earned: int, max_level: int, score: int):
        """Memperbarui pencapaian quest dan statistik global setelah pertempuran."""
        self.data["total_kills"] += kills
        self.data["total_elites_killed"] += elites
        self.data["total_playtime_sec"] += time_survived

        if score > self.data.get("high_score", 0):
            self.data["high_score"] = score

        # Update Daily Quests
        for q in self.data["daily_quests"]:
            if q["type"] == "kills":
                q["progress"] = min(q["target"], q["progress"] + kills)
            elif q["type"] == "survive_time":
                q["progress"] = max(q["progress"], int(time_survived))
            elif q["type"] == "coins":
                q["progress"] = min(q["target"], q["progress"] + coins_earned)

        # Update Weekly Quests
        for q in self.data["weekly_quests"]:
            if q["type"] == "elite_kills":
                q["progress"] = min(q["target"], q["progress"] + elites)
            elif q["type"] == "level":
                q["progress"] = max(q["progress"], max_level)
            elif q["type"] == "total_time":
                q["progress"] = min(q["target"], int(self.data["total_playtime_sec"]))

        self.save()

    def claim_quest(self, quest_id: str) -> int:
        """Mengklaim reward koin dari quest yang sudah selesai."""
        for quest_list in [self.data["daily_quests"], self.data["weekly_quests"]]:
            for q in quest_list:
                if q["id"] == quest_id and not q["claimed"] and q["progress"] >= q["target"]:
                    q["claimed"] = True
                    self.add_coins(q["reward"])
                    self.save()
                    return q["reward"]
        return 0


# Singleton global SaveManager
save_service = SaveManager()
