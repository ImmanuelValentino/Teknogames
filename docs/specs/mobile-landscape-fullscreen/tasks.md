# Daftar Tugas — Responsivitas Mobile & Landscape Fullscreen

Referensi: [spec.md](spec.md) | [plan.md](plan.md)

## Tahap 1 — Portal Types, Data & i18n
- [x] **T1:** Tambahkan `preferredOrientation?: "landscape" | "portrait" | "any"` pada `src/types/game.ts` dan tandai 15 game berorientasi `landscape` di `src/lib/games-data.ts`.
- [x] **T2:** Tambahkan key lokalisasi ID & EN untuk Landscape Fullscreen, tombol Keluar singkat, dan petunjuk rotasi di `src/lib/i18n/dictionaries.ts`.

## Tahap 2 — Dual-Layer Fullscreen & Responsivitas Halaman Bermain
- [x] **T3:** Implementasikan Dual-Layer Fullscreen (Native API + CSS Viewport Fallback), tombol Landscape Fullscreen + `screen.orientation.lock/unlock`, banner petunjuk rotasi non-emoji, floating controls aman safe-area, serta perbaikan tinggi & wrap kontrol mobile di `src/components/game/GameFrame.tsx`.
- [x] **T4:** Perbaiki responsivitas mobile (anti-overflow `360px`) pada `src/components/game/PlayPageView.tsx` dan tambahkan utilitas viewport/touch di `src/app/globals.css`.

## Tahap 3 — Audit & Penyesuaian Seluruh Game (`public/games/*`)
- [x] **T5:** Seragamkan `<meta name="viewport" ... viewport-fit=cover>`, tambahkan CSS scroll modal/menu pada tinggi pendek (`max-height: 500px`), dan tambahkan handler `orientationchange` -> `resize` pada seluruh 25 file `public/games/*/index.html`.
- [x] **T6:** Verifikasi secara otomatis bahwa seluruh 25 file `public/games/*/index.html` memiliki 1 tag viewport standar, 0 emoji baru, dan tag AdSense/`noindex` tetap utuh.

## Tahap 4 — Build, Uji Browser Terisolasi & Release Gate
- [x] **T7:** Jalankan `npm run build` (`next build --webpack`) hingga sukses 100% tanpa error TypeScript/ESLint.
- [x] **T8:** Jalankan pengujian Chrome headless terisolasi (`--user-data-dir` terpisah) pada viewport `360x800`, `800x360`, `844x390`, dan `1920x1080` untuk `/play/angkringan-game`, `/play/smash-badminton`, `/play/tekno-chess`, `/play/tekno-block-blast`, dan `/play/werewolf` (uji masuk/keluar Landscape Fullscreen, 0 console error, 0 overflow, 0 emoji, AdSense utuh).
- [x] **T9:** Perbarui `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`, dan tandai selesai di `tasks.md`.
- [x] **T10:** Jalankan `git add .` dan `git commit` dengan pesan konvensional.

## Definition of Done
Seluruh tugas T1–T10 berstatus `[x]`, uji Chrome terisolasi lulus di 4 viewport, `npm run build` sukses 100%, dan perubahan tercatat di Git.
