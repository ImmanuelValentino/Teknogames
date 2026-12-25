"""Dev tool: writes an .ogg next to every .wav in assets/sfx and assets/music.

The web build (pygbag) refuses .wav, and the game prefers an .ogg when one exists (see audio.py).
Run it again after regenerating sounds with tools/generate_*_audio.py.

    pip install soundfile
    python tools/convert_audio_to_ogg.py
"""
import os
import sys

try:
    import soundfile as sf
except ImportError:
    sys.exit("Butuh paket 'soundfile':  pip install soundfile")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDERS = [os.path.join(ROOT, "assets", "sfx"), os.path.join(ROOT, "assets", "music")]


def main():
    made = skipped = 0
    before = after = 0
    for folder in FOLDERS:
        for name in sorted(os.listdir(folder)):
            if not name.lower().endswith(".wav"):
                continue
            src = os.path.join(folder, name)
            dst = os.path.splitext(src)[0] + ".ogg"
            if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
                skipped += 1
                continue
            data, rate = sf.read(src, dtype="float32", always_2d=False)
            sf.write(dst, data, rate, format="OGG", subtype="VORBIS")
            made += 1
            before += os.path.getsize(src)
            after += os.path.getsize(dst)
            print(f"{os.path.relpath(src, ROOT)} -> .ogg  ({os.path.getsize(src) // 1024} KB -> {os.path.getsize(dst) // 1024} KB)")
    print(f"selesai: {made} dikonversi, {skipped} sudah terbaru; {before / 1024 / 1024:.1f} MB -> {after / 1024 / 1024:.1f} MB")


if __name__ == "__main__":
    main()
