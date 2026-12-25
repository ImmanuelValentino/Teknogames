import asyncio
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import namedtuple

from settings import API_RETRY_AFTER, API_TIMEOUT, API_URL, SAVE_FILE

IS_WEB = sys.platform == "emscripten"
API_URL = os.environ.get("NIGHTMARKET_API", API_URL).rstrip("/")

PASSWORD_MIN, PASSWORD_MAX = 6, 64  # harus sama dengan backend/server.py

_default_user = {
    "progress_level": 1,
    "high_score": 0,
    "coins": 0,
    "unlocked_recipes": [],
}

# On web builds the save file lives in the browser's localStorage (see _web_storage);
# this dict is the in-memory copy, and the only copy if localStorage is blocked.
_web_store = {}

# ---------------- Backend (HTTP) ----------------
# Backend dipakai bila terjangkau; kalau tidak, game tetap jalan memakai penyimpanan lokal (mode offline).
# Semua permintaan jaringan async supaya layar game tidak membeku: di desktop berjalan di thread
# (urllib), di browser lewat fetch() milik JavaScript. Fungsi tanpa akhiran _async di bawah hanya
# pembungkus sinkron (asyncio.run) untuk skrip/tes; jangan dipanggil dari dalam loop game.
_api_down_until = 0.0
_session = {"username": None, "token": None}  # hanya di memori; password & token tidak pernah ditulis ke disk


def _api_enabled():
    return bool(API_URL) and time.monotonic() >= _api_down_until


def _request_blocking(method, path, body, token):
    """Desktop: satu permintaan HTTP (jalan di thread). (status, data); (None, None) bila tak terjangkau."""
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(API_URL + path, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=API_TIMEOUT) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:  # server hidup tapi menolak; bukan "tak terjangkau"
        try:
            return e.code, json.loads(e.read())
        except (ValueError, OSError):
            return e.code, {}
    except (urllib.error.URLError, OSError, ValueError):
        return None, None


# A JavaScript generator, driven by platform.jsiter: it yields while fetch() is pending and finally
# yields {status, text}. status 0 = network error, CORS refusal or timeout. Nothing is logged: bodies
# carry passwords. (pygbag's own aio.fetch cannot send headers and prints every request body.)
_FETCH_JS = """
window.NMFetch = function * (method, url, body, token, timeoutMs) {
    var out = {done: false, status: 0, text: ''};
    var headers = {'Accept': 'application/json'};
    if (body !== '') { headers['Content-Type'] = 'application/json'; }
    if (token !== '') { headers['Authorization'] = 'Bearer ' + token; }
    var ctrl = new AbortController();
    var timer = setTimeout(function () { ctrl.abort(); }, timeoutMs);
    var opts = {method: method, headers: headers, signal: ctrl.signal};
    if (body !== '') { opts.body = body; }
    fetch(url, opts).then(function (r) {
        return r.text().then(function (t) { out.status = r.status; out.text = t; });
    }).catch(function (e) {
        out.status = 0;
    }).finally(function () {
        clearTimeout(timer);
        out.done = true;
    });
    while (!out.done) { yield; }
    yield JSON.stringify({status: out.status, text: out.text});
};
"""
_js_ready = False


async def _request_web(method, path, body, token):
    """Browser (pygbag): the same request through fetch(). (status, data); (None, None) if unreachable."""
    global _js_ready
    try:
        import platform  # pygbag's replacement of the stdlib module: has .window and .jsiter
        if not _js_ready:
            platform.window.eval(_FETCH_JS)
            _js_ready = True
        raw = await platform.jsiter(platform.window.NMFetch(
            method, API_URL + path, json.dumps(body) if body is not None else "", token or "",
            int(API_TIMEOUT * 1000)))
        reply = json.loads(str(raw))
    except Exception:
        return None, None
    status = reply.get("status") or 0
    if not status:
        return None, None
    try:
        data = json.loads(reply.get("text") or "{}")
    except ValueError:
        data = {}
    return status, data


async def _request(method, path, body=None, token=None):
    """(status, data) from the backend; (None, None) if it is switched off or unreachable.
    After a failure the backend is not tried again for API_RETRY_AFTER seconds."""
    global _api_down_until
    if not _api_enabled():
        return None, None
    if IS_WEB:
        status, data = await _request_web(method, path, body, token)
    else:
        status, data = await asyncio.to_thread(_request_blocking, method, path, body, token)
    if status is None:
        _api_down_until = time.monotonic() + API_RETRY_AFTER
    return status, data


