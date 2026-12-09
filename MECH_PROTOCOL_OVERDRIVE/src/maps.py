# -*- coding: utf-8 -*-
"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - SEKTOR & MAP SELECTION SYSTEM
=============================================================================
Mendefinisikan beberapa peta/sektor pertempuran dengan tema visual,
warna medan energi, dan pengubah gameplay (gameplay modifiers) yang unik:
1. Sector 01: Neo-Veridia (Cyber Outpost) - Standar & Seimbang
2. Sector 02: Magma Core (Volcanic Forge) - Panas Tinggi, Musuh +15% Speed
3. Sector 03: Void Wasteland (Cyber Nebula) - Gravitasi Berat, +35% Coin Drop
=============================================================================
"""

import math
import pygame
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_CYAN, COLOR_ORANGE, COLOR_MAGENTA,
    COLOR_WHITE, COLOR_GRAY, COLOR_PANEL_BG, COLOR_PANEL_BORDER, COLOR_PANEL_INNER
)
from src.sound_fx import audio_service

# Katalog Peta Pertempuran
MAP_CATALOG = {
    "neo_veridia": {
        "id": "neo_veridia",
        "name": "SECTOR 01: NEO-VERIDIA",
        "subtitle": "Cyber-Industrial Outpost",
        "desc": "Pangkalan industri terisolasi di planet koloni. Medan seimbang dan stabil, sangat ideal untuk pengujian persenjataan mech standar.",
        "difficulty": "STANDAR (NORMAL)",
        "theme_color": (0, 229, 255),
        "barrier_color": (0, 229, 255),
        "tile_tint": (15, 23, 42),
        "tile_alt": (22, 33, 56),
        "modifiers": {
            "enemy_speed_mult": 1.0,
            "enemy_hp_mult": 1.0,
            "coin_drop_mult": 1.0,
            "exp_mult": 1.0,
            "description": "Tanpa modifier ekstrim (Kondisi Ideal)."
        }
    },
    "magma_core": {
        "id": "magma_core",
        "name": "SECTOR 02: MAGMA CORE",
        "subtitle": "Volcanic Forge & Reactor",
        "desc": "Kawah reaktor geotermal aktif dengan radiasi panas membara. Suhu ekstrem memacu metabolisme drone musuh sehingga bergerak jauh lebih agresif!",
        "difficulty": "BERBAHAYA (HIGH HEAT)",
        "theme_color": (255, 110, 20),
        "barrier_color": (255, 87, 34),
        "tile_tint": (35, 15, 10),
        "tile_alt": (55, 22, 12),
        "modifiers": {
            "enemy_speed_mult": 1.18,
            "enemy_hp_mult": 0.92,
            "coin_drop_mult": 1.15,
            "exp_mult": 1.25,
            "description": "Musuh +18% Kecepatan | +25% EXP Drop"
        }
    },
    "void_wasteland": {
        "id": "void_wasteland",
        "name": "SECTOR 03: VOID WASTELAND",
        "subtitle": "Deep Nebula Gravity Anomaly",
        "desc": "Zona anomali gravitasi kristal di tepi nebula. Kristal luar angkasa meningkatkan ketahanan musuh, namun menghasilkan deposit Nano-Coin melimpah!",
        "difficulty": "EKSTREM (APEX THREAT)",
        "theme_color": (217, 70, 239),
        "barrier_color": (168, 85, 247),
        "tile_tint": (28, 12, 45),
        "tile_alt": (42, 18, 68),
        "modifiers": {
            "enemy_speed_mult": 1.05,
            "enemy_hp_mult": 1.30,
            "coin_drop_mult": 1.45,
            "exp_mult": 1.15,
            "description": "Musuh +30% HP | +45% Nano-Coin Drop"
        }
    }
}


class MapSelectScreen:
    """Layar pemilihan peta/sektor pertempuran sebelum memilih mech."""

    def __init__(self):
        self.map_keys = list(MAP_CATALOG.keys())
        self.selected_index = 0
        self.pulse = 0.0

        self.font_title = pygame.font.SysFont("Consolas", 36, bold=True)
        self.font_name = pygame.font.SysFont("Consolas", 22, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 15)
        self.font_desc = pygame.font.SysFont("Consolas", 14)
        self.font_badge = pygame.font.SysFont("Consolas", 13, bold=True)

        # Kartu-kartu peta di layar
        self.card_width = 360
        self.card_height = 430
        self.card_spacing = 30
        self.total_cards_w = len(self.map_keys) * self.card_width + (len(self.map_keys) - 1) * self.card_spacing
        self.start_x = (SCREEN_WIDTH - self.total_cards_w) // 2
        self.cards_y = 150

        # Tombol Deploy & Back
        self.btn_deploy = pygame.Rect(SCREEN_WIDTH // 2 - 170, SCREEN_HEIGHT - 95, 340, 48)
        self.btn_back = pygame.Rect(40, 35, 140, 38)

    def get_selected_map_data(self) -> dict:
        return MAP_CATALOG[self.map_keys[self.selected_index]]

    def handle_event(self, event) -> str:
        """
        Menangani input keyboard & klik mouse.
        Mengembalikan: 'DEPLOY', 'BACK', atau None.
        """
        if event.type == pygame.KEYDOWN:
            if event.key in [pygame.K_LEFT, pygame.K_a]:
                self.selected_index = (self.selected_index - 1) % len(self.map_keys)
                audio_service.play("upgrade_select", volume=0.5)
            elif event.key in [pygame.K_RIGHT, pygame.K_d]:
                self.selected_index = (self.selected_index + 1) % len(self.map_keys)
                audio_service.play("upgrade_select", volume=0.5)
            elif event.key in [pygame.K_RETURN, pygame.K_SPACE]:
                audio_service.play("upgrade_select", volume=0.8)
                return "DEPLOY"
            elif event.key == pygame.K_ESCAPE:
                return "BACK"

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            m_pos = event.pos
            if self.btn_back.collidepoint(m_pos):
                audio_service.play("upgrade_select", volume=0.4)
                return "BACK"
            if self.btn_deploy.collidepoint(m_pos):
                audio_service.play("upgrade_select", volume=0.8)
                return "DEPLOY"

            # Klik pada kartu peta
            for i in range(len(self.map_keys)):
                card_x = self.start_x + i * (self.card_width + self.card_spacing)
                card_rect = pygame.Rect(card_x, self.cards_y, self.card_width, self.card_height)
                if card_rect.collidepoint(m_pos):
                    if self.selected_index == i:
                        return "DEPLOY"
                    self.selected_index = i
                    audio_service.play("upgrade_select", volume=0.5)
                    break

        return None

    def update(self, dt: float):
        self.pulse += dt * 3.5

    def draw(self, surface: pygame.Surface):
        surface.fill((8, 12, 20))
        mouse_pos = pygame.mouse.get_pos()

        # Header Title
        title_surf = self.font_title.render("SELECT COMBAT SECTOR / MAP", True, COLOR_CYAN)
        surface.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH // 2, 70)))
        sub_title = self.font_sub.render("Pilih zona pertempuran sebelum mengonfigurasi Mech Tempur", True, (140, 165, 195))
        surface.blit(sub_title, sub_title.get_rect(center=(SCREEN_WIDTH // 2, 110)))

        # Tombol Kembali
        b_hover = self.btn_back.collidepoint(mouse_pos)
        pygame.draw.rect(surface, (25, 38, 58) if b_hover else (15, 23, 38), self.btn_back, border_radius=6)
        pygame.draw.rect(surface, COLOR_CYAN if b_hover else (45, 65, 95), self.btn_back, 1, border_radius=6)
        txt_b = self.font_sub.render("< MENU [ESC]", True, COLOR_CYAN if b_hover else COLOR_WHITE)
        surface.blit(txt_b, txt_b.get_rect(center=self.btn_back.center))

        # Render 3 Kartu Peta
        for i, key in enumerate(self.map_keys):
            m_data = MAP_CATALOG[key]
            card_x = self.start_x + i * (self.card_width + self.card_spacing)
            card_rect = pygame.Rect(card_x, self.cards_y, self.card_width, self.card_height)
            is_selected = (i == self.selected_index)
            is_hover = card_rect.collidepoint(mouse_pos)

            t_color = m_data["theme_color"]

            # Panel Dasar Kartu
            bg_color = (20, 28, 44) if (is_selected or is_hover) else (14, 20, 32)
            pygame.draw.rect(surface, bg_color, card_rect, border_radius=10)

            # Border Efek Berdenyut saat dipilih
            if is_selected:
                glow_val = int(210 + 45 * math.sin(self.pulse))
                border_color = (min(255, t_color[0]), min(255, t_color[1]), min(255, t_color[2]))
                pygame.draw.rect(surface, border_color, card_rect, 3, border_radius=10)
            else:
                pygame.draw.rect(surface, (40, 55, 78), card_rect, 1, border_radius=10)

            # Preview Grafis Mini Lantai Sektor
            preview_rect = pygame.Rect(card_x + 15, self.cards_y + 15, self.card_width - 30, 140)
            pygame.draw.rect(surface, m_data["tile_tint"], preview_rect, border_radius=6)
            # Motif Grid Mini
            for gx in range(preview_rect.left, preview_rect.right, 32):
                pygame.draw.line(surface, m_data["tile_alt"], (gx, preview_rect.top), (gx, preview_rect.bottom), 1)
            for gy in range(preview_rect.top, preview_rect.bottom, 32):
                pygame.draw.line(surface, m_data["tile_alt"], (preview_rect.left, gy), (preview_rect.right, gy), 1)
            pygame.draw.rect(surface, t_color, preview_rect, 2, border_radius=6)

            # Lencana Tingkat Ancaman / Difficulty
            badge_surf = self.font_badge.render(m_data["difficulty"], True, (10, 15, 25))
            bw, bh = badge_surf.get_width() + 16, badge_surf.get_height() + 6
            badge_rect = pygame.Rect(preview_rect.centerx - bw // 2, preview_rect.bottom - bh - 8, bw, bh)
            pygame.draw.rect(surface, t_color, badge_rect, border_radius=4)
            surface.blit(badge_surf, badge_surf.get_rect(center=badge_rect.center))

            # Nama Sektor
            name_surf = self.font_name.render(m_data["name"], True, t_color if is_selected else COLOR_WHITE)
            surface.blit(name_surf, (card_x + 20, self.cards_y + 170))

            sub_surf = self.font_sub.render(m_data["subtitle"], True, (160, 180, 205))
            surface.blit(sub_surf, (card_x + 20, self.cards_y + 200))

            # Deskripsi (Multi-baris rapi)
            desc_words = m_data["desc"].split(" ")
            line_str = ""
            dy = self.cards_y + 230
            for w in desc_words:
                test_str = line_str + w + " "
                if self.font_desc.size(test_str)[0] > (self.card_width - 40):
                    txt_r = self.font_desc.render(line_str, True, (135, 150, 170))
                    surface.blit(txt_r, (card_x + 20, dy))
                    dy += 18
                    line_str = w + " "
                else:
                    line_str = test_str
            if line_str:
                txt_r = self.font_desc.render(line_str, True, (135, 150, 170))
                surface.blit(txt_r, (card_x + 20, dy))

            # Kotak Modifiers Khusus
            mod_box = pygame.Rect(card_x + 15, self.cards_y + 345, self.card_width - 30, 65)
            pygame.draw.rect(surface, (10, 15, 25), mod_box, border_radius=6)
            pygame.draw.rect(surface, (30, 45, 65), mod_box, 1, border_radius=6)

            m_title = self.font_badge.render("SECTOR MODIFIERS:", True, COLOR_CYAN)
            surface.blit(m_title, (mod_box.left + 10, mod_box.top + 8))

            m_desc = self.font_desc.render(m_data["modifiers"]["description"], True, (255, 215, 0))
            surface.blit(m_desc, (mod_box.left + 10, mod_box.top + 32))

        # Tombol Konfirmasi Sektor
        d_hover = self.btn_deploy.collidepoint(mouse_pos)
        cur_t_color = self.get_selected_map_data()["theme_color"]
        btn_col = cur_t_color if d_hover else (25, 45, 68)
        pygame.draw.rect(surface, btn_col, self.btn_deploy, border_radius=8)
        pygame.draw.rect(surface, cur_t_color, self.btn_deploy, 2, border_radius=8)

        deploy_txt = self.font_name.render("CONFIRM SECTOR [ENTER] >>", True, (10, 15, 25) if d_hover else COLOR_WHITE)
        surface.blit(deploy_txt, deploy_txt.get_rect(center=self.btn_deploy.center))
