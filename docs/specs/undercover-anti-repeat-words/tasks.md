# Daftar Tugas — Anti-Repeat Word History pada Undercover

Referensi: [spec.md](spec.md) | [plan.md](plan.md)

- [x] **T1:** Implementasikan helper `loadUsedWordIds`, `saveUsedWordIds`, `getPoolStats`, `resetUsedWordIds`, dan `pickRandomWordPair` anti-repeat + auto-reset pool di `public/games/undercover/words-data.js`.
- [x] **T2:** Tambahkan `showToast` non-emoji di `public/games/undercover/app.js` dan hubungkan riwayat kata + toast pool reset di `offline-engine.js` serta `online-supabase.js` (`game_state.usedWordIds` + `localStorage`).
- [x] **T3:** Tambahkan indikator `Sisa Kata: X/Y` dan tombol sekunder `Reset Riwayat Kata` di `public/games/undercover/index.html` (Lobi Online Host & Offline Setup) beserta dukungan i18n ID/EN.
- [x] **T4:** Jalankan pengujian otomatis 5+ ronde berturut-turut (Offline & Online) serta kondisi pool kata habis + uji halaman di Chrome headless terisolasi.
- [x] **T5:** Perbarui `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, jalankan `npm run build`, dan `git commit`.

## Definition of Done
Seluruh tugas T1–T5 berstatus `[x]`, uji anti-repeat & pool exhaustion lulus 100%, `npm run build` sukses, dan commit tercatat di Git.
