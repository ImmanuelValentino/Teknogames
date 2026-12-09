"""
=============================================================================
MECH PROTOCOL: OVERDRIVE - LOCALHOST SERVER & SQLITE3 DATABASE ENGINE
=============================================================================
Arsitektur Backend & Database:
1. Relational Database SQLite3 ('game_database.db'):
   - Tabel 'player_profile'   : Menyimpan saldo Nano-Coins, High Score, Total Kills,
                                Skin Aktif, dan preferensi Auto-Upgrade.
   - Tabel 'owned_skins'      : Menyimpan daftar skin kosmetik Mech yang dimiliki.
   - Tabel 'armory_upgrades'  : Menyimpan level upgrade permanen Hangar Armory.
   - Tabel 'quests_progress'  : Menyimpan progres & klaim Daily / Weekly Directives.
   - Tabel 'battle_history'   : Mencatat riwayat setiap sesi pertempuran (Match Logs).
2. Sinkronisasi Dua Arah Otomatis dengan 'save_data.json'.
3. Localhost HTTP & REST API Server (http://localhost:8080):
   - GET  /api/save     : Mengambil profil lengkap + riwayat battle_history dari SQLite.
   - POST /api/save     : Menyimpan perubahan profil, koin, skin, upgrade ke SQLite.
   - POST /api/run_log  : Mencatat log hasil pertempuran baru ke tabel battle_history.
   - GET  /api/history  : Mengambil 20 riwayat pertempuran terbaru dari SQLite.
=============================================================================
"""

from datetime import datetime
import http.server
import json
import os
import socketserver
import sqlite3
import sys
import webbrowser
from src.save_manager import save_service, SAVE_FILE

PORT = 8080
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "game_database.db")


