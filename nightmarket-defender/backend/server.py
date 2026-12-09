"""Backend Night Market Defender — hanya library standar Python (tanpa pip install).

Jalankan:  python backend/server.py [--host 127.0.0.1] [--port 8000]

Endpoint (JSON). Yang bertanda * butuh header  Authorization: Bearer <token>:
  GET  /health
  POST /register             {"username","password"}  -> {"token","user"}; juga untuk mengklaim akun lama tanpa password
  POST /login                {"username","password"}  -> {"token","user"}
  POST /logout            *  -> mencabut token
  GET  /users/<username>  *  hanya pemilik akun
  PUT  /users/<username>  *  hanya pemilik akun; {"coins","high_score","progress_level","unlocked_recipes"}
  GET  /leaderboard?limit=10 (publik)

Password disimpan sebagai hash scrypt (salt acak per akun); token sesi disimpan
sebagai hash SHA-256 dan berlaku 30 hari. Gunakan HTTPS (reverse proxy) bila server dibuka ke jaringan.
"""
import argparse
import hashlib
import hmac
import json
import os
import re
import secrets
import socket
import sqlite3
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

DB_PATH = os.environ.get(
    "NIGHTMARKET_DB", os.path.join(os.path.dirname(os.path.abspath(__file__)), "nightmarket.db")
)
MAX_BODY = 8 * 1024
MAX_LEVEL = 4
USERNAME_RE = re.compile(r"^[^\x00-\x1f\x7f]{1,16}$")
PASSWORD_MIN, PASSWORD_MAX = 6, 64
SESSION_TTL = 30 * 24 * 3600          # detik
SCRYPT_N, SCRYPT_R, SCRYPT_P = 2**14, 8, 1
MAX_FAILS, FAIL_WINDOW = 5, 300       # 5 salah dalam 5 menit -> akun+IP itu dikunci sementara

_db_lock = threading.Lock()
_fail_lock = threading.Lock()
_fails = {}  # (ip, username) -> [waktu gagal, ...]


# ---------- password ----------
def hash_password(password):
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P, dklen=32)
    return f"scrypt${SCRYPT_N}${SCRYPT_R}${SCRYPT_P}${salt.hex()}${digest.hex()}"


def verify_password(password, stored):
    try:
        scheme, n, r, p, salt, digest = stored.split("$")
        if scheme != "scrypt":
            return False
        got = hashlib.scrypt(password.encode("utf-8"), salt=bytes.fromhex(salt), n=int(n), r=int(r), p=int(p), dklen=32)
        return hmac.compare_digest(got, bytes.fromhex(digest))
    except (ValueError, TypeError):
        return False


DUMMY_HASH = hash_password("dummy-password")  # agar login nama tak dikenal secepat nama dikenal


# ---------- database ----------
def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn):
    conn.execute(
        """CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            progress_level INTEGER NOT NULL DEFAULT 1,
            high_score INTEGER NOT NULL DEFAULT 0,
            coins INTEGER NOT NULL DEFAULT 0,
            unlocked_recipes TEXT NOT NULL DEFAULT '[]',
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            password_hash TEXT
        )"""
    )
    # database dari versi tanpa password: tambahkan kolomnya; akun lama menunggu diklaim (hash NULL)
    columns = {row["name"] for row in conn.execute("PRAGMA table_info(users)")}
    if "password_hash" not in columns:
        conn.execute("ALTER TABLE users ADD COLUMN password_hash TEXT")
    conn.execute(
        """CREATE TABLE IF NOT EXISTS sessions (
            token_hash TEXT PRIMARY KEY,
            username TEXT NOT NULL,
            expires_at REAL NOT NULL
        )"""
    )
    conn.commit()


def row_to_user(row):
    return {
        "progress_level": row["progress_level"],
        "high_score": row["high_score"],
        "coins": row["coins"],
        "unlocked_recipes": json.loads(row["unlocked_recipes"]),
    }


