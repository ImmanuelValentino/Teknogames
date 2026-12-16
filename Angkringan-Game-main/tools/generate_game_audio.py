"""
Dev tool: synthesizes the boss-fight music and each ghost's own sounds. Run manually:

    python tools/generate_game_audio.py

Needs numpy (dev-only). Reuses the helpers from generate_cutscene_audio.py. Writes:
  assets/music/boss_battle.wav   fast, tense loop: pounding drums, a grinding bass line,
                                 dissonant string stabs and a riser into every cycle
  assets/sfx/pocong_moan.wav     hollow moan (spawn)         pocong_hop.wav   dull thump (attack)
  assets/sfx/kuntilanak_laugh.wav  shrill laugh (spawn)      kuntilanak_shriek.wav  screech (attack)
  assets/sfx/genderuwo_roar.wav  deep roar (spawn / leap)    genderuwo_stomp.wav    heavy landing (attack)
  assets/sfx/nenek_trickle.wav   dripping water (spawn)      nenek_splash.wav       splash (attack)
"""
import numpy as np

import generate_cutscene_audio as base
from generate_cutscene_audio import (RATE, bell, drum, highpass, lowpass, mix_at, norm,
                                     rng, save, t_axis)


def saw(freq, seconds):
    t = t_axis(seconds)
    return 2 * ((t * freq) % 1.0) - 1


# ---------------- MUSIC ----------------
def boss_music():
    bpm = 156
    beat = 60 / bpm
    bars = 12
    seconds = bars * 4 * beat
    tail = 2.0
    track = np.zeros(int((seconds + tail) * RATE))

    # grinding bass: eighth notes, a chromatic crawl around E
    pattern = [41.2, 41.2, 41.2, 43.65, 41.2, 41.2, 49.0, 46.25]
    note_len = beat / 2
    for i in range(bars * 8):
        f = pattern[i % 8]
        n = saw(f, note_len * 1.05)
        n += 0.5 * saw(f * 2.01, note_len * 1.05)
        n = lowpass(n, 420 + 380 * ((i // 8) % 4 == 3))
        n *= np.exp(-t_axis(note_len * 1.05) * 5) * np.minimum(t_axis(note_len * 1.05) * 400, 1)
        mix_at(track, n, i * note_len, 0.55)

    for bar in range(bars):
        start = bar * 4 * beat
        for b in range(4):
            mix_at(track, drum(0.45, 58), start + b * beat, 0.9)                 # kick on every beat
        for b in (1, 3):                                                        # snare-ish crack on 2 & 4
            nz = highpass(rng.standard_normal(int(0.22 * RATE)), 1200) * np.exp(-t_axis(0.22) * 22)
            mix_at(track, nz * 0.6 + bell(190, 0.22, 0.2), start + b * beat)
        for s in range(16):                                                     # fast ticking hat
            tick = highpass(rng.standard_normal(int(0.04 * RATE)), 6000) * np.exp(-t_axis(0.04) * 90)
            mix_at(track, tick, start + s * beat / 4, 0.12 if s % 4 else 0.22)
        if bar % 4 == 3:                                                        # war-drum fill
            for k in range(6):
                mix_at(track, drum(0.3, 90 - k * 6), start + 3 * beat + k * beat / 6, 0.5)

        if bar % 2 == 0:                                                        # dissonant string stab
            dur = beat * 1.6
            stab = sum(saw(f, dur) for f in (164.8, 174.6, 196.0, 246.9)) / 4
            stab = lowpass(stab, 1800) * np.exp(-t_axis(dur) * 2.6) * np.minimum(t_axis(dur) * 80, 1)
            mix_at(track, stab, start, 0.42)

        if bar % 4 == 3:                                                        # riser into the next cycle
            dur = 4 * beat
            sweep = np.sin(2 * np.pi * np.cumsum(220 + 900 * (t_axis(dur) / dur) ** 2) / RATE)
            nz = highpass(rng.standard_normal(int(dur * RATE)), 2500)
            rise = (0.4 * sweep + 0.3 * nz) * (t_axis(dur) / dur) ** 2
            mix_at(track, rise, start, 0.35)

    # fold the ringing tail back onto the start so the loop has no seam
    body = track[: int(seconds * RATE)].copy()
    over = track[int(seconds * RATE):]
    body[: len(over)] += over
    return norm(body, 0.85)


# ---------------- GHOST SFX ----------------
def pocong_moan():
    seconds = 1.8
    t = t_axis(seconds)
    f = 150 - 55 * (t / seconds) + 6 * np.sin(2 * np.pi * 4.5 * t)
    ph = 2 * np.pi * np.cumsum(f) / RATE
    voice = sum(np.sin(ph * h) / h for h in (1, 2, 3, 4, 6))
    hollow = lowpass(voice, 900)
    env = np.sin(np.pi * t / seconds) ** 1.5
    breath = lowpass(rng.standard_normal(len(t)), 700) * 0.25
    return norm((hollow + breath) * env, 0.75)


def pocong_hop():
    thud = drum(0.4, 75) + lowpass(rng.standard_normal(int(0.4 * RATE)), 300) * np.exp(-t_axis(0.4) * 18) * 0.4
    return norm(thud, 0.8)


def kuntilanak_laugh():
    seconds = 2.8
    t = t_axis(seconds)
    gate = np.zeros_like(t)
    for at in (0.2, 0.62, 1.04, 1.46, 1.88):
        gate += np.exp(-((t - at) / 0.13) ** 2)
    f = 880 - 120 * t + 60 * np.sin(2 * np.pi * 9 * t)
    ph = 2 * np.pi * np.cumsum(f) / RATE
    voice = sum(np.sin(ph * h) / h for h in (1, 2, 3, 5))
    laugh = (voice + highpass(rng.standard_normal(len(t)), 3000) * 0.12) * gate
    out = laugh.copy()
    mix_at(out, laugh, 0.3, 0.35)
    return norm(lowpass(out, 5000), 0.65)


def kuntilanak_shriek():
    seconds = 0.8
    t = t_axis(seconds)
    f = 700 + 900 * (t / seconds) ** 1.5 + 40 * np.sin(2 * np.pi * 30 * t)
    ph = 2 * np.pi * np.cumsum(f) / RATE
    s = sum(np.sin(ph * h) / h for h in (1, 2, 3)) * np.sin(np.pi * t / seconds)
    return norm(s + highpass(rng.standard_normal(len(t)), 2500) * 0.2 * np.sin(np.pi * t / seconds), 0.65)


def genderuwo_roar():
    seconds = 1.9
    t = t_axis(seconds)
    f = 68 + 14 * np.sin(2 * np.pi * 3 * t) - 10 * (t / seconds)
    ph = 2 * np.pi * np.cumsum(f) / RATE
    growl = (sum(np.sin(ph * h) / h ** 0.7 for h in range(1, 9))) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 26 * t)))
    rasp = lowpass(rng.standard_normal(len(t)), 1500) * 0.5
    env = np.minimum(t * 12, 1) * np.exp(-((t - 0.6) / 1.1) ** 2)
    return norm(lowpass((growl + rasp) * env, 2200), 0.9)


