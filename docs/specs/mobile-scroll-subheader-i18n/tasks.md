# Daftar Tugas — Perbaikan Scroll Mobile, Standarisasi Subheader & Konsistensi Bahasa (ID/EN)

Referensi: [spec.md](spec.md) | [plan.md](plan.md)

## Tahap 1 — Perbaikan Scroll Mobile & Audit 25 Game
- [x] **T1:** Perbaiki `public/games/tekno-chess/styles.css` agar menu/lobby dapat di-scroll vertikal dengan mulus di `360x800` (`overflow-y: auto`, `-webkit-overflow-scrolling: touch`, `touch-action: pan-y`), padding mobile ringkas, dan tombol CTA Mulai *sticky* di bawah menu.
- [x] **T2:** Perluas `#tg-mobile-viewport-fix` pada seluruh 25 file `public/games/*/index.html` ke `@media (max-height: 640px), (max-width: 640px)` dengan `overflow-y: auto; -webkit-overflow-scrolling: touch; touch-action: pan-y;` agar layar menu tidak terpotong di iframe mobile `360x800`.

## Tahap 2 — Standarisasi Subheader & Sinkronisasi Bahasa (ID/EN)
- [x] **T3:** Perbarui `src/lib/i18n/dictionaries.ts` (`Layar Penuh Lanskap`, `rotateHint` ID) dan `src/components/game/PlayPageView.tsx` (`aria-label` breadcrumb terlokalisasi).
- [x] **T4:** Lengkapi lokalisasi ID/EN penuh pada `public/games/tekno-chess/index.html` dan `public/games/tekno-chess/app.js` (`Papan Taktis` / `Tactical Board`, `Mudah / Taktis / Master`, `Kilat 3m / Cepat 10m`, `Urungkan`, `Obrolan Room`, placeholder & title HUD) agar 100% sinkron dengan `LANG_CHANGE` & `teknogame-lang`.
- [x] **T5:** Tambahkan sinkronisasi `LANG_CHANGE` & `teknogame-lang` pada `public/games/undercover/index.html` untuk header, subheader, judul mode, dan tombol menu utama.

## Tahap 3 — Build, Uji Browser Terisolasi & Release Gate
- [x] **T6:** Jalankan `npm run build` (`next build --webpack`) hingga sukses 100%.
- [x] **T7:** Jalankan uji Chrome headless terisolasi pada `360x800` dan `1920x1080` untuk memverifikasi scroll penuh `tekno-chess`, subheader seragam, dan sinkronisasi toggle `ID` <-> `EN` portal + iframe (0 error, 0 overflow, 0 emoji, AdSense utuh).
- [x] **T8:** Perbarui `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`, tandai selesai di `tasks.md`, dan jalankan `git commit`.

## Definition of Done
Seluruh tugas T1–T8 berstatus `[x]`, uji Chrome headless terisolasi lulus di `360x800` & `1920x1080`, `npm run build` sukses 100%, dan commit tercatat di Git.
