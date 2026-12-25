# Rencana Teknis — Anti-Repeat Word History pada Undercover

## 1. Sumber Kebenaran & Helper Bersama (`public/games/undercover/words-data.js`)
- Gunakan `id` unik yang sudah ada di `WORD_BANK` (`f1..f16`, `t1..t16`, `p1..p16`, `o1..o16`; total 64 pasang).
- Konstanta penyimpanan lokal: `USED_WORDS_STORAGE_KEY = 'teknogames_undercover_used_words'`.
- Tambah API bersama di `window.UndercoverWords`:
  - `getPoolForCategory(category)`
  - `loadUsedWordIds()` / `saveUsedWordIds(ids)`
  - `getPoolStats(category, extraUsedIds)` -> `{ remaining, total, usedInCategory }`
  - `resetUsedWordIds(category, extraUsedIds)` -> menghapus ID milik kategori aktif (atau seluruh ID jika `mixed`), menyimpan ke `localStorage`, dan mengembalikan array terbaru.
  - `pickRandomWordPair(category, extraUsedIds)` -> menyaring `pool` terhadap gabungan `loadUsedWordIds()` dan `extraUsedIds`; jika habis (`available.length === 0`), mereset ID khusus `pool` tersebut (`poolReset: true`), memilih pasangan acak baru, menambahkan `id` ke riwayat, menyimpan ke `localStorage`, dan mengembalikan `{ id, civilianWord, undercoverWord, usedWordIds, poolReset }`.

## 2. Integrasi Toast & Mode Offline/Online
- **`public/games/undercover/app.js`:** Tambah `showToast(message)` ringan (non-emoji, auto-hide 3.2s) dan `getLang()` di `window.UndercoverApp`.
- **`public/games/undercover/offline-engine.js`:**
  - Gunakan hasil `pickRandomWordPair(selectedCategory)`; tampilkan toast bila `poolReset === true`.
  - Perbarui indikator `#offlineWordRemainingLabel` saat buka setup, ganti kategori, mulai game, dan klik `#btnResetOfflineWords`.
- **`public/games/undercover/online-supabase.js`:**
  - Simpan `usedWordIds: window.UndercoverWords.loadUsedWordIds()` di `initialGameState` saat `createOnlineRoom()`.
  - Di `startOnlineGame()`: panggil `pickRandomWordPair(s.word_category || 'mixed', s.usedWordIds || [])`, simpan `s.usedWordIds = pair.usedWordIds` dan `s.words` ke `game_state`, serta tampilkan toast bila `pair.poolReset`.
  - Di `renderOnlineLobby()`: perbarui `#onlineWordRemainingLabel` dan sambungkan `#btnResetOnlineWords` (khusus Host) dengan `updateRoomStateAtomically`.
- **`public/games/undercover/index.html`:** Tambah baris ringkas indikator sisa kata + tombol sekunder `Reset Riwayat Kata` pada `#screenOnlineLobby` dan `#screenOfflineSetup`, serta dukung lokalisasi ID/EN di `#tg-undercover-i18n`.

## 3. Verifikasi
- Uji unit & simulasi 5+ ronde berturut-turut (Offline + Online state) dan skenario pool exhaustion (16/16 kategori `food` -> reset otomatis tanpa menghapus riwayat kategori `tech`) menggunakan Node.js + Chrome headless terisolasi.
- Jalankan `npm run build`, perbarui `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, lalu `git commit`.