def _user_path(username):
    return "/users/" + urllib.parse.quote(username, safe="")


def _token_for(username):
    return _session["token"] if _session["username"] == username else None


# ---------------- Penyimpanan lokal ----------------
WEB_KEY = "nightmarket_save"  # localStorage key of the whole save file (all local profiles)
_web_loaded = False


def _web_storage():
    """The browser's localStorage when running under pygbag, else None (desktop, or storage blocked)."""
    try:
        from platform import window  # only exists in pygbag's replacement of the stdlib module
        return window.localStorage
    except Exception:
        return None


def _web_read():
    """Fill _web_store once from localStorage so progress survives a page reload."""
    global _web_loaded
    if _web_loaded:
        return
    _web_loaded = True
    store = _web_storage()
    if store is None:
        return
    try:
        raw = store.getItem(WEB_KEY)
        saved = json.loads(str(raw)) if raw else None
        if isinstance(saved, dict):
            _web_store.update(saved)
    except Exception:
        pass  # unreadable or blocked: start from an empty save, as before


def _load_all():
    if IS_WEB:
        _web_read()
        return _web_store
    if not os.path.exists(SAVE_FILE):
        return {}
    try:
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def _save_all(data):
    if IS_WEB:
        # _load_all() hands out _web_store itself on web; clearing it first would wipe `data` too
        if data is not _web_store:
            _web_store.clear()
            _web_store.update(data)
        store = _web_storage()
        if store is not None:
            try:
                store.setItem(WEB_KEY, json.dumps(_web_store))
            except Exception:
                pass  # quota exceeded or storage blocked: the in-memory copy still works this session
        return
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(data, f, indent=2)
    except OSError:
        pass


def _public(user):
    """The user without its local password hash: what the game sees and what is sent to a server."""
    return {k: v for k, v in user.items() if k != "password"}


def _hash_password(password, salt):
    # plain sha256 rounds: hashlib.scrypt/pbkdf2 are not available in every browser build of Python
    digest = salt + password.encode("utf-8")
    for _ in range(10000):
        digest = hashlib.sha256(salt + digest).digest()
    return salt.hex() + "$" + digest.hex()


def _authenticate_local(username, password, register):
    """No backend at all (web build on a static host): the account lives in this device's save only.
    It keeps players apart; it is not real security, the save can be edited or deleted."""
    data = _load_all()
    user = data.get(username)
    stored = (user or {}).get("password")
    if register:
        if stored:
            return AuthResult(None, _ERRORS["username_taken"], False)
        user = dict(user or _default_user)  # a profile from before passwords keeps its progress
        user["password"] = _hash_password(password, os.urandom(16))
        data[username] = user
        _save_all(data)
    elif user is None:
        return AuthResult(None, "Akun belum ada. Pilih DAFTAR dulu", False)
    elif not stored:
        return AuthResult(None, _ERRORS["unclaimed"], False)
    elif _hash_password(password, bytes.fromhex(stored.split("$")[0])) != stored:
        return AuthResult(None, _ERRORS["bad_credentials"], False)
    return AuthResult(_public(user), None, False)


def _store_local(username, user):
    data = _load_all()
    data[username] = dict(user)
    _save_all(data)


def _merged(local, remote):
    """remote with the larger of each counter. High score, level progress and saved coins only ever
    grow, so the larger value is always the newer one (also after progress made while offline)."""
    merged = dict(remote)
    for field in ("high_score", "progress_level", "coins"):
        merged[field] = max(remote.get(field, 0), (local or {}).get(field, 0))
    return merged


# ---------------- Login / daftar ----------------
# user: data akun (dict) atau None bila gagal; error: pesan untuk pemain atau None;
# online: True bila diverifikasi server, False bila bermain offline dari penyimpanan lokal.
AuthResult = namedtuple("AuthResult", "user error online")

_ERRORS = {
    "bad_credentials": "Username atau password salah",
    "unclaimed": "Akun lama belum punya password. Pilih DAFTAR untuk mengklaimnya",
    "username_taken": "Username sudah dipakai",
}


