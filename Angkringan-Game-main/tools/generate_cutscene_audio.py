"""
Dev tool: synthesizes the intro cutscene's music and sound effects. Run manually:

    python tools/generate_cutscene_audio.py

Needs numpy (dev-only). Writes:
  assets/music/cutscene.wav   dark drone + sparse gamelan-ish bells, a slow drum
                              that builds toward the last slide
  assets/sfx/lantern_out.wav  a lantern sputtering out
  assets/sfx/footsteps.wav    slow shambling steps on packed dirt
  assets/sfx/ghost_laugh.wav  a thin, warbling, distant laugh
  assets/sfx/vendor_ready.wav a gong and a drum hit as the vendors take their stand
  assets/sfx/slide_change.wav a soft whoosh between panels
"""
import os
import wave

import numpy as np

ROOT = os.path.join(os.path.dirname(__file__), "..", "assets")
RATE = 22050
rng = np.random.default_rng(11)


def t_axis(seconds):
    return np.arange(int(seconds * RATE)) / RATE


def norm(x, peak=0.8):
    return x / max(np.abs(x).max(), 1e-9) * peak


def lowpass(x, cutoff):
    spec = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1 / RATE)
    spec *= 1 / (1 + (freqs / cutoff) ** 4)
    return np.fft.irfft(spec, len(x))


def highpass(x, cutoff):
    return x - lowpass(x, cutoff)


def bell(freq, seconds, strength=1.0):
    """Struck metal: inharmonic partials with different decay rates."""
    t = t_axis(seconds)
    out = np.zeros_like(t)
    for ratio, amp, decay in ((1.0, 1.0, 2.2), (2.76, 0.5, 3.2), (5.4, 0.25, 5.0), (8.9, 0.12, 8.0)):
        out += amp * np.sin(2 * np.pi * freq * ratio * t) * np.exp(-t * decay)
    out *= np.minimum(t * 600, 1)
    return out * strength


def drum(seconds=0.5, freq=70):
    t = t_axis(seconds)
    pitch = freq * (1 + 1.2 * np.exp(-t * 25))
    body = np.sin(2 * np.pi * np.cumsum(pitch) / RATE) * np.exp(-t * 9)
    thump = lowpass(rng.standard_normal(len(t)), 600) * np.exp(-t * 40) * 0.3
    return body + thump


def mix_at(track, sound, at_seconds, gain=1.0):
    start = int(at_seconds * RATE)
    end = min(len(track), start + len(sound))
    if start < len(track):
        track[start:end] += sound[: end - start] * gain


# ---------------- MUSIC ----------------
def music(seconds=24.0):
    t = t_axis(seconds)
    track = np.zeros_like(t)

    # drone: A1 + E2 + a slightly flat A2 for beating, breathing slowly
    breathe = 0.7 + 0.3 * np.sin(2 * np.pi * t / 6.0)
    drone = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.4 * t)
             + 0.4 * np.sin(2 * np.pi * 110.8 * t) + 0.15 * np.sin(2 * np.pi * 164.8 * t))
    track += drone * breathe * 0.35

    # wind bed
    wind = lowpass(rng.standard_normal(len(t)), 500)
    wind *= 0.5 + 0.5 * np.sin(2 * np.pi * t / 8.0 + 1.0) ** 2
    track += norm(wind, 0.18)

    # sparse bell melody, pelog-flavoured (A, B-flat, D, E, F) -> gets calmer/firmer later
    notes = [(0.8, 440.0), (3.2, 466.2), (5.6, 349.2), (8.4, 440.0), (10.4, 329.6),
             (12.8, 293.7), (14.4, 349.2), (16.4, 440.0), (18.0, 587.3), (20.4, 440.0), (22.0, 659.3)]
    for at, f in notes:
        mix_at(track, bell(f, 3.5, 0.28), at)
        mix_at(track, bell(f * 0.5, 3.5, 0.12), at + 0.02)

    # a drum pulse from ~14s that builds: courage rising
    beat = 14.0
    step = 1.6
    while beat < seconds - 0.5:
        k = (beat - 14.0) / (seconds - 14.0)
        mix_at(track, drum(0.5, 62), beat, 0.25 + 0.5 * k)
        mix_at(track, drum(0.4, 55), beat + 0.45, 0.12 + 0.3 * k)
        beat += step

    # fade ends so the loop is clean
    fade = int(1.2 * RATE)
    track[:fade] *= np.linspace(0, 1, fade)
    track[-fade:] *= np.linspace(1, 0, fade)
    return norm(track, 0.6)


