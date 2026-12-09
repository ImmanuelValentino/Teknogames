# -*- coding: utf-8 -*-
"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - ARMORY (UPGRADES) & QUESTS SCREEN
=============================================================================
1. ArmoryScreen:
   - Toko permanen di Main Menu untuk membelanjakan Nano-Coins.
   - Meng-upgrade 7 stat dasar (Hull HP, Shield, Speed, Damage, Magnet, Armor, Greed).
2. QuestsScreen:
   - Misi Harian (Daily Quests) & Mingguan (Weekly Quests).
   - Menampilkan progres real-time dan tombol CLAIM untuk klaim hadiah koin.
=============================================================================
"""

import math
import pygame
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_CYAN, COLOR_ORANGE, COLOR_YELLOW,
    COLOR_GREEN, COLOR_RED, COLOR_WHITE, COLOR_GRAY, COLOR_PANEL_BG
)
from src.save_manager import save_service, UPGRADE_DEFINITIONS
from src.sound_fx import audio_service


class ArmoryScreen:
    """Layar Bengkel/Armory untuk membeli peningkatan stat permanen dengan Nano-Coins."""

    def __init__(self):
        self.font_title = pygame.font.SysFont("Consolas", 36, bold=True)
        self.font_item = pygame.font.SysFont("Consolas", 18, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 14)
        self.font_cost = pygame.font.SysFont("Consolas", 15, bold=True)

        self.btn_back = pygame.Rect(40, 35, 140, 38)
        self.btn_auto_upgrade = pygame.Rect(SCREEN_WIDTH - 530, 35, 230, 38)
        self.notification_msg = ""
        self.notification_timer = 0.0
        self.upgrade_keys = list(UPGRADE_DEFINITIONS.keys())

        # Area scrollable / daftar 7 upgrade
        self.start_y = 130
        self.row_h = 70
        self.spacing = 10
        self.card_w = 900
        self.card_x = (SCREEN_WIDTH - self.card_w) // 2

        self.btn_buy_rects = {}

    def handle_event(self, event) -> str:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                audio_service.play("upgrade_select", volume=0.4)
                return "BACK"
            elif event.key == pygame.K_a:
                spent, count = save_service.quick_upgrade_all()
                if count > 0:
                    self.notification_msg = f"BERHASIL: +{count} UPGRADE DIBELI! (-{spent:,} C)"
                    self.notification_timer = 3.0
                    audio_service.play("upgrade_select", volume=1.0)
                else:
                    self.notification_msg = "KOIN TIDAK CUKUP ATAU STAT SUDAH MAX!"
                    self.notification_timer = 2.0
                    audio_service.play("empty_click", volume=0.5)

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            m_pos = event.pos
            if self.btn_back.collidepoint(m_pos):
                audio_service.play("upgrade_select", volume=0.4)
                return "BACK"

            if self.btn_auto_upgrade.collidepoint(m_pos):
                spent, count = save_service.quick_upgrade_all()
                if count > 0:
                    self.notification_msg = f"BERHASIL: +{count} UPGRADE DIBELI! (-{spent:,} C)"
                    self.notification_timer = 3.0
                    audio_service.play("upgrade_select", volume=1.0)
                else:
                    self.notification_msg = "KOIN TIDAK CUKUP ATAU STAT SUDAH MAX!"
                    self.notification_timer = 2.0
                    audio_service.play("empty_click", volume=0.5)

            # Cek klik tombol upgrade
            for key, btn_r in self.btn_buy_rects.items():
                if btn_r.collidepoint(m_pos):
                    if save_service.purchase_upgrade(key):
                        audio_service.play("upgrade_select", volume=0.9)
                        self.notification_msg = ""
                    else:
                        audio_service.play("empty_click", volume=0.6)
                    break

        return None

    def draw(self, surface: pygame.Surface):
        surface.fill((8, 12, 20))
        mouse_pos = pygame.mouse.get_pos()

        # Header Title
        t_surf = self.font_title.render("HANGAR ARMORY - BASE STAT UPGRADES", True, COLOR_CYAN)
        surface.blit(t_surf, t_surf.get_rect(center=(SCREEN_WIDTH // 2, 55)))

        # Notifikasi Auto Upgrade
        if self.notification_msg and self.notification_timer > 0.0:
            self.notification_timer -= 0.016
            col_notif = (16, 185, 129) if "BERHASIL" in self.notification_msg else (255, 180, 50)
            n_txt = self.font_sub.render(self.notification_msg, True, col_notif)
            surface.blit(n_txt, n_txt.get_rect(center=(SCREEN_WIDTH // 2, 95)))

        # Saldo Koin di Pojok Kanan Atas
        coin_txt = self.font_item.render(f"NANO-COINS: {save_service.coins:,} C", True, (255, 215, 0))
        surface.blit(coin_txt, (SCREEN_WIDTH - coin_txt.get_width() - 40, 42))

        # Tombol Back
        b_hover = self.btn_back.collidepoint(mouse_pos)
        pygame.draw.rect(surface, (25, 38, 58) if b_hover else (15, 23, 38), self.btn_back, border_radius=6)
        pygame.draw.rect(surface, COLOR_CYAN if b_hover else (45, 65, 95), self.btn_back, 1, border_radius=6)
        txt_b = self.font_sub.render("< MENU [ESC]", True, COLOR_CYAN if b_hover else COLOR_WHITE)
        surface.blit(txt_b, txt_b.get_rect(center=self.btn_back.center))

        # Tombol Auto-Upgrade All
        a_hover = self.btn_auto_upgrade.collidepoint(mouse_pos)
        pygame.draw.rect(surface, (16, 185, 129) if a_hover else (18, 55, 38), self.btn_auto_upgrade, border_radius=6)
        pygame.draw.rect(surface, (52, 211, 153), self.btn_auto_upgrade, 1, border_radius=6)
        txt_a = self.font_sub.render("AUTO-UPGRADE ALL [A]", True, (10, 25, 20) if a_hover else (220, 255, 235))
        surface.blit(txt_a, txt_a.get_rect(center=self.btn_auto_upgrade.center))

        # Render 7 Baris Upgrade
        self.btn_buy_rects.clear()
        for idx, key in enumerate(self.upgrade_keys):
            defn = UPGRADE_DEFINITIONS[key]
            cur_lvl = save_service.get_upgrade_level(key)
            max_lvl = defn["max_level"]
            cost = save_service.get_upgrade_cost(key)
            is_max = (cur_lvl >= max_lvl)
            can_afford = (save_service.coins >= cost) if not is_max else False

            ry = self.start_y + idx * (self.row_h + self.spacing)
            row_rect = pygame.Rect(self.card_x, ry, self.card_w, self.row_h)

            pygame.draw.rect(surface, (15, 22, 34), row_rect, border_radius=8)
            pygame.draw.rect(surface, (32, 46, 68), row_rect, 1, border_radius=8)

            # Nama & Deskripsi
            name_surf = self.font_item.render(defn["name"], True, COLOR_WHITE)
            surface.blit(name_surf, (row_rect.left + 20, row_rect.top + 14))

            desc_surf = self.font_sub.render(defn["desc"], True, (135, 155, 180))
            surface.blit(desc_surf, (row_rect.left + 20, row_rect.top + 40))

            # Level Meter (Kotak Balok)
            meter_x = row_rect.left + 460
            meter_y = row_rect.top + 26
            for lvl_i in range(max_lvl):
                blk_r = pygame.Rect(meter_x + lvl_i * 24, meter_y, 18, 18)
                if lvl_i < cur_lvl:
                    pygame.draw.rect(surface, COLOR_CYAN, blk_r, border_radius=3)
                else:
                    pygame.draw.rect(surface, (25, 35, 50), blk_r, border_radius=3)
                    pygame.draw.rect(surface, (50, 70, 95), blk_r, 1, border_radius=3)

            lvl_txt = self.font_sub.render(f"Lv {cur_lvl}/{max_lvl}", True, (170, 195, 225))
            surface.blit(lvl_txt, (meter_x + max_lvl * 24 + 10, meter_y + 1))

            # Tombol Beli / Upgrade
            btn_w, btn_h = 160, 42
            btn_r = pygame.Rect(row_rect.right - btn_w - 15, row_rect.centery - btn_h // 2, btn_w, btn_h)
            self.btn_buy_rects[key] = btn_r

            btn_hover = btn_r.collidepoint(mouse_pos)

            if is_max:
                pygame.draw.rect(surface, (25, 35, 45), btn_r, border_radius=6)
                pygame.draw.rect(surface, (60, 80, 100), btn_r, 1, border_radius=6)
                t_btn = self.font_cost.render("MAXED", True, (100, 130, 160))
            elif can_afford:
                b_col = COLOR_CYAN if btn_hover else (16, 185, 129)
                pygame.draw.rect(surface, b_col, btn_r, border_radius=6)
                t_btn = self.font_cost.render(f"{cost:,} C", True, (10, 20, 25) if btn_hover else COLOR_WHITE)
            else:
                pygame.draw.rect(surface, (35, 25, 30), btn_r, border_radius=6)
                pygame.draw.rect(surface, (90, 40, 50), btn_r, 1, border_radius=6)
                t_btn = self.font_cost.render(f"{cost:,} C", True, (239, 68, 68))

            surface.blit(t_btn, t_btn.get_rect(center=btn_r.center))


class QuestsScreen:
    """Layar Misi Harian (Daily) & Mingguan (Weekly) dengan klaim hadiah koin."""

    def __init__(self):
        self.font_title = pygame.font.SysFont("Consolas", 36, bold=True)
        self.font_sec = pygame.font.SysFont("Consolas", 22, bold=True)
        self.font_item = pygame.font.SysFont("Consolas", 17, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 14)
        self.font_btn = pygame.font.SysFont("Consolas", 14, bold=True)

        self.btn_back = pygame.Rect(40, 35, 140, 38)
        self.claim_btn_rects = {}

    def handle_event(self, event) -> str:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                audio_service.play("upgrade_select", volume=0.4)
                return "BACK"

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            m_pos = event.pos
            if self.btn_back.collidepoint(m_pos):
                audio_service.play("upgrade_select", volume=0.4)
                return "BACK"

            for q_id, btn_r in self.claim_btn_rects.items():
                if btn_r.collidepoint(m_pos):
                    reward = save_service.claim_quest(q_id)
                    if reward > 0:
                        audio_service.play("upgrade_select", volume=1.0)
                    break

        return None

    def draw(self, surface: pygame.Surface):
        surface.fill((8, 12, 20))
        mouse_pos = pygame.mouse.get_pos()

        # Header Title
        t_surf = self.font_title.render("COMBAT PROTOCOL DIRECTIVES (QUESTS)", True, COLOR_CYAN)
        surface.blit(t_surf, t_surf.get_rect(center=(SCREEN_WIDTH // 2, 60)))

        # Saldo Koin di Pojok Kanan Atas
        coin_txt = self.font_item.render(f"NANO-COINS: {save_service.coins:,}", True, (255, 215, 0))
        surface.blit(coin_txt, (SCREEN_WIDTH - coin_txt.get_width() - 40, 42))

        # Tombol Back
        b_hover = self.btn_back.collidepoint(mouse_pos)
        pygame.draw.rect(surface, (25, 38, 58) if b_hover else (15, 23, 38), self.btn_back, border_radius=6)
        pygame.draw.rect(surface, COLOR_CYAN if b_hover else (45, 65, 95), self.btn_back, 1, border_radius=6)
        txt_b = self.font_sub.render("< MENU [ESC]", True, COLOR_CYAN if b_hover else COLOR_WHITE)
        surface.blit(txt_b, txt_b.get_rect(center=self.btn_back.center))

        self.claim_btn_rects.clear()

        # 1. BAGIAN DAILY QUESTS (Kiri)
        col_w = 560
        x_left = 60
        y_top = 130

        d_sec_title = self.font_sec.render("DAILY DIRECTIVES (24H)", True, (255, 215, 0))
        surface.blit(d_sec_title, (x_left, y_top))

        cur_y = y_top + 40
        for q in save_service.data.get("daily_quests", []):
            self._draw_quest_card(surface, q, x_left, cur_y, col_w, mouse_pos)
            cur_y += 105

        # 2. BAGIAN WEEKLY QUESTS (Kanan)
        x_right = SCREEN_WIDTH - col_w - 60
        w_sec_title = self.font_sec.render("WEEKLY PROTOCOLS (7D)", True, (217, 70, 239))
        surface.blit(w_sec_title, (x_right, y_top))

        cur_y = y_top + 40
        for q in save_service.data.get("weekly_quests", []):
            self._draw_quest_card(surface, q, x_right, cur_y, col_w, mouse_pos)
            cur_y += 105

    def _draw_quest_card(self, surface: pygame.Surface, q: dict, x: int, y: int, w: int, mouse_pos):
        card_h = 92
        card_rect = pygame.Rect(x, y, w, card_h)
        pygame.draw.rect(surface, (15, 22, 34), card_rect, border_radius=8)
        pygame.draw.rect(surface, (32, 46, 68), card_rect, 1, border_radius=8)

        # Judul & Deskripsi Misi
        t_surf = self.font_item.render(q["title"], True, COLOR_WHITE)
        surface.blit(t_surf, (x + 16, y + 12))

        d_surf = self.font_sub.render(q["desc"], True, (135, 155, 180))
        surface.blit(d_surf, (x + 16, y + 36))

        # Progress Bar
        bar_w = 340
        bar_h = 14
        bar_x = x + 16
        bar_y = y + 62

        progress = min(q["progress"], q["target"])
        ratio = progress / float(q["target"]) if q["target"] > 0 else 1.0

        pygame.draw.rect(surface, (10, 15, 25), (bar_x, bar_y, bar_w, bar_h), border_radius=4)
        if ratio > 0:
            fill_w = int(bar_w * ratio)
            bar_color = COLOR_GREEN if ratio >= 1.0 else COLOR_CYAN
            pygame.draw.rect(surface, bar_color, (bar_x, bar_y, fill_w, bar_h), border_radius=4)
        pygame.draw.rect(surface, (45, 65, 90), (bar_x, bar_y, bar_w, bar_h), 1, border_radius=4)

        prog_txt = self.font_sub.render(f"{progress}/{q['target']}", True, (200, 220, 245))
        surface.blit(prog_txt, (bar_x + bar_w + 12, bar_y - 2))

        # Tombol Klaim / Reward
        btn_w, btn_h = 130, 42
        btn_r = pygame.Rect(card_rect.right - btn_w - 16, card_rect.centery - btn_h // 2, btn_w, btn_h)

        if q["claimed"]:
            pygame.draw.rect(surface, (20, 30, 40), btn_r, border_radius=6)
            pygame.draw.rect(surface, (45, 60, 80), btn_r, 1, border_radius=6)
            t_btn = self.font_btn.render("CLAIMED", True, (90, 115, 140))
        elif progress >= q["target"]:
            # Siap diklaim!
            self.claim_btn_rects[q["id"]] = btn_r
            hover = btn_r.collidepoint(mouse_pos)
            b_col = (0, 229, 255) if hover else (16, 185, 129)
            pygame.draw.rect(surface, b_col, btn_r, border_radius=6)
            t_btn = self.font_btn.render(f"CLAIM +{q['reward']}C", True, (10, 20, 25))
        else:
            # Belum selesai
            pygame.draw.rect(surface, (25, 30, 42), btn_r, border_radius=6)
            pygame.draw.rect(surface, (45, 55, 75), btn_r, 1, border_radius=6)
            t_btn = self.font_btn.render(f"+{q['reward']} C", True, (255, 215, 0))

        surface.blit(t_btn, t_btn.get_rect(center=btn_r.center))
