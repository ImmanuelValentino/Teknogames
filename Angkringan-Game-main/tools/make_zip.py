"""Buat zip game yang siap dibagikan, tanpa file pribadi.

    python tools/make_zip.py --server http://192.168.1.5:8000
    python tools/make_zip.py                      # tanpa --server: pemain bermain offline / mengatur sendiri

Yang SENGAJA tidak ikut: backend/nightmarket.db (akun + hash password), save.json (progres lokal),
.claude/, __pycache__/, dist/ dan file zip. server.txt dibuat baru dari --server.
"""
import argparse
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOP = "NightMarketDefender"

SKIP_DIRS = {".claude", "__pycache__", ".git", ".venv", "venv", "dist", "node_modules", ".idea", ".vscode"}
SKIP_FILES = {"save.json", "server.txt", "nightmarket.db"}
SKIP_SUFFIXES = (".pyc", ".db", ".db-journal", ".db-wal", ".db-shm", ".zip", ".log")


def included_files():
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name in SKIP_FILES or name.endswith(SKIP_SUFFIXES):
                continue
            if name.endswith(".wav") and os.path.exists(os.path.join(folder, name[:-4] + ".ogg")):
                continue  # audio.py plays the smaller .ogg when it exists
            path = os.path.join(folder, name)
            yield path, os.path.relpath(path, ROOT).replace(os.sep, "/")


def instructions(server):
    where = (f"Game ini terhubung ke server:  {server}\n"
             "Akun, skor, dan leaderboard dipakai bersama semua pemain yang memakai server itu.\n"
             "Kalau server tidak menyala / tidak terjangkau, game tetap bisa dimainkan secara offline\n"
             "(progres hanya tersimpan di komputermu)."
             if server else
             "Zip ini tidak berisi alamat server, jadi game berjalan offline (progres hanya di komputermu).\n"
             "Untuk memakai server bersama, buat file bernama server.txt di folder ini berisi satu baris,\n"
             "misalnya:  http://192.168.1.5:8000")
    return f"""NIGHT MARKET DEFENDER

CARA MAIN
1. Pasang Python 3.10 atau lebih baru (python.org), centang "Add python to PATH".
2. Buka terminal di folder ini, lalu:
       pip install -r requirements.txt
       python main.py
3. Pertama kali: pilih tab DAFTAR, isi username dan password (minimal 6 karakter).
   Berikutnya cukup MASUK.

SERVER
{where}

MENJALANKAN SERVER SENDIRI (untuk yang jadi tuan rumah)
    python backend/server.py --host 0.0.0.0
Server mencetak alamat yang dipakai pemain lain di jaringan yang sama. Windows akan menanyakan izin
firewall: pilih Allow. Lalu tulis alamat itu di server.txt milik setiap pemain, atau buat zip baru:
    python tools/make_zip.py --server http://ALAMAT-ITU:8000
Server hanya bisa dijangkau selama komputer tuan rumah menyala dan server berjalan.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--server", help="alamat server yang ditanam di zip, mis. http://192.168.1.5:8000")
    parser.add_argument("--output", help="lokasi zip (bawaan: dist/NightMarketDefender.zip)")
    args = parser.parse_args()

    server = None
    if args.server:
        server = args.server.strip().rstrip("/")
        if not server.startswith(("http://", "https://")):
            sys.exit("--server harus diawali http:// atau https://")
        host = server.split("//", 1)[1].split("/")[0].split(":")[0]
        if host in ("127.0.0.1", "localhost", "::1"):
            print("PERINGATAN: 127.0.0.1/localhost artinya 'komputer pemain itu sendiri'. Pemain lain tidak akan "
                  "menjangkau servermu; pakai alamat jaringan (mis. http://192.168.x.x:8000) atau alamat publik.")
        if server.startswith("http://") and not (host.startswith(("192.168.", "10.", "172.")) or host in ("127.0.0.1", "localhost")):
            print("PERINGATAN: http:// ke alamat publik mengirim password tanpa enkripsi. Pakai https:// bila bisa.")

    output = args.output or os.path.join(ROOT, "dist", f"{TOP}.zip")
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    count = 0
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as zf:
        for path, rel in included_files():
            if os.path.abspath(path) == os.path.abspath(output):
                continue
            zf.write(path, f"{TOP}/{rel}")
            count += 1
        if server:
            zf.writestr(f"{TOP}/server.txt", "# Alamat server Night Market Defender (satu baris).\n" + server + "\n")
        zf.writestr(f"{TOP}/PETUNJUK.txt", instructions(server))
    print(f"{count} file -> {output}  ({os.path.getsize(output) / 1024 / 1024:.1f} MB)")
    print("Server di dalam zip:", server or "(tidak ada, game berjalan offline)")


if __name__ == "__main__":
    main()
