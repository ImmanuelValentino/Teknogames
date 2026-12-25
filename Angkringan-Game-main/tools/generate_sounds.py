"""
Dev tool: synthesizes sound effects into assets/sfx/. Run manually when you
want to regenerate them:

    python tools/generate_sounds.py

Needs numpy (dev-only; the game itself still only needs pygame-ce).

wind.wav is the gust that blows in ahead of the Pocong: a low rush of air that
swells and dies away, a hollow howl drifting in pitch, and the gritty hiss of
sand being carried along.

cold_wind.wav is the chill wind ahead of the Kuntilanak: thinner and higher,
with a whistle that slides around and the rustle of leaves instead of sand.

drizzle.wav is the wet spell ahead of Nenek Gayung: a soft patter of thin rain,
single drips, and a few splashes of flung water.

whirlwind.wav is the small twisters ahead of the Genderuwo: a low roar that
throbs as the funnel comes round, faster as it nears, with leaves thrashing
and twigs snapping.

All of it is built from noise and short tones, so every run sounds slightly
different unless SEED is kept.
"""
import os
import wave

import numpy as np

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "sfx")
RATE = 22050
SEED = 7


def band_noise(rng, seconds, low, high, tilt=0.0):
    """Noise limited to low..high Hz; tilt > 0 leans it toward the low end."""
    n = int(seconds * RATE)
    spectrum = np.fft.rfft(rng.standard_normal(n))
    freqs = np.fft.rfftfreq(n, 1 / RATE)
    # soft edges, so the band does not ring
    shape = np.clip((freqs - low) / (low * 0.5), 0, 1) * np.clip((high - freqs) / (high * 0.25), 0, 1)
    shape *= np.maximum(freqs, 1.0) ** -tilt
    noise = np.fft.irfft(spectrum * shape, n)
    return noise / np.abs(noise).max()


def wander(rng, seconds, rate_hz):
    """A slow random curve between 0 and 1, changing about rate_hz times a second."""
    n = int(seconds * RATE)
    points = rng.random(int(seconds * rate_hz) + 3)
    curve = np.interp(np.linspace(0, len(points) - 1, n), np.arange(len(points)), points)
    return np.convolve(curve, np.ones(801) / 801, mode="same")


def howl(rng, seconds, low, high, damping=0.06):
    """Noise through a resonance whose pitch wanders between low and high Hz;
    less damping makes it narrower, more of a whistle."""
    n = int(seconds * RATE)
    source = rng.standard_normal(n)
    pitch = low + (high - low) * wander(rng, seconds, 1.5)
    tuning = 2 * np.sin(np.pi * pitch / RATE)
    out = np.empty(n)
    band = lowpass = 0.0
    for i, (f, sample) in enumerate(zip(tuning.tolist(), source.tolist())):
        lowpass += f * band
        band += f * (sample - lowpass - damping * band)
        out[i] = band
    return out / np.abs(out).max()


def wind(seconds=3.2):
    rng = np.random.default_rng(SEED)
    n = int(seconds * RATE)
    t = np.arange(n) / RATE

    swell = np.clip(t / 0.45, 0, 1) ** 2 * np.clip((seconds - t) / 1.1, 0, 1) ** 1.5
    gusting = 0.55 + 0.45 * wander(rng, seconds, 3)

    rush = band_noise(rng, seconds, 110, 1400, tilt=0.6) * gusting
    moan = howl(rng, seconds, 260, 520) * (0.4 + 0.6 * wander(rng, seconds, 2))
    # sand: bright hiss that crackles, loudest when the gust is strongest
    grit = band_noise(rng, seconds, 2600, 9000) * wander(rng, seconds, 28) ** 2 * gusting

    mix = (0.9 * rush + 0.3 * moan + 0.8 * grit) * swell
    return mix / np.abs(mix).max() * 0.8


def cold_wind(seconds=3.2):
    rng = np.random.default_rng(SEED + 1)
    n = int(seconds * RATE)
    t = np.arange(n) / RATE

    swell = np.clip(t / 0.6, 0, 1) ** 2 * np.clip((seconds - t) / 1.2, 0, 1) ** 1.5
    gusting = 0.5 + 0.5 * wander(rng, seconds, 3)

    rush = band_noise(rng, seconds, 300, 2600, tilt=0.3) * gusting
    whistle = howl(rng, seconds, 700, 1500, damping=0.02) * (0.3 + 0.7 * wander(rng, seconds, 2))
    # leaves: a papery rustle that comes and goes
    rustle = band_noise(rng, seconds, 1800, 6500) * wander(rng, seconds, 18) ** 2 * gusting

    mix = (0.8 * rush + 0.35 * whistle + 0.6 * rustle) * swell
    return mix / np.abs(mix).max() * 0.8