def genderuwo_stomp():
    seconds = 0.9
    boom = drum(seconds, 42) * 1.3
    rumble = lowpass(rng.standard_normal(int(seconds * RATE)), 160) * np.exp(-t_axis(seconds) * 5)
    crack = highpass(rng.standard_normal(int(seconds * RATE)), 1500) * np.exp(-t_axis(seconds) * 60) * 0.4
    return norm(boom + rumble * 0.9 + crack, 0.9)


def nenek_trickle():
    seconds = 1.6
    track = np.zeros(int(seconds * RATE))
    for at in (0.05, 0.3, 0.52, 0.85, 1.05, 1.35):
        f = rng.uniform(900, 1700)
        tt = t_axis(0.12)
        drop = np.sin(2 * np.pi * np.cumsum(f * (1 + 2.5 * tt)) / RATE) * np.exp(-tt * 38)
        mix_at(track, drop, at, rng.uniform(0.5, 0.9))
    track += highpass(lowpass(rng.standard_normal(len(track)), 4500), 1500) * 0.05
    return norm(track, 0.55)


def nenek_splash():
    seconds = 0.9
    t = t_axis(seconds)
    sloshes = highpass(lowpass(rng.standard_normal(len(t)), 3500), 400)
    env = (np.exp(-t * 7) + 0.5 * np.exp(-((t - 0.18) / 0.06) ** 2))
    drops = np.zeros_like(t)
    for at in (0.3, 0.42, 0.55):
        f = rng.uniform(700, 1400)
        tt = t_axis(0.1)
        mix_at(drops, np.sin(2 * np.pi * np.cumsum(f * (1 + 3 * tt)) / RATE) * np.exp(-tt * 40), at, 0.4)
    return norm(sloshes * env + drops, 0.8)


if __name__ == "__main__":
    save("music", "boss_battle.wav", boss_music())
    save("sfx", "pocong_moan.wav", pocong_moan())
    save("sfx", "pocong_hop.wav", pocong_hop())
    save("sfx", "kuntilanak_laugh.wav", kuntilanak_laugh())
    save("sfx", "kuntilanak_shriek.wav", kuntilanak_shriek())
    save("sfx", "genderuwo_roar.wav", genderuwo_roar())
    save("sfx", "genderuwo_stomp.wav", genderuwo_stomp())
    save("sfx", "nenek_trickle.wav", nenek_trickle())
    save("sfx", "nenek_splash.wav", nenek_splash())
