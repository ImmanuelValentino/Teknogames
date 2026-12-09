"""Build the browser version (HTML + WebAssembly) of the game into dist/web/.

    pip install pygbag soundfile
    python tools/convert_audio_to_ogg.py     # once, and after changing sounds
    python tools/build_web.py --server https://your-backend.example.com
    python tools/build_web.py                # no backend: username-only, progress in the browser only

Upload the content of dist/web/ (index.html, the .apk, favicon.png) to any static host
(itch.io as a zip, GitHub Pages, Netlify ...). Players need an internet connection because
pygbag loads its Python runtime from a CDN.

With --server the game talks to the backend (python backend/server.py) from the browser with
fetch(): real accounts, shared progress and the leaderboard. Progress is also kept in the browser's
localStorage, so the game still works when the server is down. Rules of the browser:
  * a page served over https:// may only call an https:// backend (mixed content is blocked);
  * the backend must be reachable from the players' browsers, not just from your computer.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_zip  # noqa: E402  (shares the list of private files that must never be shipped)

ROOT = make_zip.ROOT
APP_NAME = "NightMarketDefender"  # pygbag names the .apk after the folder
SKIP_PREFIXES = ("tools/", "backend/", "assets/artwork/")  # dev-only, not needed at runtime
SKIP_NAMES = {"storyboard.html", "requirements.txt"}


def runtime_files():
    for path, rel in make_zip.included_files():
        if rel.startswith(SKIP_PREFIXES) or rel in SKIP_NAMES or rel.endswith(".wav"):
            continue
        yield path, rel


def check_server(server):
    """Normalise the --server address and warn about the usual mistakes."""
    server = server.strip().rstrip("/")
    if not server.startswith(("http://", "https://")):
        sys.exit("--server harus diawali http:// atau https://")
    host = server.split("//", 1)[1].split("/")[0].split(":")[0]
    if host in ("127.0.0.1", "localhost", "::1"):
        print("PERINGATAN: 127.0.0.1/localhost = komputer pemain itu sendiri. Cocok hanya untuk mencoba di "
              "komputermu; pemain lain tidak akan menjangkau servermu.")
    elif host.startswith(("192.168.", "10.", "172.")):
        print("PERINGATAN: alamat jaringan lokal hanya terjangkau dari jaringan yang sama.")
    if server.startswith("http://"):
        print("PERINGATAN: bila halaman webnya dihosting lewat https:// (itch.io, GitHub Pages, Netlify), browser "
              "MEMBLOKIR backend http://. Pakai alamat https:// (mis. Cloudflare Tunnel atau hosting) untuk backend.")
    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--server", help="alamat backend yang ditanam di build, mis. https://nightmarket.example.com")
    parser.add_argument("--output", help="folder hasil (bawaan: dist/web)")
    args = parser.parse_args()
    server = check_server(args.server) if args.server else None

    missing_ogg = []
    for folder in ("assets/sfx", "assets/music"):
        for name in os.listdir(os.path.join(ROOT, folder)):
            if name.endswith(".wav") and not os.path.exists(os.path.join(ROOT, folder, name[:-4] + ".ogg")):
                missing_ogg.append(f"{folder}/{name}")
    if missing_ogg:
        sys.exit("Belum ada .ogg untuk: " + ", ".join(missing_ogg) + "\nJalankan: python tools/convert_audio_to_ogg.py")

    work = tempfile.mkdtemp(prefix="nm_web_")
    app = os.path.join(work, APP_NAME)
    try:
        count = 0
        for path, rel in runtime_files():
            dest = os.path.join(app, rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy(path, dest)
            count += 1
        if server:  # settings.py reads it at start-up, inside the .apk
            with open(os.path.join(app, "server.txt"), "w", encoding="utf-8") as f:
                f.write("# Alamat server Night Market Defender (satu baris).\n" + server + "\n")
        print(f"{count} file disalin ke folder build sementara; server: {server or '(tanpa backend)'}")

        result = subprocess.run([sys.executable, "-m", "pygbag", "--build", app])
        built = os.path.join(app, "build", "web")
        if result.returncode != 0 or not os.path.exists(os.path.join(built, "index.html")):
            sys.exit("Build gagal. Pastikan 'pip install pygbag' sudah dijalankan dan lihat pesan di atas.")

        out = os.path.abspath(args.output) if args.output else os.path.join(ROOT, "dist", "web")
        shutil.rmtree(out, ignore_errors=True)
        shutil.copytree(built, out)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    total = sum(os.path.getsize(os.path.join(out, f)) for f in os.listdir(out))
    print(f"\nSelesai: {out}  ({total / 1024 / 1024:.1f} MB)  | backend: {server or 'tidak ada'}")
    for f in sorted(os.listdir(out)):
        print("  ", f)
    print("\nCoba lokal:  python -m http.server 8080 --directory dist/web   lalu buka http://127.0.0.1:8080")


if __name__ == "__main__":
    main()
