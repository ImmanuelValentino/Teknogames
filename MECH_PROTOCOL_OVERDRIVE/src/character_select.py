"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - CHARACTER SELECTION SYSTEM (VAMPIRE SURVIVORS UI)
=============================================================================
Antarmuka Pemilihan Karakter:
1. Grid / Slot Carousel di sebelah kiri untuk 5 karakter Mech.
2. Panel Detail di sebelah kanan yang menampilkan preview animasi, visual bar
   status (HP, Shield, Speed, Armor), Kartu Starting Weapon, dan Special Perk.
3. Tombol aksi [DEPLOY TO ARENA] dan [< BACK [ESC]].
4. Navigasi penuh melalui Klik Mouse, Tombol Panah (Atas/Bawah/Kiri/Kanan),
   angka 1-5, dan tombol Enter / Esc.
=============================================================================
"""

import math
import pygame
from pygame.math import Vector2
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    COLOR_BG, COLOR_CYAN, COLOR_ORANGE, COLOR_YELLOW, COLOR_RED,
    COLOR_WHITE, COLOR_GREEN, COLOR_GRAY, COLOR_DARK_GRAY, COLOR_PANEL_BG
)
from src.characters import (
    get_all_characters, get_character_by_id, create_character_preview,
    get_character_sprite
)
from src.sound_fx import audio_service
from src.save_manager import save_service
from src.skins import get_skin


class CharacterSelectScreen:
    """
    Layar pemilihan karakter interaktif sebelum game dimulai.
    """

    def __init__(self):
        self.characters = get_all_characters()
        self.selected_index = 0
        self.hovered_index = -1
        self.anim_time = 0.0

        # Inisialisasi Font Tipografi Modern Sci-Fi
        self.font_title = pygame.font.SysFont("Consolas", 32, bold=True)
        self.font_subtitle = pygame.font.SysFont("Consolas", 15)
        self.font_card_title = pygame.font.SysFont("Consolas", 18, bold=True)
        self.font_card_sub = pygame.font.SysFont("Consolas", 13)
        self.font_card_badge = pygame.font.SysFont("Consolas", 11, bold=True)

        self.font_panel_name = pygame.font.SysFont("Consolas", 28, bold=True)
        self.font_panel_class = pygame.font.SysFont("Consolas", 16, bold=True)
        self.font_panel_desc = pygame.font.SysFont("Consolas", 13)
        self.font_section = pygame.font.SysFont("Consolas", 14, bold=True)
        self.font_stat_val = pygame.font.SysFont("Consolas", 13, bold=True)
        self.font_button = pygame.font.SysFont("Consolas", 16, bold=True)

        # Tombol Aksi Bawah
        self.btn_back = pygame.Rect(40, SCREEN_HEIGHT - 65, 170, 48)
        self.btn_skins = pygame.Rect(225, SCREEN_HEIGHT - 65, 230, 48)
        self.btn_deploy = pygame.Rect(SCREEN_WIDTH - 380, SCREEN_HEIGHT - 65, 340, 48)

        # Kartu Karakter Sisi Kiri
        self.card_rects: list[pygame.Rect] = []
        self._layout_cards()

    def _layout_cards(self):
        """Menghitung posisi geometri 5 kartu karakter di sisi kiri layar."""
        self.card_rects.clear()
        start_x = 40
        start_y = 90
        card_w = 460
        card_h = 98
        spacing = 11

        for i in range(len(self.characters)):
            y = start_y + i * (card_h + spacing)
            self.card_rects.append(pygame.Rect(start_x, y, card_w, card_h))

    @property
    def selected_character(self) -> dict:
        """Mengembalikan data karakter yang saat ini dipilih."""
        return self.characters[self.selected_index]

    def update(self, dt: float):
        """Pembaruan animasi waktu dan deteksi hover kursor mouse."""
        self.anim_time += dt
        mouse_pos = pygame.mouse.get_pos()

        old_hover = self.hovered_index
        self.hovered_index = -1
        for i, rect in enumerate(self.card_rects):
            if rect.collidepoint(mouse_pos):
                self.hovered_index = i
                break

        if self.hovered_index != -1 and self.hovered_index != old_hover:
            audio_service.play("upgrade_select", volume=0.25)

    def handle_event(self, event: pygame.event.Event) -> str:
        """
        Memproses input tombol dan klik mouse.
        Mengembalikan:
        - "DEPLOY": Jika pemain mengonfirmasi pemilihan karakter
        - "BACK": Jika pemain ingin kembali ke Main Menu
        - None: Jika masih memilih karakter
        """
        mouse_pos = getattr(event, "pos", pygame.mouse.get_pos())

        if event.type == pygame.KEYDOWN:
            # 1. Navigasi Panah Atas / Bawah / Kiri / Kanan
            if event.key in [pygame.K_UP, pygame.K_w, pygame.K_LEFT, pygame.K_a]:
                self.selected_index = (self.selected_index - 1) % len(self.characters)
                audio_service.play("upgrade_select", volume=0.45)
            elif event.key in [pygame.K_DOWN, pygame.K_s, pygame.K_RIGHT, pygame.K_d]:
                self.selected_index = (self.selected_index + 1) % len(self.characters)
                audio_service.play("upgrade_select", volume=0.45)

            # 2. Tombol Angka Langsung [1] - [5]
            elif event.key in [pygame.K_1, pygame.K_KP1]:
                self.selected_index = 0
                audio_service.play("upgrade_select", volume=0.45)
            elif event.key in [pygame.K_2, pygame.K_KP2]:
                self.selected_index = 1
                audio_service.play("upgrade_select", volume=0.45)
            elif event.key in [pygame.K_3, pygame.K_KP3]:
                self.selected_index = 2
                audio_service.play("upgrade_select", volume=0.45)
            elif event.key in [pygame.K_4, pygame.K_KP4]:
                self.selected_index = 3
                audio_service.play("upgrade_select", volume=0.45)
            elif event.key in [pygame.K_5, pygame.K_KP5]:
                self.selected_index = 4
                audio_service.play("upgrade_select", volume=0.45)

            # 3. Konfirmasi Deploy [ENTER] / [SPACE]
            elif event.key in [pygame.K_RETURN, pygame.K_SPACE]:
                audio_service.play("pickup_scrap", volume=0.9)
                return "DEPLOY"

            # 4. Buka Toko Skin [S]
            elif event.key == pygame.K_s:
                audio_service.play("upgrade_select", volume=0.5)
                return "SKINS"

            # 5. Kembali [ESC]
            elif event.key == pygame.K_ESCAPE:
                audio_service.play("upgrade_select", volume=0.3)
                return "BACK"

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            # Cek klik kartu karakter
            for i, rect in enumerate(self.card_rects):
                if rect.collidepoint(mouse_pos):
                    if self.selected_index == i:
                        # Double click / klik lagi langsung deploy!
                        audio_service.play("pickup_scrap", volume=0.9)
                        return "DEPLOY"
                    else:
                        self.selected_index = i
                        audio_service.play("upgrade_select", volume=0.5)
                        return None

            # Cek tombol Deploy
            if self.btn_deploy.collidepoint(mouse_pos):
                audio_service.play("pickup_scrap", volume=0.9)
                return "DEPLOY"

            # Cek tombol Skins
            if self.btn_skins.collidepoint(mouse_pos):
                audio_service.play("upgrade_select", volume=0.5)
                return "SKINS"

            # Cek tombol Back
            if self.btn_back.collidepoint(mouse_pos):
                audio_service.play("upgrade_select", volume=0.3)
                return "BACK"

        return None

    def draw(self, surface: pygame.Surface):
        """Merender antarmuka Character Select Screen secara menyeluruh."""
        # 1. Latar Belakang & Pola Hexagonal / Grid Cybernetic
        surface.fill(COLOR_BG)
        self._draw_background_decorations(surface)

        # 2. Header Atas
        self._draw_header(surface)

        # 3. Kartu Karakter Sisi Kiri
        self._draw_character_cards(surface)

        # 4. Panel Detail Sisi Kanan
        self._draw_detail_panel(surface)

        # 5. Tombol Aksi Bawah
        self._draw_action_buttons(surface)

    def _draw_background_decorations(self, surface: pygame.Surface):
        """Menggambar garis grid halus di latar belakang."""
        grid_size = 64
        for x in range(0, SCREEN_WIDTH, grid_size):
            pygame.draw.line(surface, (15, 23, 38), (x, 0), (x, SCREEN_HEIGHT), 1)
        for y in range(0, SCREEN_HEIGHT, grid_size):
            pygame.draw.line(surface, (15, 23, 38), (0, y), (SCREEN_WIDTH, y), 1)

    def _draw_header(self, surface: pygame.Surface):
        """Header atas layar pemilihan karakter."""
        # Judul Utama
        title = self.font_title.render("MECH SELECTION PROTOCOL", True, COLOR_CYAN)
        surface.blit(title, (40, 20))

        # Tag Bay Hangar
        bay_tag = self.font_card_badge.render("[ HANGAR BAY: 05 FRAMES ACTIVE ]", True, COLOR_YELLOW)
        surface.blit(bay_tag, (40 + title.get_width() + 20, 32))

        # Subtitle
        sub = self.font_subtitle.render("Pilih unit tempur mech dan konfigurasi senjata awal sebelum deploy ke arena pertempuran.", True, (160, 185, 215))
        surface.blit(sub, (40, 56))

        # Garis horizontal bergradasi pembatas
        pygame.draw.line(surface, (0, 229, 255, 180), (40, 78), (SCREEN_WIDTH - 40, 78), 2)

    def _draw_character_cards(self, surface: pygame.Surface):
        """Menggambar 5 kartu slot karakter di sebelah kiri."""
        mouse_pos = pygame.mouse.get_pos()

        for i, char in enumerate(self.characters):
            rect = self.card_rects[i]
            is_selected = (i == self.selected_index)
            is_hover = (i == self.hovered_index)

            colors = char["colors"]
            primary = colors["primary"]

            # Offset animasi hover ke kanan sedikit
            draw_x = rect.x + (6 if (is_hover or is_selected) else 0)
            draw_rect = pygame.Rect(draw_x, rect.y, rect.width, rect.height)

            # Latar Belakang Kartu
            if is_selected:
                card_bg = (20, 32, 54)
                border_color = primary
                border_width = 2
            elif is_hover:
                card_bg = (18, 26, 42)
                border_color = (120, 150, 185)
                border_width = 1
            else:
                card_bg = (13, 19, 32)
                border_color = (40, 55, 78)
                border_width = 1

            pygame.draw.rect(surface, card_bg, draw_rect, border_radius=6)
            pygame.draw.rect(surface, border_color, draw_rect, border_width, border_radius=6)

            # Indikator strip warna samping kiri
            strip_rect = pygame.Rect(draw_rect.x, draw_rect.y, 6, draw_rect.height)
            pygame.draw.rect(surface, primary if is_selected else (primary[0]//2, primary[1]//2, primary[2]//2), strip_rect, border_top_left_radius=6, border_bottom_left_radius=6)

            # Icon Thumbnail Mech di Kotak Khusus
            thumb_box = pygame.Rect(draw_rect.x + 14, draw_rect.y + 12, 74, 74)
            pygame.draw.rect(surface, (10, 15, 26), thumb_box, border_radius=4)
            pygame.draw.rect(surface, primary if is_selected else (50, 70, 95), thumb_box, 1, border_radius=4)

            # Gambar sprite mech di dalam thumb box
            sprite = get_character_sprite(char["id"])
            if sprite:
                spr_rect = sprite.get_rect(center=thumb_box.center)
                surface.blit(sprite, spr_rect)

            # Teks Nama Karakter & Kelas
            tx = draw_rect.x + 100
            name_color = primary if is_selected else COLOR_WHITE
            name_surf = self.font_card_title.render(f"{i+1}. {char['name']}", True, name_color)
            surface.blit(name_surf, (tx, draw_rect.y + 14))

            class_surf = self.font_card_sub.render(char["class_name"], True, (150, 175, 205))
            surface.blit(class_surf, (tx, draw_rect.y + 38))

            # Badge Senjata Awal
            w_badge = f"Weapon: {char['starting_weapon_name']}"
            w_surf = self.font_card_badge.render(w_badge, True, primary if is_selected else COLOR_GRAY)
            w_rect = pygame.Rect(tx, draw_rect.y + 62, w_surf.get_width() + 10, 20)
            pygame.draw.rect(surface, (10, 16, 28), w_rect, border_radius=3)
            pygame.draw.rect(surface, primary if is_selected else (45, 60, 85), w_rect, 1, border_radius=3)
            surface.blit(w_surf, (tx + 5, draw_rect.y + 65))

            # Status Indikator di Sudut Kanan Kartu
            if is_selected:
                ready_txt = self.font_card_badge.render("[ SELECTED ]", True, primary)
                surface.blit(ready_txt, (draw_rect.right - ready_txt.get_width() - 14, draw_rect.y + 16))

    def _draw_detail_panel(self, surface: pygame.Surface):
        """Menggambar panel detail lengkap untuk karakter yang sedang aktif dipilih."""
        char = self.selected_character
        colors = char["colors"]
        primary = colors["primary"]
        stats = char["base_stats"]

        px = 520
        py = 90
        pw = SCREEN_WIDTH - px - 40
        ph = 535

        panel_rect = pygame.Rect(px, py, pw, ph)

        # Latar Panel Kaca Gelap
        pygame.draw.rect(surface, (14, 20, 34), panel_rect, border_radius=8)
        pygame.draw.rect(surface, (45, 65, 95), panel_rect, 1, border_radius=8)
        # Glow border atas
        pygame.draw.line(surface, primary, (px + 10, py), (px + pw - 10, py), 2)

        # --- A. HEADER DETAIL & HOLOGRAPHIC MECH PREVIEW (y: 105 - 200) ---
        preview_box = pygame.Rect(px + 18, py + 16, 120, 120)
        pygame.draw.rect(surface, (8, 12, 22), preview_box, border_radius=6)
        pygame.draw.rect(surface, primary, preview_box, 1, border_radius=6)

        # Render preview resolusi tinggi dengan rotasi pendar
        preview_surf = create_character_preview(char["id"], size=100)
        if preview_surf:
            p_rect = preview_surf.get_rect(center=preview_box.center)
            surface.blit(preview_surf, p_rect)

        # Lingkaran pendar di preview
        pulse = 0.5 + 0.5 * math.sin(self.anim_time * 4.0)
        ring_r = int(52 + 3 * pulse)
        pygame.draw.circle(surface, (*primary[:3], int(60 * pulse)), preview_box.center, ring_r, 1)

        # Info Teks Header
        info_x = px + 152
        name_txt = self.font_panel_name.render(char["name"], True, primary)
        surface.blit(name_txt, (info_x, py + 16))

        class_txt = self.font_panel_class.render(f"CLASS: {char['class_name'].upper()}", True, COLOR_WHITE)
        surface.blit(class_txt, (info_x, py + 48))

        theme_txt = self.font_card_badge.render(f"VISUAL THEME: {char['theme_name'].upper()}", True, (160, 185, 215))
        surface.blit(theme_txt, (info_x, py + 72))

        # Deskripsi Lore / Overview Karakter
        desc_lines = self._wrap_text(char["description"], self.font_panel_desc, max_width=pw - 170)
        for line_idx, line in enumerate(desc_lines[:3]):
            desc_surf = self.font_panel_desc.render(line, True, (180, 200, 225))
            surface.blit(desc_surf, (info_x, py + 92 + line_idx * 17))

        # Pembatas horizontal
        pygame.draw.line(surface, (35, 50, 75), (px + 18, py + 148), (px + pw - 18, py + 148), 1)

        # --- B. VISUAL STATUS BARS (TELEMETRY) (y: 160 - 290) ---
        stat_y = py + 160
        header_stats = self.font_section.render("// TELEMETRY & BASE STATS", True, COLOR_CYAN)
        surface.blit(header_stats, (px + 18, stat_y))

        stat_specs = [
            ("HULL HP", stats["hp"], 200.0, f"{int(stats['hp'])} HP", COLOR_GREEN),
            ("SHIELD", stats["shield"], 100.0, f"{int(stats['shield'])} SHD", (0, 229, 255)),
            ("SPEED", stats["speed"], 400.0, f"{int(stats['speed'])} SPD", COLOR_YELLOW),
            ("ARMOR", stats["armor"], 4.0, f"{int(stats['armor'])} ARMOR" + (" (-2 Dmg)" if stats["armor"] > 0 else ""), COLOR_ORANGE)
        ]

        bar_start_y = stat_y + 24
        bar_w = pw - 240
        bar_h = 16

        for idx, (label, val, max_val, val_str, bar_color) in enumerate(stat_specs):
            cur_y = bar_start_y + idx * 26

            # Label Stat
            lbl_surf = self.font_card_badge.render(label, True, (170, 190, 215))
            surface.blit(lbl_surf, (px + 22, cur_y + 1))

            # Bar Background Slot
            bar_slot = pygame.Rect(px + 120, cur_y, bar_w, bar_h)
            pygame.draw.rect(surface, (10, 16, 28), bar_slot, border_radius=3)
            pygame.draw.rect(surface, (40, 55, 80), bar_slot, 1, border_radius=3)

            # Bar Filled
            ratio = max(0.0, min(1.0, val / max_val))
            fill_w = int(bar_w * ratio)
            if fill_w > 0:
                fill_rect = pygame.Rect(px + 120, cur_y, fill_w, bar_h)
                pygame.draw.rect(surface, bar_color, fill_rect, border_radius=3)
                # Garis kilap atas
                pygame.draw.line(surface, (255, 255, 255), (px + 120, cur_y + 1), (px + 120 + fill_w, cur_y + 1), 1)

            # Nilai Numerik
            val_surf = self.font_stat_val.render(val_str, True, COLOR_WHITE)
            surface.blit(val_surf, (bar_slot.right + 14, cur_y))

        # Pembatas horizontal
        pygame.draw.line(surface, (35, 50, 75), (px + 18, py + 280), (px + pw - 18, py + 280), 1)

        # --- C. KARTU SENJATA AWAL (y: 295 - 400) ---
        wpn_y = py + 292
        header_wpn = self.font_section.render("// STARTING WEAPON ARSENAL", True, COLOR_ORANGE)
        surface.blit(header_wpn, (px + 18, wpn_y))

        wpn_box = pygame.Rect(px + 18, wpn_y + 22, pw - 36, 84)
        pygame.draw.rect(surface, (10, 16, 28), wpn_box, border_radius=6)
        pygame.draw.rect(surface, (45, 60, 85), wpn_box, 1, border_radius=6)

        # Icon Tag Kotak Senjata
        icon_box = pygame.Rect(wpn_box.x + 12, wpn_box.y + 12, 60, 60)
        pygame.draw.rect(surface, (18, 25, 42), icon_box, border_radius=4)
        pygame.draw.rect(surface, COLOR_ORANGE, icon_box, 1, border_radius=4)
        tag_txt = self.font_card_badge.render("Lv 1", True, COLOR_YELLOW)
        surface.blit(tag_txt, tag_txt.get_rect(center=(icon_box.centerx, icon_box.centery + 18)))
        # Mini icon symbol
        pygame.draw.circle(surface, COLOR_ORANGE, (icon_box.centerx, icon_box.centery - 6), 10, 2)
        pygame.draw.circle(surface, COLOR_WHITE, (icon_box.centerx, icon_box.centery - 6), 4)

        # Nama Senjata & Deskripsi Tembakan
        wx = icon_box.right + 14
        w_title = self.font_card_title.render(char["starting_weapon_name"], True, COLOR_WHITE)
        surface.blit(w_title, (wx, wpn_box.y + 12))

        w_desc_lines = self._wrap_text(char["weapon_description"], self.font_panel_desc, max_width=pw - 130)
        for l_idx, line in enumerate(w_desc_lines[:2]):
            line_surf = self.font_panel_desc.render(line, True, (180, 205, 230))
            surface.blit(line_surf, (wx, wpn_box.y + 36 + l_idx * 17))

        # Pembatas horizontal
        pygame.draw.line(surface, (35, 50, 75), (px + 18, py + 412), (px + pw - 18, py + 412), 1)

        # --- D. SPECIAL PERK / PASIF MECH (y: 425 - 520) ---
        perk_y = py + 422
        header_perk = self.font_section.render("// FRAME SPECIAL PERK", True, primary)
        surface.blit(header_perk, (px + 18, perk_y))

        perk_box = pygame.Rect(px + 18, perk_y + 22, pw - 36, 80)
        pygame.draw.rect(surface, (12, 18, 32), perk_box, border_radius=6)
        pygame.draw.rect(surface, primary, perk_box, 1, border_radius=6)

        # Nama Perk
        perk_name_txt = self.font_card_title.render(f">> {char['perk_name'].upper()}", True, primary)
        surface.blit(perk_name_txt, (perk_box.x + 14, perk_box.y + 12))

        # Deskripsi Perk
        perk_desc_lines = self._wrap_text(char["perk_description"], self.font_panel_desc, max_width=pw - 60)
        for l_idx, line in enumerate(perk_desc_lines[:2]):
            line_surf = self.font_panel_desc.render(line, True, (215, 230, 255))
            surface.blit(line_surf, (perk_box.x + 14, perk_box.y + 36 + l_idx * 17))

    def _draw_action_buttons(self, surface: pygame.Surface):
        """Menggambar tombol aksi di bagian bawah layar."""
        mouse_pos = pygame.mouse.get_pos()
        char = self.selected_character
        primary = char["colors"]["primary"]

        # 1. Tombol < BACK [ESC]
        hover_back = self.btn_back.collidepoint(mouse_pos)
        back_bg = (35, 20, 25) if hover_back else (18, 24, 36)
        back_border = COLOR_RED if hover_back else (60, 80, 110)
        pygame.draw.rect(surface, back_bg, self.btn_back, border_radius=6)
        pygame.draw.rect(surface, back_border, self.btn_back, 1, border_radius=6)

        txt_back = self.font_button.render("< BACK [ESC]", True, COLOR_RED if hover_back else COLOR_WHITE)
        surface.blit(txt_back, txt_back.get_rect(center=self.btn_back.center))

        # 2. Tombol DEPLOY TO ARENA [ENTER]
        hover_deploy = self.btn_deploy.collidepoint(mouse_pos)
        pulse = 0.5 + 0.5 * math.sin(self.anim_time * 5.0)

        deploy_bg = primary if hover_deploy else (18, 36, 52)
        deploy_border = COLOR_WHITE if hover_deploy else primary

        pygame.draw.rect(surface, deploy_bg, self.btn_deploy, border_radius=6)
        pygame.draw.rect(surface, deploy_border, self.btn_deploy, 2, border_radius=6)

        txt_color = (10, 15, 25) if hover_deploy else COLOR_WHITE
        deploy_label = f"DEPLOY {char['name']} [ENTER]"
        txt_deploy = self.font_button.render(deploy_label, True, txt_color)
        surface.blit(txt_deploy, txt_deploy.get_rect(center=self.btn_deploy.center))

        # Petunjuk Navigasi di Tengah Bawah
        hint = self.font_card_badge.render("Gunakan Tombol Panah [↑ / ↓] atau [1-5] untuk memilih  |  [ENTER] / Klik untuk Deploy", True, (130, 155, 185))
        surface.blit(hint, hint.get_rect(center=(SCREEN_WIDTH // 2 - 20, SCREEN_HEIGHT - 40)))

    def _wrap_text(self, text: str, font: pygame.font.Font, max_width: int) -> list[str]:
        """Helper untuk memecah teks panjang menjadi beberapa baris sesuai lebar piksel."""
        words = text.split(" ")
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            if font.size(test_line)[0] <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word

        if current_line:
            lines.append(current_line)

        return lines
