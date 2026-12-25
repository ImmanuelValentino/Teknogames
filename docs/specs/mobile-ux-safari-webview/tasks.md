# Daftar Tugas: Perbaikan Mobile UX & Kompatibilitas Safari iOS / In-App Webview

Referensi: `docs/specs/mobile-ux-safari-webview/spec.md`, `docs/specs/mobile-ux-safari-webview/plan.md`.

## Checklist Implementasi
- [x] **T1 — Responsivitas & Safari Fullscreen Fallback (`src/components/game/GameFrame.tsx`):** Perbesar tinggi kontainer iframe mobile memakai `dvh`, tambahkan `overscroll-contain touch-manipulation`, dan implementasikan CSS pseudo-fullscreen fallback untuk Safari iOS & Webview.
- [x] **T2 — Perbaikan Layout Mobile, Panduan Sentuh & Audio/Touch Tekno Tetris (`public/games/tetris/index.html`):** Cegah overflow `.arena`/`.side-col`, sesuaikan ukuran `nextCanvas`/`holdCanvas` dinamis di mobile agar 0 overlap dan papan lebih besar, tampilkan panduan kontrol sentuh di layar awal perangkat touch, serta perbaiki `touch-action`, `overscroll-behavior`, `AudioContext` unlock, dan `pointerdown` virtual buttons.
- [x] **T3 — Perbaikan Kompatibilitas Safari/Webview Tekno Memory (`public/games/tekno-memory/index.html`):** Bungkus seluruh `localStorage` & `AudioContext` dengan `try/catch`, perbaiki layout flex `#hud` + `#grid-container` (`100dvh`), tambahkan `touch-action: manipulation` & `overscroll-behavior: none`, dan hindari bug 3D `rotateY` Safari iOS.
- [x] **T4 — Build & Uji Mobile `390x844` di Chrome Terisolasi:** Jalankan `npx tsc --noEmit`, `npm run build`, lalu uji `/play/tetris` dan `/play/tekno-memory` pada viewport `390x844` di instance Chrome headless terisolasi (cek bounding box 0 overlap, ukuran papan Tetris, panduan sentuh, dan 0 pageerror).
- [x] **T5 — Release Gate:** Perbarui `../UPDATE.md`, `UPDATE.md`, `laporan.md`, `game-log.md`, dan lakukan `git commit`.