def drizzle(seconds=4.2):
    rng = np.random.default_rng(SEED + 2)
    n = int(seconds * RATE)
    t = np.arange(n) / RATE
    swell = np.clip(t / 0.5, 0, 1) * np.clip((seconds - t) / 1.2, 0, 1) ** 1.5

    # the rain itself: a steady, slightly uneven hiss
    patter = band_noise(rng, seconds, 1800, 9000) * (0.6 + 0.4 * wander(rng, seconds, 6))

    def ring(start, length, pitch_from, pitch_to, sharpness):
        """A short tone that slides in pitch and dies away, added to out at start seconds."""
        count = int(length * RATE)
        at = int(start * RATE)
        count = min(count, n - at)
        local = np.arange(count) / RATE
        pitch = pitch_from + (pitch_to - pitch_from) * local / length
        return at, np.sin(2 * np.pi * np.cumsum(pitch) / RATE) * np.exp(-local * sharpness)

    # drips: many tiny high ticks, a few lower "plinks" into puddles
    drips = np.zeros(n)
    for _ in range(130):
        at, tone = ring(rng.uniform(0.1, seconds - 0.3), 0.012, rng.uniform(2200, 5200), 1800, 320)
        drips[at:at + len(tone)] += tone * rng.uniform(0.2, 0.7)
    for _ in range(9):
        at, tone = ring(rng.uniform(0.3, seconds - 0.6), 0.09, rng.uniform(700, 1100), 380, 38)
        drips[at:at + len(tone)] += tone * rng.uniform(0.5, 1.0)

    # flung water: a burst of hiss that slaps down and trails off
    splashes = np.zeros(n)
    slosh = band_noise(rng, seconds, 350, 4200, tilt=0.3)
    for start in (0.35, 1.5, 2.6):
        at = int(start * RATE)
        count = min(int(0.5 * RATE), n - at)
        local = np.arange(count) / RATE
        splashes[at:at + count] += slosh[at:at + count] * np.clip(local / 0.02, 0, 1) * np.exp(-local * 9)

    mix = (0.5 * patter + 0.5 * drips / np.abs(drips).max() + 0.9 * splashes) * swell
    return mix / np.abs(mix).max() * 0.8


def whirlwind(seconds=4.2):
    rng = np.random.default_rng(SEED + 3)
    n = int(seconds * RATE)
    t = np.arange(n) / RATE
    swell = np.clip(t / 0.5, 0, 1) ** 2 * np.clip((seconds - t) / 1.3, 0, 1) ** 1.5
    # the funnel coming round: about 2.6 turns a second, rising to about 4.2
    spin = 0.5 + 0.5 * np.sin(2 * np.pi * (2.6 * t + 0.19 * t * t))

    roar = band_noise(rng, seconds, 110, 900, tilt=0.6) * (0.55 + 0.45 * spin)
    whoosh = band_noise(rng, seconds, 500, 2600, tilt=0.3) * spin ** 2
    thrash = band_noise(rng, seconds, 2000, 7000) * wander(rng, seconds, 22) ** 2

    # twigs: a sharp crack with a smaller one right behind it
    snaps = np.zeros(n)
    crackle = band_noise(rng, seconds, 1200, 6000)
    for start in rng.uniform(0.3, seconds - 0.8, 14):
        for delay, loudness in ((0, 1.0), (0.012, 0.5)):
            at = int((start + delay) * RATE)
            count = int(0.03 * RATE)
            snaps[at:at + count] += crackle[at:at + count] * np.exp(-np.arange(count) / RATE * 140) * loudness

    mix = (0.9 * roar + 0.7 * whoosh + 0.45 * thrash + 0.7 * snaps) * swell
    return mix / np.abs(mix).max() * 0.8


def save(name, samples):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, name)
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes((samples * 32767).astype("<i2").tobytes())
    print("Saved", path, f"{len(samples) / RATE:.1f}s")


if __name__ == "__main__":
    save("wind.wav", wind())
    save("cold_wind.wav", cold_wind())
    save("drizzle.wav", drizzle())
    save("whirlwind.wav", whirlwind())
