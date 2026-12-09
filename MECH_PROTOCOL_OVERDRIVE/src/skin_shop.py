# -*- coding: utf-8 -*-
"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - SKIN WORKSHOP & CUSTOMIZATION SCREEN
=============================================================================
Antarmuka Toko & Kustomisasi Skin Kosmetik Mech:
1. Pemain dapat melihat preview resolusi tinggi dari setiap skin.
2. Membeli skin baru menggunakan mata uang Nano-Coins yang telah dikumpulkan.
3. Mengganti skin yang aktif (Equip) untuk seluruh mech tempur.
=============================================================================
"""

import math
import pygame
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_CYAN, COLOR_YELLOW, COLOR_RED,
    COLOR_WHITE, COLOR_GRAY, COLOR_PANEL_BG
)
from src.skins import get_all_skins, get_skin
from src.characters import create_character_preview
from src.save_manager import save_service
from src.sound_fx import audio_service


class SkinShopScreen:
    """Layar Toko & Kustomisasi Skin Mech Tempur."""

    def __init__(self):
        self.skins = get_all_skins()
        self.selected_index = 0
        self.preview_mech_id = "vanguard"  # Default preview mech
        self.anim_time = 0.0

        self.font_title = pygame.font.SysFont("Consolas", 34, bold=True)
        self.font_name = pygame.font.SysFont("Consolas", 18, bold=True)
        self.font_tag = pygame.font.SysFont("Consolas", 11, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 13)
        self.font_btn = pygame.font.SysFont("Consolas", 14, bold=True)
        self.font_badge = pygame.font.SysFont("Consolas", 16, bold=True)

        self.btn_back = pygame.Rect(40, 35, 140, 38)

        # Kartu skin di sisi kanan
        self.card_w = 640
        self.card_h = 76
        self.spacing = 10
        self.start_x = SCREEN_WIDTH - self.card_w - 40
        self.start_y = 110

        self.action_btn_rects = {}
        self.card_rects = []
        self._layout_cards()

        self.notification_msg = ""
        self.notification_timer = 0.0

    def _layout_cards(self):
        self.card_rects.clear()
        for i in range(len(self.skins)):
            y = self.start_y + i * (self.card_h + self.spacing)
            self.card_rects.append(pygame.Rect(self.start_x, y, self.card_w, self.card_h))

    def update(self, dt: float):
        self.anim_time += dt
        if self.notification_timer > 0.0:
            self.notification_timer -= dt

    def handle_event(self, event) -> str:
        """
        Menangani input keyboard & klik mouse.
        Mengembalikan 'BACK' jika ingin kembali ke menu.
        """
        if event.type == pygame.KEYDOWN:
            if event.key in [pygame.K_UP, pygame.K_w]:
                self.selected_index = (self.selected_index - 1) % len(self.skins)
                audio_service.play("upgrade_select", volume=0.4)
            elif event.key in [pygame.K_DOWN, pygame.K_s]:
                self.selected_index = (self.selected_index + 1) % len(self.skins)
                audio_service.play("upgrade_select", volume=0.4)
            elif event.key == pygame.K_ESCAPE:
                audio_service.play("upgrade_select", volume=0.4)
                return "BACK"
            elif event.key in [pygame.K_RETURN, pygame.K_SPACE]:
                self._trigger_selected_action()

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            m_pos = event.pos
            if self.btn_back.collidepoint(m_pos):
                audio_service.play("upgrade_select", volume=0.4)
                return "BACK"

            # Cek klik kartu atau tombol aksi
            for i, rect in enumerate(self.card_rects):
                if rect.collidepoint(m_pos):
                    self.selected_index = i
                    audio_service.play("upgrade_select", volume=0.4)
                    break

            for skin_id, btn_r in self.action_btn_rects.items():
                if btn_r.collidepoint(m_pos):
                    self._perform_skin_action(skin_id)
                    break

        return None

    def _trigger_selected_action(self):
        if 0 <= self.selected_index < len(self.skins):
            skin_id = self.skins[self.selected_index]["id"]
            self._perform_skin_action(skin_id)

    def _perform_skin_action(self, skin_id: str):
        is_owned = save_service.is_skin_owned(skin_id)
        equipped = (save_service.equipped_skin == skin_id)

        if equipped:
            return

        if is_owned:
            save_service.equip_skin(skin_id)
            self.notification_msg = f"SKIN '{get_skin(skin_id)['name']}' BERHASIL DIGUNAKAN!"
            self.notification_timer = 2.5
            audio_service.play("upgrade_select", volume=0.9)
        else:
            skin = get_skin(skin_id)
            price = skin.get("price", 0)
            if save_service.buy_skin(skin_id):
                self.notification_msg = f"BERHASIL MEMBELI SKIN '{skin['name']}'! (-{price} C)"
                self.notification_timer = 3.0
                audio_service.play("upgrade_select", volume=1.0)
            else:
                self.notification_msg = "NANO-COINS TIDAK CUKUP UNTUK MEMBELI SKIN INI!"
                self.notification_timer = 2.0
                audio_service.play("empty_click", volume=0.6)

    def draw(self, surface: pygame.Surface):
        surface.fill((8, 12, 20))
        mouse_pos = pygame.mouse.get_pos()

        # 1. Header Title
        t_surf = self.font_title.render("MECH CUSTOMIZATION & SKIN WORKSHOP", True, COLOR_CYAN)
        surface.blit(t_surf, t_surf.get_rect(center=(SCREEN_WIDTH // 2, 50)))

        # 2. Saldo Koin di Header Kanan
        coin_txt = self.font_badge.render(f"NANO-COINS: {save_service.coins:,} C", True, (255, 215, 0))
        surface.blit(coin_txt, (SCREEN_WIDTH - coin_txt.get_width() - 40, 42))

        # 3. Tombol Back
        b_hover = self.btn_back.collidepoint(mouse_pos)
        pygame.draw.rect(surface, (25, 38, 58) if b_hover else (15, 23, 38), self.btn_back, border_radius=6)
        pygame.draw.rect(surface, COLOR_CYAN if b_hover else (45, 65, 95), self.btn_back, 1, border_radius=6)
        txt_b = self.font_btn.render("< MENU [ESC]", True, COLOR_CYAN if b_hover else COLOR_WHITE)
        surface.blit(txt_b, txt_b.get_rect(center=self.btn_back.center))

        # 4. Banner Notifikasi
        if self.notification_msg and self.notification_timer > 0.0:
            col_notif = (16, 185, 129) if "BERHASIL" in self.notification_msg else (255, 160, 40)
            n_txt = self.font_sub.render(self.notification_msg, True, col_notif)
            surface.blit(n_txt, n_txt.get_rect(center=(SCREEN_WIDTH // 2, 85)))

        # 5. Panel Preview Sisi Kiri
        self._draw_preview_panel(surface)

        # 6. Daftar Kartu Skin Sisi Kanan
        self._draw_skin_cards(surface, mouse_pos)

    def _draw_preview_panel(self, surface: pygame.Surface):
        p_rect = pygame.Rect(40, 110, 480, 520)
        pygame.draw.rect(surface, (14, 20, 32), p_rect, border_radius=12)
        pygame.draw.rect(surface, (35, 50, 75), p_rect, 1, border_radius=12)

        cur_skin = self.skins[self.selected_index]
        skin_id = cur_skin["id"]
        is_equipped = (save_service.equipped_skin == skin_id)

        # Header Preview
        prev_title = self.font_name.render("MECH HOLO-PREVIEW", True, COLOR_CYAN)
        surface.blit(prev_title, (p_rect.left + 24, p_rect.top + 20))

        # Lingkaran Platform Panggung Hologram
        cx, cy = p_rect.centerx, p_rect.top + 190
        pulse = 0.5 + 0.5 * math.sin(self.anim_time * 3.0)

        # Lingkaran panggung
        platform_col = cur_skin.get("trail_color", (0, 229, 255))
        pygame.draw.ellipse(surface, (10, 15, 25), (cx - 130, cy + 50, 260, 50))
        pygame.draw.ellipse(surface, (*platform_col[:3], int(60 + 40 * pulse)), (cx - 130, cy + 50, 260, 50), 2)

        # Render Preview Mech dengan Skin Terpilih
        preview_surf = create_character_preview(self.preview_mech_id, size=150, skin_id=skin_id)
        surface.blit(preview_surf, preview_surf.get_rect(center=(cx, cy)))

        # Info Skin Terpilih
        name_txt = self.font_name.render(cur_skin["name"], True, (255, 255, 255))
        surface.blit(name_txt, name_txt.get_rect(center=(cx, p_rect.top + 330)))

        tag_col = cur_skin.get("theme_badge", (120, 150, 185))
        tag_txt = self.font_tag.render(f"[ {cur_skin['tag']} ]", True, tag_col)
        surface.blit(tag_txt, tag_txt.get_rect(center=(cx, p_rect.top + 355)))

        # Deskripsi Lore Skin
        desc_words = cur_skin["desc"].split(" ")
        lines, cur_line = [], ""
        for w in desc_words:
            test = cur_line + (" " if cur_line else "") + w
            if self.font_sub.size(test)[0] < 420:
                cur_line = test
            else:
                lines.append(cur_line)
                cur_line = w
        if cur_line:
            lines.append(cur_line)

        dy = p_rect.top + 385
        for l in lines:
            d_surf = self.font_sub.render(l, True, (160, 180, 205))
            surface.blit(d_surf, d_surf.get_rect(center=(cx, dy)))
            dy += 20

        # Lencana Status
        if is_equipped:
            eq_badge = pygame.Rect(cx - 110, p_rect.bottom - 55, 220, 36)
            pygame.draw.rect(surface, (16, 185, 129), eq_badge, border_radius=6)
            eq_txt = self.font_btn.render("AKTIF DIGUNAKAN", True, (10, 25, 20))
            surface.blit(eq_txt, eq_txt.get_rect(center=eq_badge.center))

    def _draw_skin_cards(self, surface: pygame.Surface, mouse_pos):
        self.action_btn_rects.clear()

        for i, skin in enumerate(self.skins):
            rect = self.card_rects[i]
            is_selected = (i == self.selected_index)
            is_hovered = rect.collidepoint(mouse_pos)
            skin_id = skin["id"]
            is_owned = save_service.is_skin_owned(skin_id)
            is_equipped = (save_service.equipped_skin == skin_id)

            # Latar Kartu
            bg_col = (20, 30, 48) if is_selected else ((16, 24, 38) if is_hovered else (12, 18, 28))
            border_col = COLOR_CYAN if is_selected else ((45, 65, 95) if is_hovered else (25, 38, 55))
            pygame.draw.rect(surface, bg_col, rect, border_radius=8)
            pygame.draw.rect(surface, border_col, rect, 2 if is_selected else 1, border_radius=8)

            # Titik Palet Warna Skin
            colors = skin.get("colors")
            cx_dot = rect.left + 28
            cy_dot = rect.centery
            if colors:
                pygame.draw.circle(surface, colors["primary"], (cx_dot, cy_dot), 11)
                pygame.draw.circle(surface, colors["accent"], (cx_dot + 22, cy_dot), 8)
                pygame.draw.circle(surface, colors["hull"], (cx_dot + 40, cy_dot), 6)
            else:
                # Default cyan
                pygame.draw.circle(surface, (0, 229, 255), (cx_dot, cy_dot), 11)
                pygame.draw.circle(surface, (100, 116, 139), (cx_dot + 22, cy_dot), 8)
                pygame.draw.circle(surface, (30, 41, 59), (cx_dot + 40, cy_dot), 6)

            # Nama Skin & Tag
            name_surf = self.font_name.render(skin["name"], True, COLOR_WHITE)
            surface.blit(name_surf, (rect.left + 85, rect.top + 16))

            tag_col = skin.get("theme_badge", (140, 165, 195))
            price_txt = "GRATIS" if skin["price"] == 0 else f"{skin['price']} C"
            sub_info = f"{skin['tag']}   |   HARGA: {price_txt}"
            sub_surf = self.font_sub.render(sub_info, True, tag_col)
            surface.blit(sub_surf, (rect.left + 85, rect.top + 42))

            # Tombol Aksi di Kanan Kartu
            btn_w, btn_h = 160, 42
            btn_r = pygame.Rect(rect.right - btn_w - 18, rect.centery - btn_h // 2, btn_w, btn_h)
            self.action_btn_rects[skin_id] = btn_r
            b_hover = btn_r.collidepoint(mouse_pos)

            if is_equipped:
                pygame.draw.rect(surface, (16, 185, 129), btn_r, border_radius=6)
                t_act = self.font_btn.render("EQUIPPED", True, (10, 25, 20))
            elif is_owned:
                pygame.draw.rect(surface, COLOR_CYAN if b_hover else (18, 50, 70), btn_r, border_radius=6)
                pygame.draw.rect(surface, COLOR_CYAN, btn_r, 1, border_radius=6)
                t_act = self.font_btn.render("EQUIP", True, (10, 20, 30) if b_hover else COLOR_WHITE)
            else:
                can_afford = (save_service.coins >= skin["price"])
                if can_afford:
                    pygame.draw.rect(surface, (245, 158, 11) if b_hover else (55, 38, 18), btn_r, border_radius=6)
                    pygame.draw.rect(surface, (245, 158, 11), btn_r, 1, border_radius=6)
                    t_act = self.font_btn.render(f"BELI [{skin['price']} C]", True, (25, 15, 5) if b_hover else (255, 235, 180))
                else:
                    pygame.draw.rect(surface, (24, 30, 40), btn_r, border_radius=6)
                    pygame.draw.rect(surface, (45, 55, 70), btn_r, 1, border_radius=6)
                    t_act = self.font_btn.render(f"{skin['price']} C", True, (120, 135, 150))

            surface.blit(t_act, t_act.get_rect(center=btn_r.center))