class SQLiteGameDatabase:
    """Manajer Database Relasional SQLite3 untuk Mech Protocol: Overdrive."""

    def __init__(self, db_path: str = DB_FILE):
        self.db_path = db_path
        self._init_schema()
        self.sync_from_json_if_needed()

    def _get_conn(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self):
        with self._get_conn() as conn:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS player_profile (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    coins INTEGER NOT NULL DEFAULT 650,
                    high_score INTEGER NOT NULL DEFAULT 0,
                    total_kills INTEGER NOT NULL DEFAULT 0,
                    total_elites_killed INTEGER NOT NULL DEFAULT 0,
                    total_playtime_sec REAL NOT NULL DEFAULT 0.0,
                    equipped_skin TEXT NOT NULL DEFAULT 'default',
                    auto_upgrade_enabled INTEGER NOT NULL DEFAULT 0,
                    updated_at TEXT NOT NULL
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS owned_skins (
                    skin_id TEXT PRIMARY KEY,
                    unlocked_at TEXT NOT NULL
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS armory_upgrades (
                    upgrade_id TEXT PRIMARY KEY,
                    level INTEGER NOT NULL DEFAULT 0
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS quests_progress (
                    quest_id TEXT PRIMARY KEY,
                    quest_group TEXT NOT NULL,
                    title TEXT NOT NULL,
                    desc TEXT NOT NULL,
                    type TEXT NOT NULL,
                    target INTEGER NOT NULL,
                    progress INTEGER NOT NULL DEFAULT 0,
                    reward INTEGER NOT NULL,
                    claimed INTEGER NOT NULL DEFAULT 0
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS battle_history (
                    run_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    played_at TEXT NOT NULL,
                    mech_id TEXT NOT NULL,
                    sector_id TEXT NOT NULL,
                    level_reached INTEGER NOT NULL,
                    kills INTEGER NOT NULL,
                    elites_killed INTEGER NOT NULL,
                    coins_earned INTEGER NOT NULL,
                    time_survived INTEGER NOT NULL,
                    score INTEGER NOT NULL,
                    result TEXT NOT NULL
                )
            """)
            conn.commit()

    def sync_from_json_if_needed(self):
        """Inisialisasi tabel SQLite dari save_data.json jika database baru dibuat."""
        save_service.load()
        with self._get_conn() as conn:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) AS cnt FROM player_profile")
            if cur.fetchone()["cnt"] == 0:
                self.save_full_state(save_service.data)

    def save_full_state(self, data: dict):
        """Menyimpan state lengkap ke tabel-tabel SQLite dan menyinkronkannya ke save_data.json."""
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._get_conn() as conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO player_profile (
                    id, coins, high_score, total_kills, total_elites_killed,
                    total_playtime_sec, equipped_skin, auto_upgrade_enabled, updated_at
                ) VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    coins = excluded.coins,
                    high_score = excluded.high_score,
                    total_kills = excluded.total_kills,
                    total_elites_killed = excluded.total_elites_killed,
                    total_playtime_sec = excluded.total_playtime_sec,
                    equipped_skin = excluded.equipped_skin,
                    auto_upgrade_enabled = excluded.auto_upgrade_enabled,
                    updated_at = excluded.updated_at
            """, (
                int(data.get("coins", 650)),
                int(data.get("high_score", 0)),
                int(data.get("total_kills", 0)),
                int(data.get("total_elites_killed", 0)),
                float(data.get("total_playtime_sec", 0.0)),
                str(data.get("equipped_skin", "default")),
                1 if data.get("auto_upgrade_enabled", False) else 0,
                now_str
            ))

            # Simpan owned_skins
            for sk in data.get("owned_skins", ["default"]):
                cur.execute("""
                    INSERT OR IGNORE INTO owned_skins (skin_id, unlocked_at)
                    VALUES (?, ?)
                """, (str(sk), now_str))

            # Simpan armory_upgrades
            for upg_id, lvl in data.get("upgrades", {}).items():
                cur.execute("""
                    INSERT INTO armory_upgrades (upgrade_id, level)
                    VALUES (?, ?)
                    ON CONFLICT(upgrade_id) DO UPDATE SET level = excluded.level
                """, (str(upg_id), int(lvl)))

            # Simpan quests_progress
            for q in data.get("daily_quests", []):
                self._upsert_quest(cur, q, "daily")
            for q in data.get("weekly_quests", []):
                self._upsert_quest(cur, q, "weekly")

            conn.commit()

        # Sinkronkan juga ke save_data.json
        save_service.data.update(data)
        save_service.save()

    def _upsert_quest(self, cur, q: dict, group: str):
        cur.execute("""
            INSERT INTO quests_progress (
                quest_id, quest_group, title, desc, type, target, progress, reward, claimed
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(quest_id) DO UPDATE SET
                progress = excluded.progress,
                claimed = excluded.claimed
        """, (
            str(q.get("id")),
            group,
            str(q.get("title", "")),
            str(q.get("desc", "")),
            str(q.get("type", "")),
            int(q.get("target", 1)),
            int(q.get("progress", 0)),
            int(q.get("reward", 100)),
            1 if q.get("claimed", False) else 0
        ))

    def load_full_state(self) -> dict:
        """Membaca profil pemain, skin, upgrade, quest, dan riwayat pertempuran dari SQLite."""
        with self._get_conn() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM player_profile WHERE id = 1")
            prof = cur.fetchone()
            if not prof:
                return save_service.data

            cur.execute("SELECT skin_id FROM owned_skins")
            skins = [r["skin_id"] for r in cur.fetchall()] or ["default"]

            cur.execute("SELECT upgrade_id, level FROM armory_upgrades")
            upgrades = {r["upgrade_id"]: r["level"] for r in cur.fetchall()}

            cur.execute("SELECT * FROM quests_progress WHERE quest_group = 'daily'")
            daily = [
                {
                    "id": r["quest_id"], "title": r["title"], "desc": r["desc"],
                    "type": r["type"], "target": r["target"], "progress": r["progress"],
                    "reward": r["reward"], "claimed": bool(r["claimed"])
                }
                for r in cur.fetchall()
            ]

            cur.execute("SELECT * FROM quests_progress WHERE quest_group = 'weekly'")
            weekly = [
                {
                    "id": r["quest_id"], "title": r["title"], "desc": r["desc"],
                    "type": r["type"], "target": r["target"], "progress": r["progress"],
                    "reward": r["reward"], "claimed": bool(r["claimed"])
                }
                for r in cur.fetchall()
            ]

            history = self.get_recent_history(15)

            result = dict(save_service.data)
            result.update({
                "coins": prof["coins"],
                "high_score": prof["high_score"],
                "total_kills": prof["total_kills"],
                "total_elites_killed": prof["total_elites_killed"],
                "total_playtime_sec": prof["total_playtime_sec"],
                "equipped_skin": prof["equipped_skin"],
                "auto_upgrade_enabled": bool(prof["auto_upgrade_enabled"]),
                "owned_skins": skins,
                "upgrades": upgrades if upgrades else save_service.data.get("upgrades", {}),
                "daily_quests": daily if daily else save_service.data.get("daily_quests", []),
                "weekly_quests": weekly if weekly else save_service.data.get("weekly_quests", []),
                "battle_history": history,
                "db_engine": "SQLite3 (game_database.db)"
            })
            return result

    def insert_battle_log(self, log_data: dict) -> list:
        """Menambahkan 1 baris riwayat sesi pertempuran ke tabel SQLite battle_history."""
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._get_conn() as conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO battle_history (
                    played_at, mech_id, sector_id, level_reached,
                    kills, elites_killed, coins_earned, time_survived, score, result
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                now_str,
                str(log_data.get("mech_id", "VANGUARD-01")),
                str(log_data.get("sector_id", "SECTOR 01")),
                int(log_data.get("level_reached", 1)),
                int(log_data.get("kills", 0)),
                int(log_data.get("elites_killed", 0)),
                int(log_data.get("coins_earned", 0)),
                int(log_data.get("time_survived", 0)),
                int(log_data.get("score", 0)),
                str(log_data.get("result", "EXTRACTED"))
            ))
            conn.commit()
        return self.get_recent_history(15)

    def get_recent_history(self, limit: int = 15) -> list:
        with self._get_conn() as conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT * FROM battle_history
                ORDER BY run_id DESC
                LIMIT ?
            """, (limit,))
            return [dict(r) for r in cur.fetchall()]


db_engine = SQLiteGameDatabase()


class GameWebHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP Server Handler untuk Localhost dengan dukungan CORS & SQLite REST API."""

    def _send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")

    def do_OPTIONS(self):
        self.send_response(200)
        self._send_cors_headers()
        self.end_headers()

    def do_GET(self):
        if self.path == "/" or self.path == "":
            self.path = "/index.html"

        if self.path.startswith("/api/save"):
            state = db_engine.load_full_state()
            payload = json.dumps(state).encode("utf-8")
            self.send_response(200)
            self._send_cors_headers()
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if self.path.startswith("/api/history"):
            history = db_engine.get_recent_history(20)
            payload = json.dumps({"battle_history": history}).encode("utf-8")
            self.send_response(200)
            self._send_cors_headers()
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        return super().do_GET()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"

        if self.path.startswith("/api/save"):
            try:
                incoming = json.loads(raw_body)
                if isinstance(incoming, dict):
                    db_engine.save_full_state(incoming)
                resp = json.dumps({"status": "ok", "db": "sqlite3"}).encode("utf-8")
                self.send_response(200)
                self._send_cors_headers()
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(resp)
            except Exception as e:
                self.send_response(400)
                self._send_cors_headers()
                self.end_headers()
            return

        if self.path.startswith("/api/run_log"):
            try:
                incoming = json.loads(raw_body)
                history = db_engine.insert_battle_log(incoming if isinstance(incoming, dict) else {})
                resp = json.dumps({"status": "ok", "battle_history": history}).encode("utf-8")
                self.send_response(200)
                self._send_cors_headers()
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(resp)
            except Exception:
                self.send_response(400)
                self._send_cors_headers()
                self.end_headers()
            return

        self.send_response(404)
        self._send_cors_headers()
        self.end_headers()

    def log_message(self, format, *args):
        pass


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    port = PORT
    httpd = None
    for candidate in range(PORT, PORT + 15):
        try:
            socketserver.TCPServer.allow_reuse_address = True
            httpd = socketserver.TCPServer(("", candidate), GameWebHandler)
            port = candidate
            break
        except OSError:
            continue

    if httpd is None:
        print("[!] Port 8080 sedang digunakan.")
        return

    url = f"http://localhost:{port}"
    print("=" * 72)
    print(" MECH PROTOCOL: OVERDRIVE - LOCALHOST SERVER & SQLITE3 DB ACTIVE")
    print("=" * 72)
    print(f" -> Localhost URL   : {url}")
    print(f" -> SQLite Database : {os.path.abspath(DB_FILE)}")
    print(f" -> JSON Backup     : {os.path.abspath(SAVE_FILE)}")
    print(" -> Tekan [CTRL+C] di terminal untuk menghentikan server.")
    print("=" * 72)

    if "--no-browser" not in sys.argv:
        try:
            webbrowser.open(url)
        except Exception:
            pass

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[!] Server Localhost dihentikan.")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
