"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - SISTEM LEVEL-UP & 3-CARD MODAL SELECTION
=============================================================================
Konsep Desain & Prinsip OOP:
1. Strategy & Factory Pattern:
   Mengelola katalog kartu upgrade senjata, modul pasif, dan evolusi senjata.
   Menyeleksi 3 opsi acak yang valid sesuai progres level pemain.
2. Interactive Cyberpunk Modal:
   Menampilkan antarmuka 3 kartu pilihan bergaya Vampire Survivors dengan
   animasi hover, preview badge level, icon warna-warni, dan deskripsi efek.
3. Supply Crate Modal:
   Menangani pembukaan peti harta karun emas dari musuh Elite.
=============================================================================
"""

import random
import pygame
from pygame.math import Vector2
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    COLOR_CYAN, COLOR_YELLOW, COLOR_ORANGE, COLOR_MAGENTA,
    COLOR_RED, COLOR_WHITE, COLOR_DARK_GRAY, COLOR_PANEL_BG
)
from src.sound_fx import audio_service
from src.weapon import (
    GatlingGun, PlasmaLauncher, OrbitalBlades, TeslaCoil,
    OverdriveRotary, SupernovaCannon,
    FlakShotgun, HomingMissiles, PlasmaCannon, ArcLightning,
    GravityChakram, SeraphimGlaive, RicochetPrism, QuantumPrismMatrix,
    NanoSwarmAura, CrimsonSingularity, CryoMortar, AbsoluteZeroVortex,
    AegisVortex, ThunderlordMatrix
)

# Definisi 10 Modul Pasif (Terinspirasi penuh dari Vampire Survivors)
PASSIVE_CATALOG = {
    "cooling_unit": {
        "name": "Cooling Unit",
        "category": "PASSIVE",
        "description": "[Empty Tome] Mempercepat fire rate & mengurangi cooldown semua senjata sebesar -12% per level.",
        "synergy_with": "Evo: Gatling Gun -> OVERDRIVE ROTARY",
        "icon_color": COLOR_CYAN,
        "max_level": 5
    },
    "reactor_booster": {
        "name": "Reactor Booster",
        "category": "PASSIVE",
        "description": "[Spinach] Meningkatkan base damage seluruh senjata sebesar +20% per level.",
        "synergy_with": "Evo: Plasma Launcher/Cannon -> SUPERNOVA CANNON",
        "icon_color": COLOR_ORANGE,
        "max_level": 5
    },
    "overclock_duplicator": {
        "name": "Overclock Duplicator",
        "category": "PASSIVE",
        "description": "[Duplicator] Menambah +1 Proyektil / Target ekstra untuk SEMUA senjata yang terpasang!",
        "synergy_with": "Evo: Tesla Coil / Arc -> THUNDERLORD MATRIX",
        "icon_color": (0, 255, 210),
        "max_level": 3
    },
    "sub_zero_capacitor": {
        "name": "Sub-Zero Capacitor",
        "category": "PASSIVE",
        "description": "[Candelabrador + Spellbinder] Memperluas radius AoE +18% & memperpanjang durasi proyektil +20%.",
        "synergy_with": "Evo: Orbital Blades -> AEGIS VORTEX | Prism -> QUANTUM PRISM",
        "icon_color": (244, 114, 182),
        "max_level": 5
    },
    "targeting_matrix": {
        "name": "Targeting Matrix",
        "category": "PASSIVE",
        "description": "[Clover] Meningkatkan Critical Hit Chance +10% & Critical Damage +25% untuk semua serangan.",
        "synergy_with": "Evo: Gravity Chakram -> SERAPHIM GLAIVE",
        "icon_color": (250, 204, 21),
        "max_level": 5
    },
    "nanite_repair_core": {
        "name": "Nanite Repair Core",
        "category": "PASSIVE",
        "description": "[Pummarola] Memulihkan +3.0 Hull HP per detik secara otomatis & menambah +15 Max Shield.",
        "synergy_with": "Evo: Nano Swarm Aura -> CRIMSON SINGULARITY",
        "icon_color": (244, 63, 94),
        "max_level": 5
    },
    "nanite_magnet": {
        "name": "Nanite Magnet",
        "category": "PASSIVE",
        "description": "[Attractorb] Memperluas radius tarikan magnet EXP Gem & Nano-Coin sebesar +35% per level.",
        "synergy_with": "Evo: Cryo Mortar -> ABSOLUTE ZERO VORTEX",
        "icon_color": (160, 100, 240),
        "max_level": 5
    },
    "ballistic_calibrator": {
        "name": "Ballistic Calibrator",
        "category": "PASSIVE",
        "description": "[Bracer] Meningkatkan kecepatan terbang proyektil +20% & menambah +1 Pierce tembusan peluru.",
        "synergy_with": "Sinergi proyektil balistik & bumerang",
        "icon_color": (56, 189, 248),
        "max_level": 5
    },
    "reinforced_chassis": {
        "name": "Reinforced Chassis",
        "category": "PASSIVE",
        "description": "[Armor + Hollow Heart] Menambah +25 Max HP dan +3 Flat Armor reduksi damage kontak.",
        "synergy_with": "Ketahanan tempur garis depan",
        "icon_color": (100, 220, 100),
        "max_level": 5
    },
    "thruster_overcharge": {
        "name": "Thruster Overcharge",
        "category": "PASSIVE",
        "description": "[Wings] Meningkatkan kecepatan lari Mech sebesar +12% dan mempercepat cooldown Overdrive Dash.",
        "synergy_with": "Mobilitas kiting berkecepatan tinggi",
        "icon_color": COLOR_YELLOW,
        "max_level": 5
    }
}

WEAPON_CLASSES = [
    GatlingGun, FlakShotgun, HomingMissiles, PlasmaCannon,
    ArcLightning, OrbitalBlades, TeslaCoil, PlasmaLauncher,
    GravityChakram, RicochetPrism, NanoSwarmAura, CryoMortar
]

EVOLUTION_RECIPES = [
    {
        "id": "overdrive_rotary",
        "name": "OVERDRIVE ROTARY",
        "base_classes": (GatlingGun,),
        "passive_req": "cooling_unit",
        "target_class": OverdriveRotary,
        "icon_color": COLOR_CYAN,
        "description": "Evolusi Gatling Gun! Menembakkan 4 berkas laser tanpa henti 2.5x lebih cepat."
    },
    {
        "id": "supernova_cannon",
        "name": "SUPERNOVA CANNON",
        "base_classes": (PlasmaLauncher, PlasmaCannon),
        "passive_req": "reactor_booster",
        "target_class": SupernovaCannon,
        "icon_color": COLOR_RED,
        "description": "Evolusi Plasma Launcher! Ledakan antimateri dahsyat dengan radiasi membara masif."
    },
    {
        "id": "thunderlord_matrix",
        "name": "THUNDERLORD MATRIX",
        "base_classes": (TeslaCoil, ArcLightning),
        "passive_req": "overclock_duplicator",
        "target_class": ThunderlordMatrix,
        "icon_color": (0, 255, 230),
        "description": "Evolusi Tesla/Arc! Badai petir berantai 8 target dengan kejut elektromagnetik!"
    },
    {
        "id": "aegis_vortex",
        "name": "AEGIS VORTEX",
        "base_classes": (OrbitalBlades,),
        "passive_req": "sub_zero_capacitor",
        "target_class": AegisVortex,
        "icon_color": (255, 45, 110),
        "description": "Evolusi Orbital Blades! 6 Gergaji plasma abadi berkecepatan tinggi (Unholy Vespers)."
    },
    {
        "id": "seraphim_glaive",
        "name": "SERAPHIM GLAIVE",
        "base_classes": (GravityChakram,),
        "passive_req": "targeting_matrix",
        "target_class": SeraphimGlaive,
        "icon_color": (255, 215, 0),
        "description": "Evolusi Gravity Chakram! 3 Glaive bumerang emas raksasa penebas kritikal (Heaven Sword)."
    },
    {
        "id": "quantum_prism_matrix",
        "name": "QUANTUM PRISM MATRIX",
        "base_classes": (RicochetPrism,),
        "passive_req": "sub_zero_capacitor",
        "target_class": QuantumPrismMatrix,
        "icon_color": (0, 255, 255),
        "description": "Evolusi Ricochet Prism! 4 Sinar laser kuantum pantul 8x di seluruh layar (NO FUTURE)."
    },
    {
        "id": "crimson_singularity",
        "name": "CRIMSON SINGULARITY",
        "base_classes": (NanoSwarmAura,),
        "passive_req": "nanite_repair_core",
        "target_class": CrimsonSingularity,
        "icon_color": (244, 63, 94),
        "description": "Evolusi Nano Swarm Aura! Medan gravitasi merah penghisap HP musuh (Soul Eater)."
    },
    {
        "id": "absolute_zero_vortex",
        "name": "ABSOLUTE ZERO VORTEX",
        "base_classes": (CryoMortar,),
        "passive_req": "nanite_magnet",
        "target_class": AbsoluteZeroVortex,
        "icon_color": (0, 245, 255),
        "description": "Evolusi Cryo Mortar! 4 Badai kolam kriogenik raksasa yang merayap ke arah Mech (La Borra)."
    }
]


class LevelUpManager:
    """Mengelola logika dan perenderan modal pemilihan kartu level-up (3-Card)."""

    def __init__(self):
        self.is_active = False
        self.current_options = []
        self.card_rects = []
        self.hovered_index = -1
        self.anim_timer = 0.0

        self.font_title = pygame.font.SysFont("Consolas", 32, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 18)
        self.font_card_title = pygame.font.SysFont("Consolas", 20, bold=True)
        self.font_badge = pygame.font.SysFont("Consolas", 14, bold=True)
        self.font_desc = pygame.font.SysFont("Consolas", 15)

    def trigger_level_up(self, player):
        """Memicu modal level-up dan memilih 3 kartu upgrade acak yang valid."""
        self.is_active = True
        self.anim_timer = 0.0
        self.hovered_index = -1
        self.current_options = self._generate_options(player)
        audio_service.play("level_up", volume=0.9)

    def _generate_options(self, player) -> list[dict]:
        """Mengumpulkan seluruh opsi upgrade yang memenuhi syarat."""
        options = []

        # 1. Cek Evolusi Senjata (Prioritas Tertinggi - 8 Resep Evolusi Vampire Survivors)
        for recipe in EVOLUTION_RECIPES:
            if player.has_weapon(recipe["target_class"]):
                continue
            if player.passive_modules.get(recipe["passive_req"], 0) < 1:
                continue
            matched_base = None
            for b_cls in recipe["base_classes"]:
                w = player.get_weapon_by_type(b_cls)
                if w and not w.is_evolved and w.level >= 5:
                    matched_base = w
                    break
            if matched_base is not None:
                options.append({
                    "type": "EVOLUTION",
                    "id": recipe["id"],
                    "name": recipe["name"],
                    "category": "WEAPON EVOLUTION",
                    "badge": "[EVOLUTION!]",
                    "description": recipe["description"],
                    "icon_color": recipe["icon_color"],
                    "target_class": recipe["target_class"],
                    "base_classes": recipe["base_classes"]
                })

        # 2. Upgrade Senjata yang Sudah Dimiliki (< Lv 5)
        for weapon in player.get_equipped_weapons():
            if not weapon.is_evolved and weapon.level < weapon.max_level:
                next_lvl = weapon.level + 1
                options.append({
                    "type": "WEAPON_UPGRADE",
                    "id": weapon.name,
                    "name": weapon.name,
                    "category": "WEAPON UPGRADE",
                    "badge": f"Lv {weapon.level} -> Lv {next_lvl}",
                    "description": f"Meningkatkan damage dan performa tembakan {weapon.name}.",
                    "icon_color": weapon.bullet_color,
                    "weapon_instance": weapon
                })

        # 3. Senjata Baru (Jika masih ada slot hardpoint kosong)
        equipped_classes = [w.__class__ for w in player.get_equipped_weapons()]
        for w_class in WEAPON_CLASSES:
            if w_class not in equipped_classes:
                temp = w_class()
                options.append({
                    "type": "NEW_WEAPON",
                    "id": temp.name,
                    "name": temp.name,
                    "category": "NEW WEAPON",
                    "badge": "[NEW WEAPON]",
                    "description": temp.description,
                    "icon_color": temp.bullet_color,
                    "target_class": w_class
                })

        # 4. Modul Pasif (Upgrade atau Modul Baru)
        for pass_id, data in PASSIVE_CATALOG.items():
            cur_lvl = player.passive_modules.get(pass_id, 0)
            if cur_lvl < data["max_level"]:
                badge = "[NEW PASSIVE]" if cur_lvl == 0 else f"Lv {cur_lvl} -> Lv {cur_lvl + 1}"
                options.append({
                    "type": "PASSIVE",
                    "id": pass_id,
                    "name": data["name"],
                    "category": "PASSIVE MODULE",
                    "badge": badge,
                    "description": data["description"],
                    "icon_color": data["icon_color"],
                    "passive_id": pass_id,
                    "next_level": cur_lvl + 1
                })

        # Pilih 3 kartu acak tanpa duplikasi ID
        if len(options) <= 3:
            return options

        # Prioritaskan kartu evolusi di urutan terdepan
        evolutions = [opt for opt in options if opt["type"] == "EVOLUTION"]
        non_evolutions = [opt for opt in options if opt["type"] != "EVOLUTION"]
        random.shuffle(non_evolutions)

        selected = evolutions + non_evolutions
        return selected[:3]

    def update(self, dt: float, mouse_pos):
        """Memperbarui animasi hover kartu."""
        if not self.is_active:
            return
        self.anim_timer += dt

        self.hovered_index = -1
        for i, rect in enumerate(self.card_rects):
            if rect.collidepoint(mouse_pos):
                self.hovered_index = i
                break

    def handle_click(self, mouse_pos, player) -> bool:
        """Memproses klik kartu upgrade. Mengembalikan True jika kartu berhasil dipilih."""
        if not self.is_active:
            return False

        for i, rect in enumerate(self.card_rects):
            if rect.collidepoint(mouse_pos) and i < len(self.current_options):
                self._apply_option(self.current_options[i], player)
                self.is_active = False
                return True
        return False

    def handle_key(self, key, player) -> bool:
        """Memilih kartu menggunakan tombol angka [1], [2], [3]."""
        if not self.is_active:
            return False

        idx = -1
        if key in [pygame.K_1, pygame.K_KP1]:
            idx = 0
        elif key in [pygame.K_2, pygame.K_KP2]:
            idx = 1
        elif key in [pygame.K_3, pygame.K_KP3]:
            idx = 2
        elif key in [pygame.K_a, pygame.K_z]:
            return self.auto_select_best_option(player) != ""

        if 0 <= idx < len(self.current_options):
            self._apply_option(self.current_options[idx], player)
            self.is_active = False
            return True
        return False

    def auto_select_best_option(self, player) -> str:
        """Secara otomatis memilih opsi upgrade terbaik dan langsung menerapkannya ke mech."""
        options = self.current_options if self.current_options else self._generate_options(player)
        if not options:
            return ""

        # Prioritas: EVOLUTION > WEAPON_UPGRADE > NEW_WEAPON > PASSIVE
        def score_opt(opt):
            t = opt.get("type", "")
            if t == "EVOLUTION":
                return 0
            if t == "WEAPON_UPGRADE":
                return 1
            if t == "NEW_WEAPON":
                return 2
            return 3

        best = sorted(options, key=score_opt)[0]
        self._apply_option(best, player)
        self.is_active = False
        return best.get("name", "UPGRADE")

    def _apply_option(self, option: dict, player):
        """Menerapkan efek upgrade ke entitas Mech pemain."""
        opt_type = option["type"]

        if opt_type == "EVOLUTION":
            # Gantikan senjata dasar Lv 5 dengan senjata evolusi
            new_weapon = option["target_class"]()
            new_weapon.player = player
            new_weapon.damage_multiplier = player.damage_multiplier
            new_weapon.cooldown_multiplier = player.cooldown_multiplier
            base_classes = option.get("base_classes", ())
            replaced = False
            for slot in player.hardpoints:
                if not slot.is_empty and isinstance(slot.weapon, base_classes):
                    slot.mount(new_weapon)
                    replaced = True
                    break
            if not replaced:
                player.equip_weapon(new_weapon)
            audio_service.play("pickup_scrap", volume=1.0)

        elif opt_type == "WEAPON_UPGRADE":
            option["weapon_instance"].upgrade()
            audio_service.play("pickup_scrap", volume=0.8)

        elif opt_type == "NEW_WEAPON":
            new_weapon = option["target_class"]()
            player.equip_weapon(new_weapon)
            audio_service.play("pickup_scrap", volume=0.8)

        elif opt_type == "PASSIVE":
            player.apply_passive(option["passive_id"], option["next_level"])
            audio_service.play("pickup_scrap", volume=0.8)

    def draw(self, surface: pygame.Surface, mouse_pos):
        """Merender modal 3 kartu interaktif dengan efek visual memukau."""
        if not self.is_active:
            return

        # 1. Overlay semi-transparan gelap di seluruh layar
        dim_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        dim_surf.fill((8, 12, 22, 215))
        surface.blit(dim_surf, (0, 0))

        # 2. Header Banner Pop-up
        title_txt = self.font_title.render("SYSTEM UPGRADE READY", True, COLOR_CYAN)
        title_rect = title_txt.get_rect(center=(SCREEN_WIDTH // 2, 90))
        surface.blit(title_txt, title_rect)

        sub_txt = self.font_sub.render("Pilih kartu [1], [2], [3]   |   Tekan [A] atau [Z] untuk AUTO-UPGRADE", True, (255, 235, 120))
        sub_rect = sub_txt.get_rect(center=(SCREEN_WIDTH // 2, 128))
        surface.blit(sub_txt, sub_rect)

        # 3. Render 3 Kartu Upgrade
        card_w, card_h = 280, 390
        spacing = 35
        total_w = len(self.current_options) * card_w + (len(self.current_options) - 1) * spacing
        start_x = (SCREEN_WIDTH - total_w) // 2
        base_y = 175

        self.card_rects = []

        for i, opt in enumerate(self.current_options):
            is_hovered = (i == self.hovered_index)
            offset_y = -8 if is_hovered else 0
            cx = start_x + i * (card_w + spacing)
            cy = base_y + offset_y

            rect = pygame.Rect(cx, cy, card_w, card_h)
            self.card_rects.append(rect)

            # Warna kartu & tema
            is_evo = (opt["type"] == "EVOLUTION")
            border_color = COLOR_YELLOW if is_evo else (COLOR_CYAN if is_hovered else (50, 70, 100))
            bg_color = (24, 32, 50) if is_hovered else (15, 20, 34)

            # Latar Kartu
            card_surf = pygame.Surface((card_w, card_h), pygame.SRCALPHA)
            pygame.draw.rect(card_surf, bg_color, (0, 0, card_w, card_h), border_radius=10)
            pygame.draw.rect(card_surf, border_color, (0, 0, card_w, card_h), 3 if is_hovered else 2, border_radius=10)

            # Efek pendar jika evolusi
            if is_evo:
                pygame.draw.rect(card_surf, (255, 215, 0, 40), (0, 0, card_w, card_h), border_radius=10)

            # Header Badge Kategori
            badge_bg = (255, 180, 0) if is_evo else (0, 180, 220)
            badge_surf = pygame.Surface((card_w - 24, 28), pygame.SRCALPHA)
            badge_surf.fill((*badge_bg[:3], 45))
            card_surf.blit(badge_surf, (12, 12))

            cat_text = self.font_badge.render(f"[{i + 1}] {opt['category']}", True, badge_bg)
            card_surf.blit(cat_text, (20, 16))

            # Kotak Icon / Simbol Grafis
            icon_box = pygame.Rect(card_w // 2 - 36, 52, 72, 72)
            pygame.draw.rect(card_surf, (25, 35, 55), icon_box, border_radius=8)
            pygame.draw.rect(card_surf, opt["icon_color"], icon_box, 2, border_radius=8)
            # Simbol pendar tengah icon
            pygame.draw.circle(card_surf, opt["icon_color"], (card_w // 2, 88), 18)
            pygame.draw.circle(card_surf, COLOR_WHITE, (card_w // 2, 88), 8)

            # Nama Item
            name_surf = self.font_card_title.render(opt["name"], True, COLOR_WHITE)
            card_surf.blit(name_surf, name_surf.get_rect(center=(card_w // 2, 145)))

            # Level Badge
            lvl_badge_color = COLOR_YELLOW if is_evo else COLOR_CYAN
            lvl_surf = self.font_badge.render(opt["badge"], True, lvl_badge_color)
            card_surf.blit(lvl_surf, lvl_surf.get_rect(center=(card_w // 2, 172)))

            # Garis Pemisah
            pygame.draw.line(card_surf, (40, 55, 80), (20, 195), (card_w - 20, 195), 1)

            # Deskripsi Efek (Multi-line wrap)
            words = opt["description"].split(" ")
            lines = []
            curr = ""
            for w in words:
                test = curr + (" " if curr else "") + w
                if self.font_desc.size(test)[0] < (card_w - 36):
                    curr = test
                else:
                    lines.append(curr)
                    curr = w
            if curr:
                lines.append(curr)

            text_y = 215
            for line in lines:
                l_surf = self.font_desc.render(line, True, (200, 215, 235))
                card_surf.blit(l_surf, (18, text_y))
                text_y += 22

            # Tombol Pilih di Bagian Bawah Kartu
            btn_rect = pygame.Rect(20, card_h - 48, card_w - 40, 34)
            btn_color = (0, 200, 240) if is_hovered else (35, 50, 75)
            btn_txt_color = (10, 20, 35) if is_hovered else COLOR_WHITE
            pygame.draw.rect(card_surf, btn_color, btn_rect, border_radius=6)
            btn_text = self.font_badge.render(f"PILIH UPGRADE [{i + 1}]", True, btn_txt_color)
            card_surf.blit(btn_text, btn_text.get_rect(center=btn_rect.center))

            surface.blit(card_surf, (cx, cy))


class ChestModal:
    """Mengelola modal pembukaan Peti Pasokan Emas (Supply Crate) dari musuh Elite."""

    def __init__(self):
        self.is_active = False
        self.reward = None
        self.anim_timer = 0.0
        self.font_title = pygame.font.SysFont("Consolas", 36, bold=True)
        self.font_name = pygame.font.SysFont("Consolas", 24, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 18)

    def trigger_chest(self, player, level_up_manager: LevelUpManager):
        """Membuka peti dan memberikan upgrade acak berkualitas tinggi seketika."""
        self.is_active = True
        self.anim_timer = 0.0
        options = level_up_manager._generate_options(player)
        if options:
            self.reward = options[0]  # Ambil opsi prioritas teratas (misal: evolusi)
            level_up_manager._apply_option(self.reward, player)
        else:
            self.reward = {"name": "Energy Nanites Overcharge", "description": "+100 HP & +250 Scrap!"}
            player.heal(100.0)
            player.collect_scrap(250)

        audio_service.play("boss_alert", volume=0.8)

    def update(self, dt: float):
        if self.is_active:
            self.anim_timer += dt

    def close(self):
        self.is_active = False

    def draw(self, surface: pygame.Surface):
        if not self.is_active:
            return

        dim_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        dim_surf.fill((8, 12, 22, 225))
        surface.blit(dim_surf, (0, 0))

        cx, cy = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2

        # Kotak modal tengah emas
        modal_rect = pygame.Rect(cx - 240, cy - 160, 480, 320)
        pygame.draw.rect(surface, (20, 26, 42), modal_rect, border_radius=12)
        pygame.draw.rect(surface, (255, 215, 0), modal_rect, 3, border_radius=12)

        # Judul Peti Emas
        t_surf = self.font_title.render("SUPPLY CRATE UNLOCKED!", True, (255, 215, 0))
        surface.blit(t_surf, t_surf.get_rect(center=(cx, cy - 110)))

        # Item Hadiah
        sub_title = self.font_sub.render("UPGRADE DITERIMA OTOMATIS:", True, COLOR_CYAN)
        surface.blit(sub_title, sub_title.get_rect(center=(cx, cy - 50)))

        reward_name = self.reward.get("name", "Special Equipment") if self.reward else "Gold Scrap Bonus"
        n_surf = self.font_name.render(reward_name, True, COLOR_WHITE)
        surface.blit(n_surf, n_surf.get_rect(center=(cx, cy - 10)))

        desc = self.reward.get("description", "+Bonus EXP & Nanite Resources!") if self.reward else ""
        d_surf = self.font_sub.render(desc, True, (180, 200, 225))
        surface.blit(d_surf, d_surf.get_rect(center=(cx, cy + 30)))

        # Petunjuk Lanjut
        hint = self.font_sub.render("Tekan [SPACE], [ENTER], atau Klik Mouse untuk melanjutkan", True, COLOR_YELLOW)
        surface.blit(hint, hint.get_rect(center=(cx, cy + 110)))