def token_hash(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


# ---------- validasi ----------
def valid_username(name):
    return isinstance(name, str) and name == name.strip() and bool(USERNAME_RE.match(name))


def valid_password(password):
    return isinstance(password, str) and PASSWORD_MIN <= len(password) <= PASSWORD_MAX


def as_int(value, lo, hi=None):
    if isinstance(value, bool) or not isinstance(value, int) or value < lo:
        raise ValueError
    if hi is not None and value > hi:
        raise ValueError
    return value


class ApiError(Exception):
    def __init__(self, status, message, code=None):
        super().__init__(message)
        self.status = status
        self.message = message
        self.code = code


# ---------- pembatas percobaan login ----------
def _recent_fails(key, now):
    return [t for t in _fails.get(key, []) if now - t < FAIL_WINDOW]


def check_not_locked(key):
    now = time.time()
    with _fail_lock:
        recent = _recent_fails(key, now)
        if recent:
            _fails[key] = recent
        else:
            _fails.pop(key, None)
        if len(recent) >= MAX_FAILS:
            wait = int(FAIL_WINDOW - (now - recent[0])) + 1
            raise ApiError(429, f"Terlalu banyak percobaan. Coba lagi dalam {wait} detik", "rate_limited")


def record_fail(key):
    now = time.time()
    with _fail_lock:
        if len(_fails) > 5000:  # jaga memori
            for k in [k for k in _fails if not _recent_fails(k, now)]:
                del _fails[k]
        _fails.setdefault(key, []).append(now)


def clear_fails(key):
    with _fail_lock:
        _fails.pop(key, None)


class Handler(BaseHTTPRequestHandler):
    server_version = "NightMarketBackend/2.0"
    conn = None  # diisi saat startup

    # ---------- plumbing ----------
    def _send(self, status, payload):
        # 204 (answer to a browser's CORS preflight) must not carry a body
        body = b"" if status == 204 else json.dumps(payload).encode("utf-8")
        self.send_response(status)
        if body:
            self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        # the web build runs on another origin; auth is a bearer token (no cookies), so "*" is safe
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Access-Control-Max-Age", "600")
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _read_json(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise ApiError(400, "Content-Length tidak valid")
        if length <= 0 or length > MAX_BODY:
            raise ApiError(400, "Body kosong atau terlalu besar")
        try:
            data = json.loads(self.rfile.read(length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise ApiError(400, "Body bukan JSON valid")
        if not isinstance(data, dict):
            raise ApiError(400, "Body harus berupa objek JSON")
        return data

    def _dispatch(self, method):
        try:
            url = urlparse(self.path)
            path = url.path.rstrip("/") or "/"
            if method == "GET" and path == "/health":
                return self._send(200, {"status": "ok"})
            if method == "POST" and path == "/register":
                return self._register()
            if method == "POST" and path == "/login":
                return self._login()
            if method == "POST" and path == "/logout":
                return self._logout()
            if method == "GET" and path == "/leaderboard":
                return self._leaderboard(parse_qs(url.query))
            m = re.fullmatch(r"/users/([^/]+)", path)
            if m:
                name = unquote(m.group(1))
                if method == "GET":
                    return self._get_user(name)
                if method == "PUT":
                    return self._update_user(name)
            raise ApiError(404, "Endpoint tidak ditemukan")
        except ApiError as e:
            payload = {"error": e.message}
            if e.code:
                payload["code"] = e.code
            self._send(e.status, payload)
        except Exception:
            self._send(500, {"error": "Kesalahan server"})

    def do_GET(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")

    def do_PUT(self):
        self._dispatch("PUT")

    def do_OPTIONS(self):
        self._send(204, {})

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))

    # ---------- helper ----------
    def _fetch(self, name):
        return self.conn.execute("SELECT * FROM users WHERE username = ?", (name,)).fetchone()

    def _credentials(self):
        data = self._read_json()
        name, password = data.get("username"), data.get("password")
        if not valid_username(name):
            raise ApiError(400, "Username harus 1-16 karakter tanpa spasi di ujung", "bad_username")
        if not valid_password(password):
            raise ApiError(400, f"Password harus {PASSWORD_MIN}-{PASSWORD_MAX} karakter", "bad_password")
        return name, password

    def _new_session(self, name):
        token = secrets.token_urlsafe(32)
        now = time.time()
        with _db_lock:
            self.conn.execute("DELETE FROM sessions WHERE expires_at < ?", (now,))
            self.conn.execute(
                "INSERT INTO sessions (token_hash, username, expires_at) VALUES (?, ?, ?)",
                (token_hash(token), name, now + SESSION_TTL),
            )
            self.conn.commit()
        return token

    def _bearer(self):
        header = self.headers.get("Authorization", "")
        if not header.startswith("Bearer ") or len(header) > 200:
            raise ApiError(401, "Perlu login", "auth_required")
        return header[7:].strip()

    def _auth(self):
        """Username pemilik token yang valid, atau 401."""
        token = self._bearer()
        with _db_lock:
            row = self.conn.execute(
                "SELECT username FROM sessions WHERE token_hash = ? AND expires_at > ?",
                (token_hash(token), time.time()),
            ).fetchone()
        if row is None:
            raise ApiError(401, "Sesi tidak valid atau kedaluwarsa. Silakan login lagi", "auth_required")
        return row["username"]

    def _require_owner(self, name):
        if self._auth() != name:
            raise ApiError(403, "Bukan akun kamu", "forbidden")

    # ---------- handlers ----------
    def _register(self):
        name, password = self._credentials()
        new_hash = hash_password(password)  # mahal: dihitung di luar kunci database
        with _db_lock:
            row = self._fetch(name)
            if row is None:
                self.conn.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (name, new_hash))
            elif row["password_hash"] is None:  # akun lama dari versi tanpa password: diklaim, datanya tetap
                self.conn.execute("UPDATE users SET password_hash = ? WHERE username = ?", (new_hash, name))
            else:
                raise ApiError(409, "Username sudah dipakai", "username_taken")
            self.conn.commit()
            row = self._fetch(name)
        self._send(201, {"token": self._new_session(name), "user": row_to_user(row)})

    def _login(self):
        name, password = self._credentials()
        key = (self.client_address[0], name)
        check_not_locked(key)
        with _db_lock:
            row = self._fetch(name)
        stored = row["password_hash"] if row else None
        if row is not None and stored is None:
            raise ApiError(403, "Akun ini belum punya password. Pilih DAFTAR untuk mengklaimnya", "unclaimed")
        ok = verify_password(password, stored or DUMMY_HASH)
        if row is None or not ok:
            record_fail(key)
            raise ApiError(401, "Username atau password salah", "bad_credentials")
        clear_fails(key)
        self._send(200, {"token": self._new_session(name), "user": row_to_user(row)})

    def _logout(self):
        token = self._bearer()
        with _db_lock:
            self.conn.execute("DELETE FROM sessions WHERE token_hash = ?", (token_hash(token),))
            self.conn.commit()
        self._send(200, {"ok": True})

    def _get_user(self, name):
        self._require_owner(name)
        with _db_lock:
            row = self._fetch(name)
        if row is None:
            raise ApiError(404, "User tidak ditemukan")
        self._send(200, row_to_user(row))

    def _update_user(self, name):
        self._require_owner(name)
        data = self._read_json()
        try:
            coins = as_int(data["coins"], 0) if "coins" in data else None
            score = as_int(data["high_score"], 0) if "high_score" in data else None
            level = as_int(data["progress_level"], 1, MAX_LEVEL) if "progress_level" in data else None
            recipes = data.get("unlocked_recipes")
            if recipes is not None and not (
                isinstance(recipes, list) and len(recipes) <= 100 and all(isinstance(r, str) and len(r) <= 64 for r in recipes)
            ):
                raise ValueError
        except ValueError:
            raise ApiError(400, "Nilai field tidak valid")
        with _db_lock:
            row = self._fetch(name)
            if row is None:
                raise ApiError(404, "User tidak ditemukan")
            # skor tertinggi & progress hanya boleh naik; coins boleh turun (belanja upgrade)
            new = {
                "coins": row["coins"] if coins is None else coins,
                "high_score": row["high_score"] if score is None else max(row["high_score"], score),
                "progress_level": row["progress_level"] if level is None else max(row["progress_level"], level),
                "unlocked_recipes": row["unlocked_recipes"] if recipes is None else json.dumps(recipes),
            }
            self.conn.execute(
                """UPDATE users SET coins=?, high_score=?, progress_level=?, unlocked_recipes=?,
                   updated_at=CURRENT_TIMESTAMP WHERE username=?""",
                (new["coins"], new["high_score"], new["progress_level"], new["unlocked_recipes"], name),
            )
            self.conn.commit()
            row = self._fetch(name)
        self._send(200, row_to_user(row))

    def _leaderboard(self, query):
        try:
            limit = int(query.get("limit", ["10"])[0])
        except ValueError:
            raise ApiError(400, "limit harus angka")
        limit = max(1, min(limit, 100))
        with _db_lock:
            rows = self.conn.execute(
                "SELECT username, high_score FROM users WHERE high_score > 0 "
                "ORDER BY high_score DESC, updated_at ASC LIMIT ?",
                (limit,),
            ).fetchall()
        self._send(200, [{"rank": i + 1, "username": r["username"], "high_score": r["high_score"]} for i, r in enumerate(rows)])


def make_server(host, port):
    conn = get_db()
    init_db(conn)
    Handler.conn = conn
    return ThreadingHTTPServer((host, port), Handler)


def lan_ip():
    """Alamat komputer ini di jaringan lokal (Wi-Fi/LAN), atau None. Tidak ada data yang dikirim."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("10.255.255.255", 1))
        return sock.getsockname()[0]
    except OSError:
        return None
    finally:
        sock.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1",
                        help="127.0.0.1 = hanya komputer ini; 0.0.0.0 = bisa dijangkau pemain lain di jaringan")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = make_server(args.host, args.port)
    print(f"Night Market backend di http://{args.host}:{args.port}  (db: {DB_PATH})")
    if args.host in ("0.0.0.0", "::"):
        ip = lan_ip()
        if ip:
            print(f"Pemain lain di jaringan yang sama memakai alamat:  http://{ip}:{args.port}")
        print("Windows mungkin menanyakan izin firewall: pilih 'Allow' (jaringan privat).")
        print("Peringatan: lalu lintas HTTP biasa tidak terenkripsi; pakai hanya di jaringan tepercaya.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