def backend_configured():
    """False bila backend dimatikan (API_URL kosong): akun hanya tersimpan di perangkat ini."""
    return bool(API_URL)


def validate_credentials(username, password):
    """Pesan kesalahan untuk isian yang jelas tidak valid, atau None. Dicek sebelum menghubungi server."""
    if not username.strip():
        return "Username wajib diisi"
    if len(password) < PASSWORD_MIN:
        return f"Password minimal {PASSWORD_MIN} karakter"
    if len(password) > PASSWORD_MAX:
        return f"Password maksimal {PASSWORD_MAX} karakter"
    return None


def _local_profile(username):
    data = _load_all()
    if username not in data:
        data[username] = dict(_default_user)
        _save_all(data)
    return _public(data[username])


async def authenticate_async(username, password, register=False):
    """Masuk (atau daftar) ke akun. Bila server tak terjangkau, lanjut offline dengan data lokal."""
    username = username.strip()
    error = validate_credentials(username, password)
    if error:
        return AuthResult(None, error, False)
    if not backend_configured():
        return _authenticate_local(username, password, register)

    _session.update(username=None, token=None)
    status, data = await _request("POST", "/register" if register else "/login",
                                  {"username": username, "password": password})
    if status is None:
        return AuthResult(_local_profile(username), None, False)
    if status not in (200, 201):
        message = _ERRORS.get((data or {}).get("code")) or (data or {}).get("error") or "Gagal masuk, coba lagi"
        return AuthResult(None, message, False)

    token, remote = data["token"], data["user"]
    _session.update(username=username, token=token)
    # progress made offline must not be lost: keep the larger counters, and tell the server if they are ahead
    local = _load_all().get(username)
    user = _merged(local, remote)
    if user != remote:
        status, pushed = await _request("PUT", _user_path(username), user, token)
        if status == 200:
            user = pushed
    _store_local(username, user)
    return AuthResult(dict(user), None, True)


def clear_session():
    """Forget the login. Returns the old token so the caller can revoke it on the server."""
    token = _session["token"]
    _session.update(username=None, token=None)
    return token


async def revoke_token(token):
    """Best effort: the token also expires by itself."""
    if token:
        await _request("POST", "/logout", token=token)


# ---------------- Data akun ----------------
def update_user_local(username, **fields):
    """Save fields to the local save file right away and return the user."""
    data = _load_all()
    user = data.get(username, dict(_default_user))
    user.update(fields)
    data[username] = user
    _save_all(data)
    return _public(user)


def push_user(username):
    """Snapshot the user's token and data now, and return a coroutine that sends them to the server
    (await it, or spawn it as a task). The whole user is sent, not just what changed, so changes made
    while the server was down catch up. The coroutine returns the server's copy, or None."""
    return _push(username, _token_for(username), _public(_load_all().get(username, _default_user)))


async def _push(username, token, user):
    if not token:
        return None
    status, remote = await _request("PUT", _user_path(username), user, token)
    if status == 200:
        merged = _merged(_load_all().get(username), remote)
        _store_local(username, merged)
        return merged
    if status == 401 and _session["token"] == token:  # session expired: keep saving locally until the next login
        clear_session()
    return None


async def update_user_async(username, **fields):
    user = update_user_local(username, **fields)
    return await push_user(username) or user


async def get_user_async(username):
    token = _token_for(username)
    if token:
        status, remote = await _request("GET", _user_path(username), token=token)
        if status == 200:
            return dict(remote)
    return _public(_load_all().get(username, _default_user))


async def get_leaderboard_async(limit=10):
    """Daftar [{rank, username, high_score}]; None bila backend tak terjangkau."""
    status, data = await _request("GET", f"/leaderboard?limit={int(limit)}")
    return data if status == 200 else None


# ---------------- Pembungkus sinkron (skrip & tes; bukan untuk dipanggil dari loop game) ----------------
def authenticate(username, password, register=False):
    return asyncio.run(authenticate_async(username, password, register))


def update_user(username, **fields):
    return asyncio.run(update_user_async(username, **fields))


def get_user(username):
    return asyncio.run(get_user_async(username))


def get_leaderboard(limit=10):
    return asyncio.run(get_leaderboard_async(limit))


def logout():
    asyncio.run(revoke_token(clear_session()))
