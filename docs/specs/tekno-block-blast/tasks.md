# Daftar Tugas Implementasi — Tekno Block Blast

Referensi: `docs/specs/tekno-block-blast/spec.md` & `docs/specs/tekno-block-blast/plan.md`.

- [x] **T1:** Bangun `public/games/tekno-block-blast/index.html` (single-file HTML5: papan 8x8 neon, Smart Piece Generator, Ghost Snap Preview, Line Clear Glow, Combo Streak, Classic & Stage Mode, Pointer Events + 60px touch offset + Tap-to-Place, Web Audio API synth, Auto-Save dual key, Backup/Restore Save Code `TBB-<base64>-<checksum>`, modal internal 0 `alert`/`prompt`, `postMessage`, `noindex` & AdSense).
- [x] **T2:** Uji sintaks JS, audit 0 emoji, dan uji logika Save Code (`TBB-...` valid/corrupt) serta aturan line-clear & Smart Piece Generator via Node self-check.
- [x] **T3:** Hasilkan thumbnail `600x400` (`preview.png` & `.webp`) di 4 jalur aset portal dan daftarkan `tekno-block-blast` di `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, dan `src/components/game/GameCard.tsx`.
- [x] **T4:** Perbarui `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, dan `laporan.md`, jalankan `npm run build` hingga sukses 100%, lalu lakukan `git commit`.

## Definisi Done
Seluruh checklist `[x]`, `npm run build` lulus 0 error TypeScript/ESLint, `out/play/tekno-block-blast.html` & `out/games/tekno-block-blast/index.html` terverifikasi, dan perubahan ter-commit bersih.
