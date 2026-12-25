# Night Market Defender

## Cara menjalankan

1. Pasang [Python](https://www.python.org/downloads/) 3.10 atau lebih baru (centang **Add python.exe to PATH**).
2. Download project ini (tombol **Code > Download ZIP**, lalu ekstrak) atau `git clone`.
3. Buka terminal **di folder project**, lalu jalankan:

```
pip install -r requirements.txt
python main.py
```

Pertama kali bermain: pilih tab **DAFTAR**, isi username dan password (minimal 6 karakter).
Tanpa server, game berjalan offline dan progres hanya tersimpan di komputermu.

## Server bersama (opsional)

Untuk akun dan leaderboard bersama, satu orang menjalankan server:

```
python backend/server.py --host 0.0.0.0
```

Pemain lain membuat file `server.txt` di folder project berisi alamat yang dicetak server,
misalnya `http://192.168.1.5:8000` (harus satu jaringan).

## Untuk development

```
pip install -r requirements-dev.txt
```
