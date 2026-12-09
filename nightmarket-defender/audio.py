import os

import pygame

_BASE = os.path.dirname(os.path.abspath(__file__))
SFX_DIR = os.path.join(_BASE, "assets", "sfx")
MUSIC_DIR = os.path.join(_BASE, "assets", "music")

_mixer_ready = False
_sfx_cache = {}
_muted = False


def init():
    global _mixer_ready
    try:
        pygame.mixer.init()
        _mixer_ready = True
    except pygame.error:
        _mixer_ready = False


def _resolve(folder, name):
    """Path of a sound. Callers ask for "x.wav"; an "x.ogg" next to it wins (smaller, and the only
    format the web build accepts), so the .wav files are only needed on desktop if no .ogg exists."""
    base, ext = os.path.splitext(name)
    if ext.lower() == ".wav":
        ogg = os.path.join(folder, base + ".ogg")
        if os.path.exists(ogg):
            return ogg
    return os.path.join(folder, name)


def _load_sfx(name):
    if name in _sfx_cache:
        return _sfx_cache[name]
    path = _resolve(SFX_DIR, name)
    sound = None
    if _mixer_ready and os.path.exists(path):
        try:
            sound = pygame.mixer.Sound(path)
        except pygame.error:
            sound = None
    _sfx_cache[name] = sound
    return sound


def play_sfx(name):
    if _muted:
        return
    sound = _load_sfx(name)
    if sound:
        sound.play()


def stop_sfx():
    if _mixer_ready:
        pygame.mixer.stop()


def play_music(name, loop=True):
    if not _mixer_ready:
        return
    path = _resolve(MUSIC_DIR, name)
    if not os.path.exists(path):
        return
    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play(-1 if loop else 0)
        if _muted:
            pygame.mixer.music.set_volume(0)
    except pygame.error:
        pass


def pause_music(paused):
    if _mixer_ready:
        try:
            (pygame.mixer.music.pause if paused else pygame.mixer.music.unpause)()
            (pygame.mixer.pause if paused else pygame.mixer.unpause)()
        except pygame.error:
            pass


def stop_music(fade_ms=0):
    if _mixer_ready:
        try:
            if fade_ms:
                pygame.mixer.music.fadeout(fade_ms)
            else:
                pygame.mixer.music.stop()
        except pygame.error:
            pass


def toggle_mute():
    global _muted
    _muted = not _muted
    if _mixer_ready:
        try:
            pygame.mixer.music.set_volume(0 if _muted else 1)
        except pygame.error:
            pass
    return _muted
