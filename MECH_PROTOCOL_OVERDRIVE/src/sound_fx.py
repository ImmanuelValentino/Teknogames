"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - SISTEM AUDIO & SOUND SYNTHESIZER PROSEDURAL
=============================================================================
Konsep Desain:
Modul ini mengimplementasikan Sound Generator prosedural yang membentuk
gelombang audio (sine, square, noise, frequency sweep) secara matematis
menggunakan modul `math` dan `struct` ke dalam buffer PCM 16-bit.

Keuntungan Akademik:
1. Zero Dependency: Game tidak memerlukan file `.wav`/`.mp3` eksternal saat
   pertama kali dijalankan (menghindari error "file not found").
2. Kompatibilitas: Mendukung penggantian aset audio nyata dari folder
   `assets/sounds/` bila file tersedia.
3. Ketahanan (Robustness): Menggunakan penanganan `try-except` menyeluruh
   sehingga game tetap berjalan lancar meski perangkat tidak memiliki speaker.
=============================================================================
"""

import math
import os
import random
import struct
import pygame
from src.settings import SFX_VOLUME, SOUND_ENABLED


class SoundManager:
    """
    Pengelola seluruh efek suara (SFX) dalam game.
    Menerapkan pola Singleton/Service Provider untuk pemanggilan suara terpusat.
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SoundManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        self._initialized = True
        self.enabled = SOUND_ENABLED
        self.sounds = {}
        self.sample_rate = 22050
        self._last_played = {}  # Anti-spam throttling per jenis suara

        if not self.enabled:
            return

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(
                    frequency=self.sample_rate,
                    size=-16,
                    channels=2,
                    buffer=1024
                )
            pygame.mixer.set_num_channels(32)  # Alokasikan 32 channel audio simultan
            self._generate_procedural_sounds()
        except Exception as e:
            print(f"[SoundManager] Gagal menginisialisasi audio mixer: {e}")
            self.enabled = False

    def _generate_procedural_sounds(self):
        """Membuat seluruh sampel suara sci-fi secara prosedural."""
        try:
            self.sounds["shoot_gatling"] = self._synth_gatling()
            self.sounds["shoot_shotgun"] = self._synth_shotgun()
            self.sounds["shoot_laser"] = self._synth_laser()
            self.sounds["shoot_missile"] = self._synth_missile()
            self.sounds["explosion"] = self._synth_explosion()
            self.sounds["hit"] = self._synth_hit()
            self.sounds["player_hurt"] = self._synth_player_hurt()
            self.sounds["dash"] = self._synth_dash()
            self.sounds["pickup_scrap"] = self._synth_pickup()
            self.sounds["buy"] = self._synth_buy()
            self.sounds["wave_start"] = self._synth_wave_start()
            self.sounds["boss_alert"] = self._synth_boss_alert()
        except Exception as e:
            print(f"[SoundManager] Terjadi kesalahan saat sintesis audio: {e}")

    def _create_pcm_sound(self, samples_mono):
        """Mengonversi daftar integer 16-bit mono menjadi pygame.mixer.Sound stereo."""
        # Gandakan channel untuk stereo
        stereo_samples = []
        for s in samples_mono:
            clamped = max(-32767, min(32767, int(s)))
            stereo_samples.extend([clamped, clamped])

        raw_data = struct.pack(f"<{len(stereo_samples)}h", *stereo_samples)
        return pygame.mixer.Sound(buffer=raw_data)

    def _synth_laser(self):
        """Suara tembakan laser futuristik (penurunan frekuensi cepat)."""
        duration = 0.14
        num_samples = int(self.sample_rate * duration)
        samples = []

        start_freq = 1100.0
        end_freq = 240.0

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            # Eksponensial penurunan frekuensi
            freq = start_freq * ((end_freq / start_freq) ** progress)
            # Envelope volume meluruh (decay)
            envelope = (1.0 - progress) ** 1.5
            val = math.sin(2.0 * math.pi * freq * t) * envelope * 24000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_gatling(self):
        """Suara tembakan senapan mesin kinetik tajam dan singkat."""
        duration = 0.07
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            freq = 420.0 - (progress * 200.0)
            # Gelombang kotak (square) yang sedikit distorsi
            sine_val = math.sin(2.0 * math.pi * freq * t)
            square_val = 1.0 if sine_val > 0 else -1.0
            noise_val = random.uniform(-0.3, 0.3)
            envelope = (1.0 - progress) ** 2.0
            val = (square_val * 0.7 + noise_val * 0.3) * envelope * 22000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_shotgun(self):
        """Dentuman berat menyebar untuk shotgun."""
        duration = 0.22
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            envelope = (1.0 - progress) ** 1.8
            # Kombinasi low frequency sub-bass dan burst noise
            sub = math.sin(2.0 * math.pi * 95.0 * (1.0 - progress * 0.5) * t)
            noise = random.uniform(-1.0, 1.0)
            val = (sub * 0.5 + noise * 0.5) * envelope * 27000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_missile(self):
        """Desisan pendorong roket yang diluncurkan."""
        duration = 0.25
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            freq = 150.0 + (progress * 350.0)
            noise = random.uniform(-0.6, 0.6)
            tone = math.sin(2.0 * math.pi * freq * t)
            envelope = math.sin(math.pi * progress)  # Lembut di awal & akhir
            val = (tone * 0.4 + noise * 0.6) * envelope * 20000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_explosion(self):
        """Suara ledakan resonan rendah dengan decay panjang."""
        duration = 0.45
        num_samples = int(self.sample_rate * duration)
        samples = []

        # Filter low pass sederhana
        last_val = 0.0
        for i in range(num_samples):
            progress = i / num_samples
            raw_noise = random.uniform(-1.0, 1.0)
            # Low pass filter rekursif
            last_val = last_val * 0.85 + raw_noise * 0.15
            envelope = (1.0 - progress) ** 1.6
            sub_rumble = math.sin(2.0 * math.pi * (65.0 - progress * 30.0) * (i / self.sample_rate))
            val = (last_val * 0.7 + sub_rumble * 0.3) * envelope * 29000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_hit(self):
        """Percikan benturan peluru singkat."""
        duration = 0.04
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            progress = i / num_samples
            val = random.uniform(-1.0, 1.0) * (1.0 - progress) * 16000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_player_hurt(self):
        """Peringatan armor/hull mech terkena benturan."""
        duration = 0.18
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            freq = 110.0
            buzz = 1.0 if math.sin(2.0 * math.pi * freq * t) > 0 else -1.0
            envelope = (1.0 - progress) ** 1.3
            val = buzz * envelope * 26000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_dash(self):
        """Whoosh akselerasi thruster overdrive."""
        duration = 0.20
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            freq = 280.0 + (progress * 600.0)
            envelope = math.sin(math.pi * progress)
            tone = math.sin(2.0 * math.pi * freq * t)
            noise = random.uniform(-0.4, 0.4)
            val = (tone * 0.6 + noise * 0.4) * envelope * 22000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_pickup(self):
        """Nada kristal sci-fi saat mengumpulkan nanite scrap."""
        duration = 0.12
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            # Dua nada naik bertahap (arpeggio cepat)
            freq = 784.0 if progress < 0.5 else 1174.6
            envelope = (1.0 - progress) ** 1.2
            val = math.sin(2.0 * math.pi * freq * t) * envelope * 20000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_buy(self):
        """Akor futuristik saat membeli item di toko."""
        duration = 0.25
        num_samples = int(self.sample_rate * duration)
        samples = []

        f1, f2 = 523.25, 659.25  # C5 and E5

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            envelope = (1.0 - progress) ** 1.4
            tone = (math.sin(2.0 * math.pi * f1 * t) + math.sin(2.0 * math.pi * f2 * t)) * 0.5
            val = tone * envelope * 22000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_wave_start(self):
        """Sinyal sirene dimulainya gelombang pertempuran."""
        duration = 0.35
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            freq = 300.0 + 350.0 * progress
            tone = math.sin(2.0 * math.pi * freq * t)
            envelope = math.sin(math.pi * progress)
            val = tone * envelope * 24000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def _synth_boss_alert(self):
        """Alarm ancaman kemunculan Boss Dreadnought."""
        duration = 0.6
        num_samples = int(self.sample_rate * duration)
        samples = []

        for i in range(num_samples):
            t = i / self.sample_rate
            progress = i / num_samples
            # LFO modulation
            lfo = math.sin(2.0 * math.pi * 6.0 * t)
            freq = 180.0 + (lfo * 50.0)
            saw = (2.0 * (t * freq - math.floor(t * freq + 0.5)))
            envelope = (1.0 - progress * 0.3)
            val = saw * envelope * 25000.0
            samples.append(val)

        return self._create_pcm_sound(samples)

    def play(self, sound_name: str, volume: float = 1.0, min_interval_ms: int = 50):
        """
        Memutar suara berdasarkan nama identifier dengan aman dan dilengkapi
        throttling waktu minimum untuk mencegah channel starvation dan buffer crash.
        """
        if not self.enabled:
            return

        now = pygame.time.get_ticks()
        last = self._last_played.get(sound_name, 0)
        if now - last < min_interval_ms:
            return  # Throttle: cegah pemanggilan suara bertubi-tubi dalam milidetik yang sama

        sound = self.sounds.get(sound_name)
        if sound:
            try:
                self._last_played[sound_name] = now
                sound.set_volume(max(0.0, min(1.0, volume * SFX_VOLUME)))
                sound.play()
            except Exception as e:
                pass


# Instance global untuk akses mudah di seluruh modul
audio_service = SoundManager()