# ---------------- SFX ----------------
def lantern_out():
    t = t_axis(0.9)
    # sputtering flame: crackles that thin out, then a soft puff
    crackle = rng.standard_normal(len(t))
    crackle = highpass(crackle, 1500) * (rng.random(len(t)) < 0.06) * np.exp(-t * 3.5)
    puff = lowpass(rng.standard_normal(len(t)), 900) * np.exp(-((t - 0.45) / 0.12) ** 2) * 0.5
    tick = bell(1760, 0.9, 0.12) * np.exp(-t * 3)
    return norm(crackle * 1.5 + puff + tick, 0.7)


def footsteps():
    track = np.zeros(int(3.2 * RATE))
    for i, at in enumerate((0.1, 0.8, 1.55, 2.3)):
        n = int(0.22 * RATE)
        tt = np.arange(n) / RATE
        step = lowpass(rng.standard_normal(n), 700) * np.exp(-tt * 22)
        scuff = highpass(rng.standard_normal(n), 2000) * np.exp(-tt * 40) * 0.25
        mix_at(track, step + scuff, at, 1.0 if i % 2 == 0 else 0.8)
    return norm(track, 0.75)


def ghost_laugh():
    seconds = 2.6
    t = t_axis(seconds)
    # "hi-hi-hi": gated bursts of a falling, wobbling voice-like tone
    gate = np.zeros_like(t)
    for at in (0.2, 0.55, 0.9, 1.25, 1.6):
        gate += np.exp(-((t - at) / 0.09) ** 2)
    base = 520 - 90 * t + 25 * np.sin(2 * np.pi * 7 * t)
    phase = 2 * np.pi * np.cumsum(base) / RATE
    voice = sum(np.sin(phase * h) / h for h in (1, 2, 3, 4, 5))
    breath = highpass(rng.standard_normal(len(t)), 2500) * 0.15
    laugh = (voice + breath) * gate
    # distant and cold: low-passed with a short echo
    laugh = lowpass(laugh, 2800)
    echo = np.zeros_like(laugh)
    mix_at(echo, laugh, 0.22, 0.4)
    mix_at(echo, laugh, 0.5, 0.2)
    return norm(laugh + echo, 0.6) * np.minimum(1, (seconds - t) * 3)


def vendor_ready():
    seconds = 2.8
    track = np.zeros(int(seconds * RATE))
    mix_at(track, bell(196, seconds, 0.9), 0.05)       # gong
    mix_at(track, bell(98, seconds, 0.5), 0.05)
    mix_at(track, drum(0.6, 60), 0.0, 1.0)
    mix_at(track, drum(0.5, 70), 0.35, 0.8)
    return norm(track, 0.8)


def skill_wipe():
    """Holy blast: rising shimmer, a bright bell and a deep boom, then a fading sparkle."""
    seconds = 1.6
    t = t_axis(seconds)
    sweep = np.sin(2 * np.pi * np.cumsum(300 + 1500 * t ** 0.6) / RATE) * np.exp(-t * 3) * 0.5
    boom = drum(seconds, 50) * 1.2
    ring = bell(880, seconds, 0.6) + bell(1320, seconds, 0.3)
    sparkle = highpass(rng.standard_normal(len(t)), 4000) * np.exp(-t * 5) * 0.2
    return norm(sweep + boom + ring + sparkle, 0.85)


def slide_change():
    t = t_axis(0.8)
    air = lowpass(rng.standard_normal(len(t)), 1800) * np.sin(np.pi * t / 0.8) ** 2
    return norm(air, 0.4)


def save(folder, name, samples):
    out_dir = os.path.join(ROOT, folder)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, name)
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes((np.clip(samples, -1, 1) * 32767).astype("<i2").tobytes())
    print("Saved", path, f"{len(samples) / RATE:.1f}s")


if __name__ == "__main__":
    save("music", "cutscene.wav", music())
    save("sfx", "lantern_out.wav", lantern_out())
    save("sfx", "footsteps.wav", footsteps())
    save("sfx", "ghost_laugh.wav", ghost_laugh())
    save("sfx", "vendor_ready.wav", vendor_ready())
    save("sfx", "slide_change.wav", slide_change())
    save("sfx", "skill_wipe.wav", skill_wipe())
