import asyncio
import sys

import pygame

import audio
import save_data
import ui
import upgrades
from cart import Cart
from cutscene import Cutscene
from economy import Economy, RECIPES
from enemies import CoinPop, ItemPop, NenekGayung, Vanish
from player import CHARACTERS, Projectile, Trap
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, GROUND_Y, NIGHT_MARKET_BG
from sprites import load_background
from spawner import LEVELS, Spawner
from weather import Weather

STATE_LOGIN = "login"
STATE_MAIN_MENU = "main_menu"
STATE_HOW_TO_PLAY = "how_to_play"
STATE_CREDITS = "credits"
STATE_LEADERBOARD = "leaderboard"
STATE_UPGRADE = "upgrade"
STATE_CUTSCENE = "cutscene"
STATE_CHARACTER_SELECT = "character_select"
STATE_LEVEL_SELECT = "level_select"
STATE_PLAYING = "playing"
STATE_GAME_OVER = "game_over"

KO_PAUSE = 1500  # ms the knocked-out player, or the wrecked cart, stays on screen before the result
WAVE_REPAIR = 60  # HP the vendor patches the cart up by between waves


class Game:
    def __init__(self):
        pygame.init()
        audio.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Night Market Defender")
        self.clock = pygame.time.Clock()
        self.running = True

        self.state = STATE_LOGIN
        self.username_input = ""
        self.password_input = ""
        self.login_field = "username"   # which box the keyboard types into
        self.auth_mode = "login"        # "login" or "register"
        self.login_error = ""
        self.online = False             # the account was verified by the server (else: offline, save.json only)
        self.login_busy = False         # a login request is waiting for the server
        self.net_tasks = set()          # background network tasks (kept so they are not garbage collected)
        self.username = None
        self.user_data = None
        self.leaderboard_loading = False
        self.leaderboard = None  # hasil terakhir save_data.get_leaderboard (None = server tak terjangkau)

        self.character_cls = None
        self.level_index = 0
        self.player = None
        self.cart = None
        self.economy = None
        self.spawner = None
        self.enemies = pygame.sprite.Group()
        self.projectiles = pygame.sprite.Group()
        self.traps = pygame.sprite.Group()
        self.effects = pygame.sprite.Group()
        self.weather = Weather()
        self.wave_seen = None  # the wave last announced
        self.ko_time = None
        self.shop_open = False
        self.paused = False
        self.show_guide = False  # the how-to-play overlay inside the pause menu
        self.level_result = None  # "won" or "lost"
        self.cart_lost = False    # lost because the cart was wrecked
        self.is_new_high_score = False
        self.last_frame_time = 0
        self.perks = []            # permanent power-ups picked between levels (this run)
        self.upgrade_choices = []
        self.boss_music = False
        self.flash_until = 0  # white screen flash after the E wipe

    # ---------------- STATE TRANSITIONS ----------------
    def start_level(self, character_cls, level_index=0):
        self.character_cls = character_cls
        self.level_index = level_index
        self.cart = Cart(*LEVELS[level_index]["cart"])
        # the player starts beside the cart, not in front of it
        self.player = character_cls(self.cart.rect.left - 60, GROUND_Y)
        self.economy = Economy()
        upgrades.apply_perks(self.player, self.perks)
        self.boss_music = False
        self.spawner = Spawner(LEVELS[level_index]["waves"], self.cart)
        self.enemies.empty()
        self.projectiles.empty()
        self.traps.empty()
        self.effects.empty()
        self.weather.clear()
        self.wave_seen = None
        self.ko_time = None
        self.shop_open = False
        self.paused = False
        self.show_guide = False
        self.level_result = None
        self.state = STATE_PLAYING
        audio.play_music("gameplay.ogg")

    def end_level(self, won):
        self.level_result = "won" if won else "lost"
        self.cart_lost = not won and not self.cart.is_standing()
        final_score = self.economy.score
        self.is_new_high_score = final_score > self.user_data["high_score"]
        updates = {}
        if self.is_new_high_score:
            updates["high_score"] = final_score
        updates["coins"] = self.user_data["coins"] + self.economy.coins
        if won:
            # clearing a level unlocks the one after it
            unlocked = min(self.level_index + 2, len(LEVELS))
            updates["progress_level"] = max(self.user_data["progress_level"], unlocked)
        # saved here and now; the server is told in the background (the result screen must not wait for it)
        self.user_data = save_data.update_user_local(self.username, **updates)
        self.spawn(self.push_progress(self.username, save_data.push_user(self.username)))
        self.state = STATE_GAME_OVER
        audio.play_sfx("game_over.wav")
        audio.stop_music()

    # ---------------- BACKGROUND NETWORK ----------------
    def spawn(self, coro):
        """Run a coroutine alongside the game loop (the loop yields to it every frame)."""
        task = asyncio.ensure_future(coro)
        self.net_tasks.add(task)
        task.add_done_callback(self.net_tasks.discard)
        return task

    async def push_progress(self, username, push):
        remote = await push
        if remote is not None and self.username == username:
            self.user_data = remote  # the server's copy: its counters never go down

    async def login_task(self, username, password, register):
        try:
            result = await save_data.authenticate_async(username, password, register)
        except Exception:
            result = save_data.AuthResult(None, "Gagal masuk, coba lagi", False)
        self.login_busy = False
        if self.state != STATE_LOGIN:
            return
        if result.error:
            self.login_error = result.error
            if "assword" in result.error:
                self.login_field = "password"
            return
        self.username = username.strip()
        self.user_data = result.user
        self.online = result.online
        self.password_input = ""
        self.login_error = ""
        self.state = STATE_MAIN_MENU
        audio.play_sfx("click.wav")

    async def leaderboard_task(self):
        try:
            self.leaderboard = await save_data.get_leaderboard_async(10)
        except Exception:
            self.leaderboard = None
        self.leaderboard_loading = False

    # ---------------- EVENT HANDLING ----------------
    def handle_event(self, event, mouse_pos):
        if event.type == pygame.QUIT:
            self.running = False
            return

        if self.state == STATE_LOGIN:
            self.handle_login_event(event)
        elif self.state == STATE_MAIN_MENU:
            self.handle_main_menu_event(event, mouse_pos)
        elif self.state == STATE_HOW_TO_PLAY:
            self.handle_back_screen_event(event, mouse_pos, STATE_MAIN_MENU)
        elif self.state in (STATE_CREDITS, STATE_LEADERBOARD):
            self.handle_back_screen_event(event, mouse_pos, STATE_MAIN_MENU)
        elif self.state == STATE_CUTSCENE:
            self.cutscene.handle_event(event)
        elif self.state == STATE_UPGRADE:
            self.handle_upgrade_event(event)
        elif self.state == STATE_CHARACTER_SELECT:
            self.handle_character_select_event(event, mouse_pos)
        elif self.state == STATE_LEVEL_SELECT:
            self.handle_level_select_event(event, mouse_pos)
        elif self.state == STATE_PLAYING:
            self.handle_playing_event(event, mouse_pos)
        elif self.state == STATE_GAME_OVER:
            self.handle_game_over_event(event, mouse_pos)

    def password_required(self):
        return True  # without a backend the password is checked against the local save

    def handle_login_event(self, event):
        if self.login_busy:
            return  # waiting for the server: ignore input until it answers
        required = self.password_required()
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_TAB, pygame.K_UP, pygame.K_DOWN):
                if required:
                    self.login_field = "password" if self.login_field == "username" else "username"
            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                if required and self.login_field == "username" and not self.password_input:
                    self.login_field = "password"  # Enter on the name moves on to the password
                else:
                    self.try_login()
            elif event.key == pygame.K_BACKSPACE:
                self.login_error = ""
                if self.login_field == "password":
                    self.password_input = self.password_input[:-1]
                else:
                    self.username_input = self.username_input[:-1]
            elif event.unicode and event.unicode.isprintable():
                self.login_error = ""
                if self.login_field == "password" and required:
                    if len(self.password_input) < ui.PASSWORD_MAX:
                        self.password_input += event.unicode
                elif len(self.username_input) < ui.USERNAME_MAX:
                    self.username_input += event.unicode
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            rects = ui.LOGIN_RECTS
            if required and rects["tab_login"].collidepoint(event.pos):
                self.auth_mode, self.login_error = "login", ""
            elif required and rects["tab_register"].collidepoint(event.pos):
                self.auth_mode, self.login_error = "register", ""
            elif rects["username"].collidepoint(event.pos):
                self.login_field = "username"
            elif required and rects["password"].collidepoint(event.pos):
                self.login_field = "password"
            elif rects["submit"].collidepoint(event.pos):
                self.try_login()

    def try_login(self):
        if self.login_busy:
            return
        error = save_data.validate_credentials(self.username_input, self.password_input)
        if error:  # obviously invalid input is refused here, without asking the server
            self.login_error = error
            if "assword" in error:
                self.login_field = "password"
            return
        self.login_busy = True
        self.login_error = ""
        self.spawn(self.login_task(self.username_input, self.password_input, self.auth_mode == "register"))

    def handle_main_menu_event(self, event, mouse_pos):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._menu_click = mouse_pos

    def handle_back_screen_event(self, event, mouse_pos, back_state):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._back_click = back_state

    def handle_character_select_event(self, event, mouse_pos):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._char_click = mouse_pos

    def handle_level_select_event(self, event, mouse_pos):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._level_click = mouse_pos

    def is_lost(self):
        return not self.player.is_alive() or not self.cart.is_standing()

    def handle_playing_event(self, event, mouse_pos):
        if self.is_lost():
            return
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_p):
            if self.paused and self.show_guide:
                self.show_guide = False  # ESC closes the guide first, back to the pause menu
                audio.play_sfx("click.wav")
            elif self.shop_open and not self.paused:
                self.shop_open = False  # ESC first closes the shop
            else:
                self.set_paused(not self.paused)
            return
        if self.paused:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_pause_click(event.pos)
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1                 and ui.PAUSE_RECTS["pause"].collidepoint(event.pos):
            self.set_paused(True)
            return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_b:
                self.shop_open = not self.shop_open
                audio.play_sfx("click.wav")
            elif event.key == pygame.K_SPACE and not self.shop_open:
                self.do_attack()
            elif event.key == pygame.K_e and not self.shop_open:
                self.do_skill()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.shop_open:
            self._shop_click = mouse_pos

    def begin_upgrade(self):
        self.upgrade_choices = upgrades.choose(3)
        self.state = STATE_UPGRADE

    def handle_upgrade_event(self, event):
        pick = None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, rect in enumerate(ui.UPGRADE_RECTS):
                if rect.collidepoint(event.pos):
                    pick = i
        elif event.type == pygame.KEYDOWN and event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
            pick = event.key - pygame.K_1
        if pick is not None:
            audio.play_sfx("click.wav")
            self.perks.append(self.upgrade_choices[pick])
            self.start_level(self.character_cls, self.level_index + 1)

    def set_paused(self, paused):
        audio.play_sfx("click.wav")
        self.paused = paused
        self.show_guide = False
        audio.pause_music(paused)

    def handle_pause_click(self, pos):
        rects = ui.PAUSE_RECTS
        if self.show_guide:  # only the back button reacts while the guide is open
            if rects["guide_back"].collidepoint(pos):
                self.show_guide = False
                audio.play_sfx("click.wav")
            return
        if rects["resume"].collidepoint(pos):
            self.set_paused(False)
        elif rects["guide"].collidepoint(pos):
            self.show_guide = True
            audio.play_sfx("click.wav")
        elif rects["menu"].collidepoint(pos):
            self.set_paused(False)
            audio.stop_music()
            audio.stop_sfx()
            self.state = STATE_MAIN_MENU
        elif rects["quit"].collidepoint(pos):
            self.running = False

    def handle_game_over_event(self, event, mouse_pos):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._gameover_click = mouse_pos

    def do_attack(self):
        performed = self.player.attack(self.enemies, self.projectiles, self.traps)
        if performed:
            audio.play_sfx(f"attack_{self.player.name.lower()}.wav")

    def do_skill(self):
        """E: every enemy on screen is paralysed and dies at once (the normal kill
        loop in update_playing pays out coins/score and plays the vanish effect)."""
        if not self.enemies or self.player.skill_charge() < 1:
            return
        now = pygame.time.get_ticks()
        self.player.last_skill_time = now  # the HUD recharge bar still applies
        if self.player.attack_frames:  # swing, don't stand idle
            self.player.action = (self.player.attack_frames, now, self.player.attack_anim_interval)
        for enemy in self.enemies:
            if enemy.is_boss:
                # a boss shrugs the blast off: it loses a big slice, not its life
                enemy.hp = max(1, enemy.hp - enemy.max_hp * 0.2)
            else:
                enemy.hp = 0
            enemy.hurt_start = pygame.time.get_ticks()  # red flash as it goes
        self.flash_until = pygame.time.get_ticks() + 250
        audio.play_sfx("skill_wipe.wav")

    # ---------------- UPDATE ----------------
    def update_playing(self, dt):
        if self.shop_open or self.paused:
            return

        if self.is_lost():
            # everything holds still on the knocked-out player, or the wrecked cart, before the result
            now = pygame.time.get_ticks()
            if self.ko_time is None:
                self.ko_time = now
                if not self.cart.is_standing():
                    self.effects.add(*self.cart.wreck())
            self.player.animate(moving=False)
            self.effects.add(*self.cart.smoke())
            self.effects.update(dt)
            if now - self.ko_time >= KO_PAUSE:
                self.end_level(won=False)
            return

        if not self.spawner.finished and self.spawner.wave_index != self.wave_seen:
            # a new wave is about to arrive
            if self.wave_seen is not None:
                self.cart.repair(WAVE_REPAIR)
            self.wave_seen = self.spawner.wave_index
            style = LEVELS[self.level_index].get("weather")
            if style:
                audio.play_sfx(self.weather.start(style))
        self.weather.update(dt)

        keys = pygame.key.get_pressed()
        dx = 0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1
        self.player.move(dx)

        for trap in self.traps:
            for enemy in self.enemies:
                if trap.rect.colliderect(enemy.rect):
                    trap.touch(enemy)

        for enemy in list(self.enemies):
            enemy.player = self.player
            if not enemy.announced:
                enemy.announced = True
                if enemy.sfx_spawn:
                    audio.play_sfx(enemy.sfx_spawn)
                if not enemy.is_boss:
                    # some ghosts show up carrying a free item, handed over if they are defeated
                    carried = {e.item_drop for e in self.enemies if e.item_drop}
                    enemy.item_drop = self.economy.roll_item_drop(carried)
            if enemy.hit_count:
                # every hit that lands drops a coin, even if the enemy survives
                gained = self.economy.add_hit_reward(enemy.hit_count)
                enemy.hit_count = 0
                self.effects.add(CoinPop((enemy.rect.centerx, enemy.rect.top), gained))
            if enemy.targets_cart:
                enemy.update(dt, self.cart.rect.centerx, stop_within=enemy.cart_reach)
            else:
                enemy.update(dt, self.player.rect.centerx)
            if isinstance(enemy, NenekGayung):
                if enemy.try_splash(self.player):
                    audio.play_sfx("hit.wav")
                    audio.play_sfx(enemy.sfx_attack)
            while enemy.events:
                cue = enemy.events.pop(0)
                if cue.startswith("sfx:"):
                    audio.play_sfx(cue[4:])

            if enemy.can_attack():
                if enemy.targets_cart and enemy.is_at(self.cart):
                    self.cart.take_damage(enemy.damage)
                    self.effects.add(*self.cart.splinters(enemy.rect.centerx))
                    enemy.register_attack()
                    audio.play_sfx("hit.wav")
                    if enemy.sfx_attack:
                        audio.play_sfx(enemy.sfx_attack)
                elif enemy.rect.colliderect(self.player.rect):
                    # a cart-seeker still lashes out at a player standing in its way
                    self.player.take_damage(enemy.damage)
                    enemy.register_attack()
                    audio.play_sfx("hit.wav")
                    if enemy.sfx_attack:
                        audio.play_sfx(enemy.sfx_attack)

            if not enemy.is_alive():
                self.economy.add_kill_reward(enemy)
                self.effects.add(Vanish(enemy))
                if enemy.item_drop:
                    key = enemy.item_drop
                    top = (enemy.rect.centerx, enemy.rect.top - 30)
                    if self.economy.grant_item(key, self.player, self.cart):
                        self.effects.add(ItemPop(top, key, RECIPES[key]))
                        audio.play_sfx("vendor_ready.wav")
                    else:  # already bought it meanwhile: the price comes back as coins
                        self.effects.add(CoinPop(top, RECIPES[key]["cost"]))
                enemy.kill()
                audio.play_sfx("coin.wav")

        for proj in list(self.projectiles):
            proj.update(dt)
            for enemy in self.enemies:
                if proj.rect.colliderect(enemy.rect) and proj.strike(enemy):
                    break

        self.traps.update(dt)
        self.effects.add(*self.cart.smoke())
        self.effects.update(dt)

        if not self.boss_music and any(e.is_boss for e in self.enemies):
            self.boss_music = True
            audio.play_music("boss_battle.wav")

        result = self.spawner.update(self.enemies)
        if result == "level_cleared":
            self.end_level(won=True)

    # ---------------- DRAW ----------------
    def draw(self, mouse_pos):
        self._buttons = {}
        if self.state == STATE_LOGIN:
            ui.draw_login(self.screen, {
                "username": self.username_input, "password": self.password_input,
                "field": self.login_field, "mode": self.auth_mode, "error": self.login_error,
                "password_required": self.password_required(), "busy": self.login_busy,
                "server": f"Server: {save_data.API_URL}" if save_data.backend_configured() else "Akun tersimpan di perangkat ini",
            }, mouse_pos)
        elif self.state == STATE_MAIN_MENU:
            self._buttons = ui.draw_main_menu(
                self.screen, self.username, mouse_pos,
                offline=save_data.backend_configured() and not self.online)
        elif self.state == STATE_HOW_TO_PLAY:
            self._buttons = ui.draw_how_to_play(self.screen, mouse_pos)
        elif self.state == STATE_CREDITS:
            self._buttons = ui.draw_credits(self.screen, mouse_pos)
        elif self.state == STATE_LEADERBOARD:
            self._buttons = ui.draw_leaderboard(self.screen, self.leaderboard, self.username, mouse_pos,
                                                loading=self.leaderboard_loading)
        elif self.state == STATE_CUTSCENE:
            self.cutscene.draw(self.screen, mouse_pos)
        elif self.state == STATE_UPGRADE:
            ui.draw_upgrade_select(self.screen, self.upgrade_choices, upgrades.PERKS, mouse_pos,
                                   LEVELS[self.level_index + 1]["name"])
        elif self.state == STATE_CHARACTER_SELECT:
            self._buttons = ui.draw_character_select(self.screen, CHARACTERS, mouse_pos)
        elif self.state == STATE_LEVEL_SELECT:
            self._buttons = ui.draw_level_select(
                self.screen, LEVELS, self.user_data["progress_level"], mouse_pos)
        elif self.state == STATE_PLAYING:
            self.draw_playing(mouse_pos)
        elif self.state == STATE_GAME_OVER:
            won = self.level_result == "won"
            self._buttons = ui.draw_game_over(
                self.screen, won, self.economy.score,
                self.user_data["high_score"], self.is_new_high_score, mouse_pos,
                next_level=won and self.level_index + 1 < len(LEVELS),
                final=won and self.level_index + 1 == len(LEVELS),
                cart_lost=self.cart_lost,
            )
        pygame.display.flip()

    def draw_playing(self, mouse_pos):
        background = load_background(LEVELS[self.level_index]["background"])
        if background:
            self.screen.blit(background, (0, 0))
        else:
            self.screen.fill(NIGHT_MARKET_BG)
            pygame.draw.rect(self.screen, (20, 16, 30), (0, GROUND_Y, SCREEN_WIDTH, SCREEN_HEIGHT - GROUND_Y))

        self.traps.draw(self.screen)
        for sprite in (*self.enemies, self.player):
            self.draw_shadow(sprite)
        for enemy in self.enemies:
            self.screen.blit(enemy.image, enemy.image_rect())
            if enemy.targets_cart:
                ui.draw_cart_marker(self.screen, (enemy.rect.centerx, enemy.rect.top - 16))
            if enemy.item_drop:
                ui.draw_item_carrier(self.screen, enemy, RECIPES, lift=26 if enemy.targets_cart else 0)
        self.effects.draw(self.screen)
        self.projectiles.draw(self.screen)
        self.screen.blit(self.player.image, self.player.image_rect())
        self.weather.draw(self.screen)
        left = self.flash_until - pygame.time.get_ticks()
        if left > 0:
            veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            veil.fill((255, 245, 220))
            veil.set_alpha(int(170 * left / 250))
            self.screen.blit(veil, (0, 0))

        wave_label = (f"Level {self.level_index + 1} - "
                      f"Wave {self.spawner.wave_index + 1}/{len(self.spawner.waves)}")
        ui.draw_cart_bar(self.screen, self.cart)
        ui.draw_hud(self.screen, self.player, self.economy, wave_label, RECIPES, mouse_pos)
        for enemy in self.enemies:
            if enemy.is_boss:
                ui.draw_boss_bar(self.screen, enemy)

        if self.shop_open:
            self._buttons = ui.draw_shop(self.screen, self.economy, RECIPES, mouse_pos)
        if self.paused:
            if self.show_guide:
                ui.draw_pause_guide(self.screen, mouse_pos)
            else:
                ui.draw_pause(self.screen, mouse_pos)
        elif not self.is_lost():
            ui.draw_pause_button(self.screen, mouse_pos)

    def draw_shadow(self, sprite):
        """Soft ground shadow so the character sits in the painted scene."""
        shadow = pygame.Surface((int(sprite.rect.width * 0.9), 12), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (0, 0, 0, 110), shadow.get_rect())
        self.screen.blit(shadow, shadow.get_rect(center=sprite.shadow_pos() if hasattr(sprite, "shadow_pos") else sprite.rect.midbottom))

    # ---------------- CLICK RESOLUTION (after draw, using recorded rects) ----------------
    def resolve_clicks(self):
        if self.state == STATE_MAIN_MENU and getattr(self, "_menu_click", None):
            pos = self._menu_click
            self._menu_click = None
            for key, btn in self._buttons.items():
                if btn.rect.collidepoint(pos):
                    audio.play_sfx("click.wav")
                    if key == "play":
                        self.cutscene = Cutscene()
                        self.state = STATE_CUTSCENE
                    elif key == "leaderboard":
                        self.leaderboard = None
                        self.leaderboard_loading = True
                        self.spawn(self.leaderboard_task())
                        self.state = STATE_LEADERBOARD
                    elif key == "how_to_play":
                        self.state = STATE_HOW_TO_PLAY
                    elif key == "credits":
                        self.state = STATE_CREDITS
                    elif key == "logout":
                        self.spawn(save_data.revoke_token(save_data.clear_session()))
                        self.username = None
                        self.user_data = None
                        self.username_input = ""
                        self.password_input = ""
                        self.login_field = "username"
                        self.auth_mode = "login"
                        self.login_error = ""
                        self.online = False
                        self.state = STATE_LOGIN
                    break

        elif self.state in (STATE_HOW_TO_PLAY, STATE_CREDITS, STATE_LEADERBOARD) and getattr(self, "_back_click", None):
            self._back_click = None
            if self._buttons.get("back") and self._buttons["back"].rect.collidepoint(pygame.mouse.get_pos()):
                self.state = STATE_MAIN_MENU

        elif self.state == STATE_CHARACTER_SELECT and getattr(self, "_char_click", None):
            pos = self._char_click
            self._char_click = None
            for char_cls in CHARACTERS:
                btn = self._buttons.get(char_cls.name)
                if btn and btn.rect.collidepoint(pos):
                    audio.play_sfx("click.wav")
                    self.character_cls = char_cls
                    self.perks = []  # a new run starts without bonuses
                    self.state = STATE_LEVEL_SELECT
                    break

        elif self.state == STATE_LEVEL_SELECT and getattr(self, "_level_click", None):
            pos = self._level_click
            self._level_click = None
            for key, btn in self._buttons.items():
                if btn.rect.collidepoint(pos):
                    audio.play_sfx("click.wav")
                    if key == "back":
                        self.state = STATE_CHARACTER_SELECT
                    else:
                        self.start_level(self.character_cls, key)
                    break

        elif self.state == STATE_PLAYING and self.shop_open and getattr(self, "_shop_click", None):
            pos = self._shop_click
            self._shop_click = None
            for key, btn in self._buttons.items():
                if btn.rect.collidepoint(pos):
                    if key == "close":
                        self.shop_open = False
                    elif key in RECIPES:
                        if self.economy.buy_recipe(key, self.player, self.cart):
                            audio.play_sfx("coin.wav")
                    break

        elif self.state == STATE_GAME_OVER and getattr(self, "_gameover_click", None):
            pos = self._gameover_click
            self._gameover_click = None
            if self._buttons.get("next") and self._buttons["next"].rect.collidepoint(pos):
                self.begin_upgrade()
            elif self._buttons.get("menu") and self._buttons["menu"].rect.collidepoint(pos):
                self.state = STATE_MAIN_MENU

    # ---------------- MAIN LOOP ----------------
    async def run(self):
        frame = 0
        while self.running:
            frame += 1
            # Web: the page sizes the canvas before our 960x540 window exists, which squashes the picture.
            # Ask it to measure again once the game is running.
            if sys.platform == "emscripten" and frame in (10, 60, 180):
                import platform  # pygbag's replacement of the stdlib module
                platform.window.eval("window.dispatchEvent(new Event('resize'))")
            dt = self.clock.tick(FPS)
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                self.handle_event(event, mouse_pos)

            if self.state == STATE_CUTSCENE:
                self.cutscene.update(dt)
                if self.cutscene.done:
                    self.state = STATE_CHARACTER_SELECT
            elif self.state == STATE_PLAYING:
                self.update_playing(dt)

            self.draw(mouse_pos)
            self.resolve_clicks()

            await asyncio.sleep(0)

        pygame.quit()


async def main():
    game = Game()
    await game.run()


if __name__ == "__main__":
    asyncio.run(main())
