"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - HEADS-UP DISPLAY (HUD) & VAMPIRE SURVIVORS UI
=============================================================================
Fitur & Peningkatan UI:
1. Long Top EXP Bar: Bar gradasi cyan-emas membentang di bagian atas layar
   dengan counter level dan progres EXP numerik.
2. Survival Clock: Format waktu digital MM:SS di bawah EXP Bar.
3. Announcement Banner: Tampilan peringatan kemunculan Elite & Boss.
4. Telemetry Mech: Bar HP, Shield, dan Dash status di sudut kiri.
5. Inventory Mini-HUD: Menampilkan senjata aktif dan modul pasif yang terpasang.
6. Floating Combat Text: Angka damage melayang dengan drop shadow.
=============================================================================
"""

import math
import pygame
from pygame.math import Vector2
from src.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    COLOR_BG, COLOR_CYAN, COLOR_MAGENTA, COLOR_RED, COLOR_ORANGE,
    COLOR_YELLOW, COLOR_GREEN, COLOR_WHITE, COLOR_GRAY, COLOR_DARK_GRAY,
    COLOR_SHIELD, COLOR_PANEL_BG, COLOR_EXP_BAR_BG, COLOR_EXP_BAR_FILL,
    COLOR_EXP_BAR_BORDER
)


class FloatingText:
    """Teks angka damage yang melayang ke atas lalu memudar."""

    def __init__(self, world_pos: Vector2, text: str, color=COLOR_YELLOW, is_crit: bool = False):
        self.world_pos = Vector2(world_pos)
        self.text = text
        self.color = color
        self.is_crit = is_crit
        self.lifetime = 0.75
        self.max_lifetime = 0.75
        self.vel = Vector2(0, -65.0)
        self.is_alive = True

    def update(self, dt: float):
        self.lifetime -= dt
        if self.lifetime <= 0.0:
            self.is_alive = False
            return
        self.world_pos += self.vel * dt
        self.vel.y *= (1.0 - 1.2 * dt)

    def draw(self, surface: pygame.Surface, camera_offset: Vector2, font: pygame.font.Font):
        screen_pos = self.world_pos - camera_offset
        if not (-50 <= screen_pos.x <= SCREEN_WIDTH + 50 and -50 <= screen_pos.y <= SCREEN_HEIGHT + 50):
            return

        alpha_ratio = max(0.0, self.lifetime / self.max_lifetime)
        alpha = int(255 * alpha_ratio)

        # Bayangan hitam drop shadow
        shadow_surf = font.render(self.text, True, (0, 0, 0))
        shadow_surf.set_alpha(alpha)
        shadow_rect = shadow_surf.get_rect(center=(int(screen_pos.x) + 1, int(screen_pos.y) + 1))
        surface.blit(shadow_surf, shadow_rect)

        # Teks utama berwarna
        text_surf = font.render(self.text, True, self.color)
        text_surf.set_alpha(alpha)
        rect = text_surf.get_rect(center=(int(screen_pos.x), int(screen_pos.y)))
        surface.blit(text_surf, rect)


class FloatingTextManager:
    """Mengelola kumpulan teks angka damage mengambang."""

    def __init__(self):
        self.texts: list[FloatingText] = []
        self.font = pygame.font.SysFont("Consolas", 15, bold=True)
        self.font_crit = pygame.font.SysFont("Consolas", 19, bold=True)

    def add_text(self, world_pos: Vector2, val, color=COLOR_YELLOW, is_crit: bool = False):
        if isinstance(val, (int, float)):
            txt = f"-{int(val)}" if not is_crit else f"CRIT -{int(val)}!"
        else:
            txt = str(val)
        self.texts.append(FloatingText(world_pos, txt, color=color, is_crit=is_crit))

    def update(self, dt: float):
        for t in self.texts:
            t.update(dt)
        self.texts = [t for t in self.texts if t.is_alive]

    def draw(self, surface: pygame.Surface, camera_offset: Vector2):
        for t in self.texts:
            f = self.font_crit if t.is_crit else self.font
            t.draw(surface, camera_offset, f)


class HUD:
    """
    Tampilan informasi status pemain bergaya Vampire Survivors:
    - EXP Bar panjang di atas layar
    - Survival Clock (MM:SS)
    - Bar HP, Shield, Dash
    - Daftar Senjata Aktif & Modul Pasif
    """

    def __init__(self):
        self.font_clock = pygame.font.SysFont("Consolas", 28, bold=True)
        self.font_mid = pygame.font.SysFont("Consolas", 16, bold=True)
        self.font_small = pygame.font.SysFont("Consolas", 12, bold=True)
        self.font_alert = pygame.font.SysFont("Consolas", 20, bold=True)

        self.displayed_hp = 100.0
        self.displayed_shield = 50.0
        self.displayed_exp = 0.0

    def draw(self, surface: pygame.Surface, player, survival_manager, game_speed: float = 1.0, auto_upgrade: bool = False):
        dt = 0.016
        self.displayed_hp += (player.hp - self.displayed_hp) * min(1.0, 10.0 * dt)
        self.displayed_shield += (player.shield - self.displayed_shield) * min(1.0, 10.0 * dt)
        self.displayed_exp += (player.current_exp - self.displayed_exp) * min(1.0, 12.0 * dt)

        # 1. EXP Bar Panjang Membentang di Bagian Atas Layar (Vampire Survivors Style)
        self._draw_exp_bar(surface, player)

        # 2. Survival Clock (MM:SS) & Speed Multiplier Badge [TAB] & Auto-Upgrade Badge [Z]
        self._draw_survival_clock(surface, survival_manager, game_speed, auto_upgrade)

        # 3. Bar Status Pemain (HP, Shield, Dash) di Kiri Bawah
        self._draw_player_status(surface, player)

        # 4. Inventory Mini (Senjata & Modul Pasif) di Kiri Atas
        self._draw_inventory_hud(surface, player)

        # 5. Banner Peringatan Kemunculan Elite / Boss
        self._draw_announcements(surface, survival_manager)

        # 6. Counter Nano-Coins Sesi Ini (Pojok Kanan Atas)
        run_coins = getattr(player, "coins", 0)
        c_txt = self.font_mid.render(f"NANO-COINS: {run_coins:,} C", True, (255, 215, 0))
        surface.blit(c_txt, (SCREEN_WIDTH - c_txt.get_width() - 40, 38))

    def _draw_exp_bar(self, surface: pygame.Surface, player):
        """Menggambar EXP Bar panjang di sepanjang tepi atas layar."""
        bx = 40
        by = 8
        bw = SCREEN_WIDTH - 80
        bh = 18

        # Latar Belakang EXP Bar
        bg_rect = pygame.Rect(bx, by, bw, bh)
        pygame.draw.rect(surface, (15, 23, 42, 230), bg_rect, border_radius=4)

        # Fill Bar Gradasi Cyan-Emas
        ratio = max(0.0, min(1.0, self.displayed_exp / max(1, player.exp_to_next)))
        fill_w = int(bw * ratio)
        if fill_w > 0:
            fill_rect = pygame.Rect(bx, by, fill_w, bh)
            pygame.draw.rect(surface, (0, 229, 255), fill_rect, border_radius=4)
            # Kilau garis atas
            pygame.draw.line(surface, (180, 245, 255), (bx, by + 2), (bx + fill_w, by + 2), 1)

        # Bingkai luar
        pygame.draw.rect(surface, (51, 65, 85), bg_rect, 1, border_radius=4)

        # Teks Level & Nilai EXP
        level_str = f"LVL {player.level}   [{int(player.current_exp)} / {player.exp_to_next} EXP]"
        txt = self.font_small.render(level_str, True, (240, 250, 255))
        surface.blit(txt, txt.get_rect(center=(SCREEN_WIDTH // 2, by + bh // 2)))

    def _draw_survival_clock(self, surface: pygame.Surface, survival_manager, game_speed: float = 1.0, auto_upgrade: bool = False):
        """Menggambar timer waktu bertahan digital MM:SS dan lencana status Speed Multiplier & Auto-Upgrade."""
        clock_str = getattr(survival_manager, "formatted_time", "00:00")

        # Kotak Timer Digital
        panel = pygame.Rect(SCREEN_WIDTH // 2 - 70, 32, 140, 36)
        pygame.draw.rect(surface, (15, 23, 42, 210), panel, border_radius=6)
        pygame.draw.rect(surface, (45, 60, 85), panel, 1, border_radius=6)

        txt = self.font_clock.render(clock_str, True, COLOR_WHITE)
        surface.blit(txt, txt.get_rect(center=panel.center))

        # Lencana Status Kecepatan [SPEED: 1x / 2x / 3x (TAB)] di Kanan
        sp_int = int(game_speed)
        sp_text = f"SPEED: {sp_int}x (TAB)"
        badge_rect = pygame.Rect(panel.right + 12, panel.y + 3, 148, 30)

        if sp_int == 1:
            bg_col = (15, 23, 42, 200)
            border_col = (51, 65, 85)
            text_col = (148, 163, 184)
        elif sp_int == 2:
            bg_col = (14, 38, 56, 230)
            border_col = (0, 229, 255)
            text_col = (0, 229, 255)
        else:  # 3x
            bg_col = (48, 16, 24, 235)
            border_col = (255, 68, 68)
            text_col = (255, 215, 50)

        pygame.draw.rect(surface, bg_col, badge_rect, border_radius=5)
        pygame.draw.rect(surface, border_col, badge_rect, 1, border_radius=5)

        badge_txt = self.font_small.render(sp_text, True, text_col)
        surface.blit(badge_txt, badge_txt.get_rect(center=badge_rect.center))

        # Lencana Status Auto-Upgrade [AUTO-UPG: ON/OFF (Z)] di Kiri
        au_rect = pygame.Rect(panel.left - 155, panel.y + 3, 145, 30)
        if auto_upgrade:
            au_bg = (42, 35, 12, 230)
            au_border = (255, 215, 0)
            au_text = "AUTO-UPG: ON (Z)"
            au_col = (255, 235, 120)
        else:
            au_bg = (15, 23, 42, 200)
            au_border = (51, 65, 85)
            au_text = "AUTO-UPG: OFF (Z)"
            au_col = (148, 163, 184)

        pygame.draw.rect(surface, au_bg, au_rect, border_radius=5)
        pygame.draw.rect(surface, au_border, au_rect, 1, border_radius=5)
        au_surf = self.font_small.render(au_text, True, au_col)
        surface.blit(au_surf, au_surf.get_rect(center=au_rect.center))

    def _draw_player_status(self, surface: pygame.Surface, player):
        """Menggambar bar HP & Shield di sudut kiri bawah layar."""
        bx = 30
        by = SCREEN_HEIGHT - 90
        bw = 240
        bh = 16

        # Panel Latar
        panel = pygame.Rect(bx - 10, by - 10, bw + 20, 80)
        pygame.draw.rect(surface, (14, 20, 32, 210), panel, border_radius=6)
        pygame.draw.rect(surface, (35, 50, 75), panel, 1, border_radius=6)

        # Bar HP
        hp_ratio = max(0.0, min(1.0, self.displayed_hp / max(1.0, player.max_hp)))
        pygame.draw.rect(surface, (30, 15, 20), (bx, by, bw, bh), border_radius=3)
        pygame.draw.rect(surface, COLOR_RED, (bx, by, int(bw * hp_ratio), bh), border_radius=3)
        pygame.draw.rect(surface, (70, 30, 40), (bx, by, bw, bh), 1, border_radius=3)
        hp_txt = self.font_small.render(f"HULL HP: {int(player.hp)} / {int(player.max_hp)}", True, COLOR_WHITE)
        surface.blit(hp_txt, (bx + 8, by + 1))

        # Bar Shield
        by_s = by + 22
        shield_ratio = max(0.0, min(1.0, self.displayed_shield / max(1.0, player.max_shield)))
        pygame.draw.rect(surface, (15, 25, 40), (bx, by_s, bw, bh), border_radius=3)
        pygame.draw.rect(surface, COLOR_SHIELD, (bx, by_s, int(bw * shield_ratio), bh), border_radius=3)
        pygame.draw.rect(surface, (30, 60, 90), (bx, by_s, bw, bh), 1, border_radius=3)
        s_txt = self.font_small.render(f"SHIELD: {int(player.shield)} / {int(player.max_shield)}", True, COLOR_WHITE)
        surface.blit(s_txt, (bx + 8, by_s + 1))

        # Dash Status
        by_d = by_s + 20
        dash_ready = (player.dash_cooldown_timer <= 0.0)
        dash_txt = "DASH: READY [SPACE]" if dash_ready else "DASH: RECHARGING..."
        d_surf = self.font_small.render(dash_txt, True, COLOR_CYAN if dash_ready else COLOR_GRAY)
        surface.blit(d_surf, (bx, by_d))

    def _draw_inventory_hud(self, surface: pygame.Surface, player):
        """Menampilkan slot senjata dan modul pasif di pojok kiri atas."""
        weapons = player.get_equipped_weapons()
        passives = player.passive_modules

        start_x = 40
        start_y = 35

        # Senjata Aktif
        w_x = start_x
        for w in weapons:
            w_rect = pygame.Rect(w_x, start_y, 44, 30)
            pygame.draw.rect(surface, (20, 28, 45), w_rect, border_radius=4)
            pygame.draw.rect(surface, COLOR_CYAN, w_rect, 1, border_radius=4)
            # Level badge
            lvl_txt = self.font_small.render(f"L{w.level}", True, COLOR_YELLOW if w.is_evolved else COLOR_WHITE)
            surface.blit(lvl_txt, (w_x + 4, start_y + 8))
            w_x += 48

        # Modul Pasif
        p_y = start_y + 36
        p_x = start_x
        for p_id, lvl in passives.items():
            p_rect = pygame.Rect(p_x, p_y, 44, 24)
            pygame.draw.rect(surface, (18, 24, 38), p_rect, border_radius=4)
            pygame.draw.rect(surface, (100, 130, 180), p_rect, 1, border_radius=4)
            lvl_txt = self.font_small.render(f"P{lvl}", True, (160, 220, 255))
            surface.blit(lvl_txt, (p_x + 6, p_y + 4))
            p_x += 48

    def _draw_announcements(self, surface: pygame.Surface, survival_manager):
        """Menampilkan banner peringatan kemunculan Elite atau Boss."""
        txt = getattr(survival_manager, "announcement_text", "")
        if not txt:
            return

        pulse = 0.5 + 0.5 * math.sin(pygame.time.get_ticks() * 0.008)
        color = (255, int(180 * pulse), 0) if "ELITE" in txt else (255, int(60 * pulse), int(60 * pulse))

        panel = pygame.Rect(SCREEN_WIDTH // 2 - 280, 80, 560, 42)
        pygame.draw.rect(surface, (15, 10, 20, 225), panel, border_radius=6)
        pygame.draw.rect(surface, color, panel, 2, border_radius=6)

        surf_txt = self.font_alert.render(txt, True, color)
        surface.blit(surf_txt, surf_txt.get_rect(center=panel.center))


from src.character_select import CharacterSelectScreen
from src.save_manager import save_service


class MenuScreen:
    """Layar Menu Utama dengan Akses Cepat ke Armory, Quests, Skins & Map Select."""
    def __init__(self):
        self.font_title = pygame.font.SysFont("Consolas", 42, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 18)
        self.font_btn = pygame.font.SysFont("Consolas", 16, bold=True)
        self.font_hint = pygame.font.SysFont("Consolas", 13)
        self.font_badge = pygame.font.SysFont("Consolas", 16, bold=True)

        self.btn_start = pygame.Rect(SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 - 5, 360, 44)
        self.btn_armory = pygame.Rect(SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 + 48, 360, 42)
        self.btn_quests = pygame.Rect(SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 + 98, 360, 42)
        self.btn_skins = pygame.Rect(SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 + 148, 360, 42)

    def update(self, dt: float):
        pass

    def draw(self, surface: pygame.Surface):
        surface.fill(COLOR_BG)
        mouse_pos = pygame.mouse.get_pos()

        # Saldo Koin & High Score di Header
        c_val = save_service.coins
        hi_val = save_service.data.get("high_score", 0)

        hi_txt = self.font_badge.render(f"HIGH SCORE: {hi_val:,}", True, COLOR_CYAN)
        surface.blit(hi_txt, (40, 30))

        coin_txt = self.font_badge.render(f"NANO-COINS: {c_val:,} C", True, (255, 215, 0))
        surface.blit(coin_txt, (SCREEN_WIDTH - coin_txt.get_width() - 40, 30))

        title = self.font_title.render("MECH PROTOCOL: OVERDRIVE", True, COLOR_CYAN)
        surface.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 95)))

        sub = self.font_sub.render("Vampire Survivors Sci-Fi Edition - 15 Minutes Continuous Survival", True, COLOR_WHITE)
        surface.blit(sub, sub.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 45)))

        # 1. Tombol Launch Protocol
        h_start = self.btn_start.collidepoint(mouse_pos)
        col_start = (0, 230, 255) if h_start else (25, 45, 75)
        pygame.draw.rect(surface, col_start, self.btn_start, border_radius=8)
        pygame.draw.rect(surface, COLOR_CYAN, self.btn_start, 2, border_radius=8)
        txt_start = self.font_btn.render("LAUNCH PROTOCOL [ENTER]", True, (10, 20, 30) if h_start else COLOR_WHITE)
        surface.blit(txt_start, txt_start.get_rect(center=self.btn_start.center))

        # 2. Tombol Armory (Upgrades)
        h_arm = self.btn_armory.collidepoint(mouse_pos)
        col_arm = (16, 185, 129) if h_arm else (18, 38, 30)
        pygame.draw.rect(surface, col_arm, self.btn_armory, border_radius=8)
        pygame.draw.rect(surface, (16, 185, 129), self.btn_armory, 2, border_radius=8)
        txt_arm = self.font_btn.render("HANGAR ARMORY (UPGRADES) [U]", True, (10, 25, 20) if h_arm else (210, 250, 230))
        surface.blit(txt_arm, txt_arm.get_rect(center=self.btn_armory.center))

        # 3. Tombol Quests (Daily & Weekly)
        h_qst = self.btn_quests.collidepoint(mouse_pos)
        col_qst = (217, 70, 239) if h_qst else (40, 18, 48)
        pygame.draw.rect(surface, col_qst, self.btn_quests, border_radius=8)
        pygame.draw.rect(surface, (217, 70, 239), self.btn_quests, 2, border_radius=8)
        txt_qst = self.font_btn.render("COMBAT DIRECTIVES (QUESTS) [Q]", True, (25, 10, 30) if h_qst else (250, 215, 255))
        surface.blit(txt_qst, txt_qst.get_rect(center=self.btn_quests.center))

        # 4. Tombol Skins Workshop
        h_skn = self.btn_skins.collidepoint(mouse_pos)
        col_skn = (245, 158, 11) if h_skn else (45, 32, 16)
        pygame.draw.rect(surface, col_skn, self.btn_skins, border_radius=8)
        pygame.draw.rect(surface, (245, 158, 11), self.btn_skins, 2, border_radius=8)
        txt_skn = self.font_btn.render("MECH SKINS & CUSTOMIZATION [S]", True, (25, 15, 5) if h_skn else (255, 235, 180))
        surface.blit(txt_skn, txt_skn.get_rect(center=self.btn_skins.center))

        hint_txt = self.font_hint.render("[F11]: FULLSCREEN  |  [ENTER]: START  |  [U]: ARMORY  |  [Q]: QUESTS  |  [S]: SKINS", True, (130, 160, 195))
        surface.blit(hint_txt, hint_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 38)))


class GameOverScreen:
    """Layar Game Over saat mech hancur."""
    def __init__(self):
        self.font_title = pygame.font.SysFont("Consolas", 44, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 18)
        self.font_score = pygame.font.SysFont("Consolas", 20, bold=True)
        self.btn_retry = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 55, 300, 42)
        self.btn_select_mech = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 105, 300, 42)
        self.btn_menu = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 155, 300, 42)

    def draw(self, surface: pygame.Surface, stats: dict):
        surface.fill((18, 10, 15))
        t = self.font_title.render("MISSION FAILED - MECH DESTROYED", True, COLOR_RED)
        surface.blit(t, t.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 85)))

        time_survived = stats.get("time", "00:00")
        info = self.font_sub.render(f"Waktu Bertahan: {time_survived}  |  Level Tercapai: {stats.get('level', 1)}  |  Musuh Hancur: {stats.get('kills', 0)}", True, COLOR_WHITE)
        surface.blit(info, info.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 35)))

        # Tampilan Skor & High Score Persisten (Sesuai Materi Pertemuan 3)
        score_val = stats.get("score", 0)
        hi_score = stats.get("high_score", score_val)
        score_txt = self.font_score.render(f"SKOR AKHIR: {score_val:,}   |   HIGH SCORE: {hi_score:,}", True, (255, 215, 0))
        surface.blit(score_txt, score_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 5)))

        mouse_pos = pygame.mouse.get_pos()

        # 1. Tombol Redeploy
        hover_r = self.btn_retry.collidepoint(mouse_pos)
        color_r = COLOR_RED if hover_r else (50, 20, 30)
        pygame.draw.rect(surface, color_r, self.btn_retry, border_radius=8)
        pygame.draw.rect(surface, COLOR_RED, self.btn_retry, 2, border_radius=8)
        btn_txt = self.font_sub.render("REDEPLOY [R / ENTER]", True, COLOR_WHITE)
        surface.blit(btn_txt, btn_txt.get_rect(center=self.btn_retry.center))

        # 2. Tombol Ganti Mech
        hover_m = self.btn_select_mech.collidepoint(mouse_pos)
        color_m = (0, 229, 255) if hover_m else (20, 35, 55)
        pygame.draw.rect(surface, color_m, self.btn_select_mech, border_radius=8)
        pygame.draw.rect(surface, COLOR_CYAN, self.btn_select_mech, 2, border_radius=8)
        txt_m = self.font_sub.render("SELECT MECH [M]", True, (10, 20, 30) if hover_m else COLOR_CYAN)
        surface.blit(txt_m, txt_m.get_rect(center=self.btn_select_mech.center))

        # 3. Tombol Kembali ke Main Menu
        hover_menu = self.btn_menu.collidepoint(mouse_pos)
        color_menu = (60, 80, 110) if hover_menu else (25, 32, 45)
        pygame.draw.rect(surface, color_menu, self.btn_menu, border_radius=8)
        pygame.draw.rect(surface, (100, 130, 170), self.btn_menu, 2, border_radius=8)
        txt_menu = self.font_sub.render("MAIN MENU [ESC]", True, COLOR_WHITE)
        surface.blit(txt_menu, txt_menu.get_rect(center=self.btn_menu.center))


class VictoryScreen:
    """Layar Kemenangan setelah bertahan 15 menit atau mengalahkan Flagship."""
    def __init__(self):
        self.font_title = pygame.font.SysFont("Consolas", 44, bold=True)
        self.font_sub = pygame.font.SysFont("Consolas", 18)
        self.font_score = pygame.font.SysFont("Consolas", 20, bold=True)
        self.btn_retry = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 55, 300, 42)
        self.btn_menu = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 105, 300, 42)

    def draw(self, surface: pygame.Surface, stats: dict):
        surface.fill((10, 25, 20))
        t = self.font_title.render("MISSION ACCOMPLISHED: VICTORY!", True, COLOR_GREEN)
        surface.blit(t, t.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 85)))

        time_str = stats.get("time", "15:00")
        info = self.font_sub.render(f"Sektor Steril! Waktu: {time_str}  |  Level Mech: {stats.get('level', 1)}  |  Musuh Hancur: {stats.get('kills', 0)}", True, COLOR_WHITE)
        surface.blit(info, info.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 35)))

        # Tampilan Skor & High Score Persisten (Sesuai Materi Pertemuan 3)
        score_val = stats.get("score", 0)
        hi_score = stats.get("high_score", score_val)
        score_txt = self.font_score.render(f"SKOR AKHIR: {score_val:,}   |   HIGH SCORE: {hi_score:,}", True, (255, 215, 0))
        surface.blit(score_txt, score_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 5)))

        mouse_pos = pygame.mouse.get_pos()

        # 1. Tombol Play Again
        hover_r = self.btn_retry.collidepoint(mouse_pos)
        color_r = COLOR_GREEN if hover_r else (20, 50, 35)
        pygame.draw.rect(surface, color_r, self.btn_retry, border_radius=8)
        pygame.draw.rect(surface, COLOR_GREEN, self.btn_retry, 2, border_radius=8)
        btn_txt = self.font_sub.render("PLAY AGAIN [R / ENTER]", True, (10, 30, 20) if hover_r else COLOR_WHITE)
        surface.blit(btn_txt, btn_txt.get_rect(center=self.btn_retry.center))

        # 2. Tombol Main Menu
        hover_m = self.btn_menu.collidepoint(mouse_pos)
        color_m = (50, 75, 105) if hover_m else (22, 32, 45)
        pygame.draw.rect(surface, color_m, self.btn_menu, border_radius=8)
        pygame.draw.rect(surface, (100, 130, 170), self.btn_menu, 2, border_radius=8)
        txt_m = self.font_sub.render("MAIN MENU [ESC]", True, COLOR_WHITE)
        surface.blit(txt_m, txt_m.get_rect(center=self.btn_menu.center))
