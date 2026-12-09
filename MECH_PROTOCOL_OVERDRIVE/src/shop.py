"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - INTER-WAVE SHOP & ARMORY WORKSHOP
=============================================================================
Konsep Desain & Interaksi Pengguna (UI/UX):
1. Inter-Wave Economy (Brotato / Rogue-lite style):
   Setelah bertahan hidup selama 60 detik di arena, pemain memasuki Armory Workshop
   untuk membelanjakan Scrap yang dikumpulkan.
2. Keputusan Taktis (Tactical Investment):
   Pemain memilih antara membeli senjata baru untuk hardpoint kosong, meng-upgrade
   senjata yang sudah ada, atau memperkuat status chassis mech (HP, Shield, Speed, Armor).
3. Reroll Mechanics:
   Pemain dapat mengacak ulang katalog tawaran toko dengan biaya scrap bertahap.
=============================================================================
"""

import random
import pygame
from pygame.math import Vector2
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    COLOR_BG, COLOR_PANEL_BG, COLOR_PANEL_BORDER, COLOR_PANEL_INNER,
    COLOR_CYAN, COLOR_YELLOW, COLOR_GREEN, COLOR_ORANGE, COLOR_RED,
    COLOR_WHITE, COLOR_GRAY, COLOR_DARK_GRAY, COLOR_MAGENTA
)
from src.weapon import (
    create_weapon_by_name, GatlingGun, PlasmaShotgun,
    LaserBeam, MissilePod, TeslaArc
)
from src.sound_fx import audio_service


class ShopItem:
    """Item komoditas yang ditawarkan di etalase toko."""

    def __init__(self, item_type: str, name: str, cost: int, description: str,
                 stat_key: str = None, stat_val: float = 0.0, weapon_name: str = None,
                 color=COLOR_CYAN):
        self.item_type = item_type      # "WEAPON" atau "STAT_UPGRADE" atau "HEAL"
        self.name = name
        self.cost = cost
        self.description = description
        self.stat_key = stat_key
        self.stat_val = stat_val
        self.weapon_name = weapon_name
        self.color = color
        self.is_sold = False
        self.rect = pygame.Rect(0, 0, 0, 0)


class ShopManager:
    """
    Pengelola logika transaksi, katalog item dinamis, dan antarmuka UI Toko antar-wave.
    """

    def __init__(self):
        self.available_items: list[ShopItem] = []
        self.reroll_cost = 20
        self.font_title = pygame.font.SysFont("Consolas", 28, bold=True)
        self.font_header = pygame.font.SysFont("Consolas", 20, bold=True)
        self.font_body = pygame.font.SysFont("Consolas", 14)
        self.font_small = pygame.font.SysFont("Consolas", 12)

        # Tombol interaktif
        self.btn_next_wave = pygame.Rect(SCREEN_WIDTH - 280, SCREEN_HEIGHT - 65, 240, 48)
        self.btn_reroll = pygame.Rect(SCREEN_WIDTH - 530, SCREEN_HEIGHT - 65, 230, 48)
        self.upgrade_buttons = []  # Daftar (rect, slot_index, cost)

        self.notification = ""
        self.notification_timer = 0.0

    def refresh_shop_catalog(self, player):
        """Membuat katalog tawaran toko baru secara acak."""
        self.available_items.clear()
        self.upgrade_buttons.clear()

        # Koleksi kandidat senjata baru
        weapon_candidates = [
            ("Gatling Cannon", 110, "Kanon kinetik laju tembak tinggi.", COLOR_YELLOW),
            ("Plasma Shotgun", 140, "Kelongsong sebar jarak dekat berdaya tolak tinggi.", COLOR_ORANGE),
            ("Plasma Rail-Laser", 180, "Sinar penembus multi-target berkecepatan tinggi.", COLOR_CYAN),
            ("Havoc Missile Pod", 210, "Roket berdaya hancur area (AOE) masif.", COLOR_RED),
            ("Tesla Arc Emitter", 160, "Pelepas tegangan tinggi penyengat musuh.", COLOR_MAGENTA)
        ]

        # Cek apakah pemain masih punya slot hardpoint kosong
        has_empty_slot = any(slot.is_empty for slot in player.hardpoints)

        if has_empty_slot:
            # Ambil 1-2 senjata acak
            sample_w = random.sample(weapon_candidates, k=2)
            for w_name, cost, desc, color in sample_w:
                self.available_items.append(ShopItem(
                    item_type="WEAPON",
                    name=w_name,
                    cost=cost,
                    description=desc,
                    weapon_name=w_name,
                    color=color
                ))

        # Koleksi Upgrade Modul Status Mech
        stat_upgrades = [
            ("Titanium Armor Plate", 90, "+12 Armor (Reduksi kerusakan hull)", "armor", 12.0, COLOR_ORANGE),
            ("Overdrive Thrusters", 85, "+14% Kecepatan manuver Mech", "speed", 45.0, COLOR_CYAN),
            ("Nanite Field Repair", 60, "Memulihkan 40 HP lambung secara instan", "heal", 40.0, COLOR_GREEN),
            ("Expanded Shield Matrix", 100, "+25 Kapasitas Maksimal Perisai", "max_shield", 25.0, COLOR_CYAN),
            ("Magnetic Harvester", 75, "+35% Jangkauan penarik Scrap & +15% Scrap Multiplier", "pickup_radius", 45.0, COLOR_YELLOW),
            ("Hull Reinforcement", 95, "+30 Kapasitas Maksimal Integritas Lambung", "max_hp", 30.0, COLOR_GREEN),
        ]

        sample_stats = random.sample(stat_upgrades, k=2 if has_empty_slot else 4)
        for name, cost, desc, key, val, color in sample_stats:
            self.available_items.append(ShopItem(
                item_type="STAT_UPGRADE",
                name=name,
                cost=cost,
                description=desc,
                stat_key=key,
                stat_val=val,
                color=color
            ))

        # Pre-kalkulasi koordinat rect tiap item katalog agar deteksi klik siap seketika
        panel_rect = pygame.Rect(580, 95, SCREEN_WIDTH - 620, SCREEN_HEIGHT - 180)
        card_h = 78
        start_y = panel_rect.y + 50
        for i, item in enumerate(self.available_items):
            item.rect = pygame.Rect(panel_rect.x + 16, start_y + (i * (card_h + 12)), panel_rect.w - 32, card_h)

        self._recompute_upgrade_buttons(player)

    def _recompute_upgrade_buttons(self, player):
        """Menghitung posisi tombol upgrade untuk senjata yang terpasang."""
        self.upgrade_buttons.clear()
        panel_rect = pygame.Rect(40, 95, 520, SCREEN_HEIGHT - 180)
        card_h = 58
        start_y = panel_rect.y + 50

        for i, slot in enumerate(player.hardpoints):
            if not slot.is_empty and slot.weapon.level < slot.weapon.max_level:
                card_rect = pygame.Rect(panel_rect.x + 16, start_y + (i * (card_h + 8)), panel_rect.w - 32, card_h)
                cost = slot.weapon.get_upgrade_cost()
                btn_upg = pygame.Rect(card_rect.right - 130, card_rect.y + 12, 118, 34)
                self.upgrade_buttons.append((btn_upg, i, cost))

    def handle_click(self, mouse_pos: tuple, player) -> str:
        """
        Memproses klik mouse pada tombol-tombol toko.
        Mengembalikan "NEXT_WAVE" jika pemain menekan tombol Lanjut Wave.
        """
        # 1. Tombol Lanjut ke Wave Berikutnya
        if self.btn_next_wave.collidepoint(mouse_pos):
            return "NEXT_WAVE"

        # 2. Tombol Reroll Toko
        if self.btn_reroll.collidepoint(mouse_pos):
            if player.scrap >= self.reroll_cost:
                player.scrap -= self.reroll_cost
                self.reroll_cost += 10
                self.refresh_shop_catalog(player)
                self.set_notification("Katalog toko diacak ulang!")
                audio_service.play("buy", volume=0.7)
            else:
                self.set_notification("Scrap tidak mencukupi untuk Reroll!", is_error=True)
            return "STAY"

        # 3. Klik Item Katalog Toko
        for item in self.available_items:
            if not item.is_sold and item.rect.collidepoint(mouse_pos):
                if player.scrap >= item.cost:
                    if item.item_type == "WEAPON":
                        # Cek hardpoint kosong
                        if player.equip_weapon(create_weapon_by_name(item.weapon_name)):
                            player.scrap -= item.cost
                            item.is_sold = True
                            self._recompute_upgrade_buttons(player)
                            self.set_notification(f"Berhasil memasang {item.weapon_name}!")
                            audio_service.play("buy", volume=0.9)
                        else:
                            self.set_notification("Seluruh Hardpoint penuh!", is_error=True)
                    elif item.item_type == "STAT_UPGRADE":
                        player.scrap -= item.cost
                        item.is_sold = True
                        self._apply_stat_upgrade(player, item.stat_key, item.stat_val)
                        self.set_notification(f"Modul {item.name} berhasil diintegrasikan!")
                        audio_service.play("buy", volume=0.9)
                else:
                    self.set_notification("Scrap tidak mencukupi!", is_error=True)
                return "STAY"

        # 4. Klik Tombol Upgrade Senjata Terpasang
        for rect, slot_idx, cost in self.upgrade_buttons:
            if rect.collidepoint(mouse_pos):
                slot = player.hardpoints[slot_idx]
                if not slot.is_empty:
                    if player.scrap >= cost:
                        if slot.weapon.upgrade():
                            player.scrap -= cost
                            self._recompute_upgrade_buttons(player)
                            self.set_notification(f"{slot.weapon.name} ditingkatkan ke Lv. {slot.weapon.level}!")
                            audio_service.play("buy", volume=0.9)
                    else:
                        self.set_notification("Scrap tidak mencukupi untuk upgrade!", is_error=True)
                return "STAY"

        return "STAY"

    def _apply_stat_upgrade(self, player, key: str, val: float):
        """Menerapkan bonus peningkatan atribut ke status Mech."""
        if key == "armor":
            player.armor = min(75.0, player.armor + val)
        elif key == "speed":
            player.speed += val
        elif key == "heal":
            player.heal(val)
        elif key == "max_shield":
            player.max_shield += val
            player.shield += val
        elif key == "pickup_radius":
            player.pickup_radius += val
            player.scrap_multiplier += 0.15
        elif key == "max_hp":
            player.max_hp += val
            player.hp += val

    def set_notification(self, text: str, is_error: bool = False):
        self.notification = text
        self.notification_timer = 2.5

    def update(self, dt: float):
        if self.notification_timer > 0.0:
            self.notification_timer -= dt
            if self.notification_timer <= 0.0:
                self.notification = ""

    def draw(self, surface: pygame.Surface, player, current_wave: int):
        """Merender antarmuka futuristik Toko Sci-Fi."""
        # 1. Background Gelap
        surface.fill(COLOR_BG)

        # Efek grid tipis di latar belakang
        for x in range(0, SCREEN_WIDTH, 40):
            pygame.draw.line(surface, (16, 22, 34), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, 40):
            pygame.draw.line(surface, (16, 22, 34), (0, y), (SCREEN_WIDTH, y))

        # 2. Header Toko
        title_surf = self.font_title.render("ARMORY WORKSHOP & MECH UPGRADE", True, COLOR_CYAN)
        surface.blit(title_surf, (40, 24))

        wave_info = self.font_body.render(f"WAVE {current_wave} SURVIVED | SIAPKAN MECH UNTUK WAVE {current_wave + 1}", True, COLOR_GRAY)
        surface.blit(wave_info, (40, 60))

        # Saldo Scrap Pemain (Glow Hijau)
        scrap_bg = pygame.Rect(SCREEN_WIDTH - 280, 24, 240, 50)
        pygame.draw.rect(surface, (15, 35, 25), scrap_bg, border_radius=6)
        pygame.draw.rect(surface, COLOR_GREEN, scrap_bg, 2, border_radius=6)

        scrap_text = self.font_header.render(f"SCRAP: {player.scrap}", True, COLOR_GREEN)
        surface.blit(scrap_text, (SCREEN_WIDTH - 250, 36))

        # 3. Panel Kiri: Status Slot Hardpoint Pemain
        self._draw_hardpoints_panel(surface, player)

        # 4. Panel Kanan: Etalase Katalog Pembelian
        self._draw_catalog_panel(surface, player)

        # 5. Notifikasi Sistem
        if self.notification:
            notif_surf = self.font_body.render(self.notification, True, COLOR_YELLOW)
            surface.blit(notif_surf, (40, SCREEN_HEIGHT - 65))

        # 6. Tombol Aksi Bawah
        # Tombol Reroll
        pygame.draw.rect(surface, (25, 35, 50), self.btn_reroll, border_radius=6)
        pygame.draw.rect(surface, COLOR_CYAN, self.btn_reroll, 2, border_radius=6)
        reroll_txt = self.font_body.render(f"REROLL TOKO ({self.reroll_cost} SCRAP)", True, COLOR_WHITE)
        surface.blit(reroll_txt, (self.btn_reroll.x + 16, self.btn_reroll.y + 14))

        # Tombol Lanjut ke Wave Berikutnya
        pygame.draw.rect(surface, (0, 160, 80), self.btn_next_wave, border_radius=6)
        pygame.draw.rect(surface, COLOR_GREEN, self.btn_next_wave, 2, border_radius=6)
        next_txt = self.font_header.render("NEXT WAVE >>", True, COLOR_WHITE)
        surface.blit(next_txt, (self.btn_next_wave.x + 45, self.btn_next_wave.y + 12))

    def _draw_hardpoints_panel(self, surface: pygame.Surface, player):
        """Menggambar panel status 6 slot hardpoint dan tombol upgrade senjata terpasang."""
        panel_rect = pygame.Rect(40, 95, 520, SCREEN_HEIGHT - 180)
        pygame.draw.rect(surface, COLOR_PANEL_BG, panel_rect, border_radius=8)
        pygame.draw.rect(surface, (30, 48, 72), panel_rect, 2, border_radius=8)

        lbl = self.font_header.render("SLOT HARDPOINT SENJATA MECH", True, COLOR_WHITE)
        surface.blit(lbl, (panel_rect.x + 18, panel_rect.y + 16))

        self.upgrade_buttons.clear()
        card_h = 58
        start_y = panel_rect.y + 50

        for i, slot in enumerate(player.hardpoints):
            card_rect = pygame.Rect(panel_rect.x + 16, start_y + (i * (card_h + 8)), panel_rect.w - 32, card_h)

            if slot.is_empty:
                # Slot Kosong
                pygame.draw.rect(surface, (18, 26, 38), card_rect, border_radius=6)
                pygame.draw.rect(surface, (40, 55, 75), card_rect, 1, border_radius=6)
                slot_txt = self.font_body.render(f"[{slot.name}] - HARDPOINT KOSONG", True, COLOR_GRAY)
                surface.blit(slot_txt, (card_rect.x + 14, card_rect.y + 20))
            else:
                # Senjata Terpasang
                weapon = slot.weapon
                info = weapon.get_info()

                pygame.draw.rect(surface, COLOR_PANEL_INNER, card_rect, border_radius=6)
                pygame.draw.rect(surface, weapon.bullet_color, card_rect, 1, border_radius=6)

                w_title = self.font_body.render(f"[{slot.name}] {weapon.name} (Lv. {weapon.level}/{weapon.max_level})", True, COLOR_WHITE)
                w_stats = self.font_small.render(f"DMG: {info['damage']} | SPD: {info['fire_rate']}/s | Tembus: {info['pierce']}", True, COLOR_GRAY)

                surface.blit(w_title, (card_rect.x + 12, card_rect.y + 10))
                surface.blit(w_stats, (card_rect.x + 12, card_rect.y + 32))

                # Tombol Upgrade jika belum max level
                if weapon.level < weapon.max_level:
                    cost = weapon.get_upgrade_cost()
                    can_afford = (player.scrap >= cost)
                    btn_upg = pygame.Rect(card_rect.right - 130, card_rect.y + 12, 118, 34)

                    btn_color = (15, 60, 40) if can_afford else (40, 40, 50)
                    border_color = COLOR_GREEN if can_afford else COLOR_GRAY
                    txt_color = COLOR_WHITE if can_afford else COLOR_GRAY

                    pygame.draw.rect(surface, btn_color, btn_upg, border_radius=4)
                    pygame.draw.rect(surface, border_color, btn_upg, 1, border_radius=4)

                    btn_txt = self.font_small.render(f"UPGRADE ({cost})", True, txt_color)
                    surface.blit(btn_txt, (btn_upg.x + 10, btn_upg.y + 9))

                    self.upgrade_buttons.append((btn_upg, i, cost))
                else:
                    max_txt = self.font_small.render("MAX LEVEL", True, COLOR_CYAN)
                    surface.blit(max_txt, (card_rect.right - 100, card_rect.y + 20))

    def _draw_catalog_panel(self, surface: pygame.Surface, player):
        """Menggambar kartu item pembelian di etalase katalog kanan."""
        panel_rect = pygame.Rect(580, 95, SCREEN_WIDTH - 620, SCREEN_HEIGHT - 180)
        pygame.draw.rect(surface, COLOR_PANEL_BG, panel_rect, border_radius=8)
        pygame.draw.rect(surface, (30, 48, 72), panel_rect, 2, border_radius=8)

        lbl = self.font_header.render("ETALASE MODUL & PERSENJATAAN", True, COLOR_WHITE)
        surface.blit(lbl, (panel_rect.x + 18, panel_rect.y + 16))

        card_h = 78
        start_y = panel_rect.y + 50

        for i, item in enumerate(self.available_items):
            item_rect = pygame.Rect(panel_rect.x + 16, start_y + (i * (card_h + 12)), panel_rect.w - 32, card_h)
            item.rect = item_rect

            if item.is_sold:
                pygame.draw.rect(surface, (18, 24, 32), item_rect, border_radius=6)
                sold_txt = self.font_body.render(f"[TERJUAL] {item.name}", True, COLOR_DARK_GRAY)
                surface.blit(sold_txt, (item_rect.x + 16, item_rect.y + 28))
            else:
                can_afford = (player.scrap >= item.cost)
                pygame.draw.rect(surface, COLOR_PANEL_INNER, item_rect, border_radius=6)
                pygame.draw.rect(surface, item.color if can_afford else (45, 55, 75), item_rect, 1, border_radius=6)

                # Judul & Tipe Item
                badge = "[SENJATA]" if item.item_type == "WEAPON" else "[MODUL]"
                name_surf = self.font_body.render(f"{badge} {item.name}", True, item.color)
                desc_surf = self.font_small.render(item.description, True, COLOR_GRAY)

                surface.blit(name_surf, (item_rect.x + 14, item_rect.y + 14))
                surface.blit(desc_surf, (item_rect.x + 14, item_rect.y + 42))

                # Harga Scrap
                cost_color = COLOR_GREEN if can_afford else COLOR_RED
                cost_surf = self.font_header.render(f"{item.cost} SCRAP", True, cost_color)
                surface.blit(cost_surf, (item_rect.right - 140, item_rect.y + 26))
