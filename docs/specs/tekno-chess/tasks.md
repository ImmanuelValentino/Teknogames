# Daftar Tugas Implementasi — Tekno Chess

Referensi: `docs/specs/tekno-chess/spec.md` & `docs/specs/tekno-chess/plan.md`.

- [x] **T1:** Buat `config.js`, `svg-pieces.js` (12 bidak Staunton SVG + ikon UI SVG), `audio.js` (Web Audio synth + mute), dan `supabase-chess-schema.sql`.
- [x] **T2:** Bangun `chess-engine.js` (aturan catur penuh, FEN, SAN, rokade, en passant, promosi, deteksi skakmat & semua kondisi seri) dan uji via Node self-check (perft/fen/special moves).
- [x] **T3:** Bangun `ai-engine.js` (Minimax + Alpha-Beta Pruning + PST + 3 level Easy/Medium/Hard) dan uji langkah legal via Node self-check.
- [x] **T4:** Bangun `online-supabase.js` (room 6 digit, CAS `updated_at`, Realtime + Broadcast Chat, `sessionStorage` + URL sync, `popstate`/`pagehide` keepalive, auto-cleanup 30s & >2h).
- [x] **T5:** Bangun `index.html`, `styles.css`, dan `app.js` (3 mode, Tap-to-Move, chess clock, auto-flip, undo, modal promosi & konfirmasi internal, `teknogames_tekno_chess_stats`, `postMessage`).
- [x] **T6:** Hasilkan thumbnail `600x400` (`preview.png` & `.webp`) di 4 jalur aset portal dan daftarkan `tekno-chess` di `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, dan `src/components/game/GameCard.tsx`.
- [x] **T7:** Jalankan self-audit (syntax JS, engine test, zero-emoji check, proteksi AdSense/ads.txt, uji browser headless `360x800` & `1920x1080` bila tersedia), perbarui `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, jalankan `npm run build`, dan `git commit`.

## Definisi Done
Seluruh checklist `[x]`, `npm run build` lulus 0 error TypeScript/ESLint, `out/play/tekno-chess.html` & `out/games/tekno-chess/index.html` terverifikasi, dan perubahan ter-commit bersih.
