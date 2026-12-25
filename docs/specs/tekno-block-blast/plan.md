# Rencana Teknis — Tekno Block Blast (`tekno-block-blast`)

## 1. Arsitektur Single-File HTML5
- File tunggal mandiri: `public/games/tekno-block-blast/index.html` (HTML + `<style>` + `<script>` + Web Audio API synth, **0 CDN eksternal** untuk game logic/UI).
- Tag wajib di `<head>`: `<meta name="robots" content="noindex, follow">`, `<link rel="canonical" href="https://teknotama.com/games/play/tekno-block-blast">`, `<meta name="google-adsense-account" content="ca-pub-2185327779136938">`, dan loader Google AdSense Auto Ads.
- Renderer papan: HTML5 `<canvas>` ber-DPR tinggi (`devicePixelRatio`) untuk papan 8x8 (`#0b0f19`), balok neon ber-bevel, *Ghost Snap Preview*, *Line Clear Glow Highlight*, partikel pecahan, dan teks animasi kombo; dilengkapi tray 3 slot interaktif dengan **Pointer Events** (`touch-action: none`), **60px upward touch drag offset** saat `e.pointerType === 'touch'`, serta fallback **Tap-to-Select -> Tap-to-Place**.

## 2. Desain Mesin Gameplay & Penyimpanan
- **Piece Catalog:** 20+ bentuk standar (`1x1`, `1x2`, `2x1`, `1x3`, `3x1`, `1x4`, `4x1`, `1x5`, `5x1`, `2x2`, `3x3`, `2x3`, `3x2`, `L`, `J`, `T`, `Z`, `S`, diagonal 2 & 3) dengan palet neon kontras tinggi (cyan, magenta, amber, emerald, violet, coral, sky).
- **Smart Piece Generator:** Menghasilkan 3 balok per tray dan memastikan minimal 1 balok bisa ditempatkan di kondisi papan saat ini (jika ada bentuk yang muat).
- **Stage Mode:** Seed deterministik per `stage` (1, 2, 3, ...) yang menempatkan blok awal & sel target permata (`gem: true`) di grid 8x8; menghancurkan baris/kolom yang memuat sel permata menambah `stageProgress` hingga target tercapai dan menaikkan `highestStage`.
- **Dual `localStorage` Keys:**
  - `teknogames_block_blast_stats`: `{ highScore, bestCombo, totalLines, totalGames, highestStage }`.
  - `teknogames_block_blast_session`: `{ mode, grid, tray, score, combo, movesWithoutClear, currentStage, stageTarget, stageCleared, savedAt }`.
- **Offline Save Code (`TBB-<base64>-<checksum>`):** Serialisasi JSON ringkas gabungan `stats` + `session` (UTF-8 safe Base64 URL-safe) + checksum FNV-1a 32-bit hex 8 karakter; validasi ketat prefix `TBB-`, panjang bagian, kecocokan checksum, dan skema matriks 8x8 sebelum diterapkan.
- **Portal Bridge:** `window.parent.postMessage({ type: 'GAME_OVER', slug: 'tekno-block-blast', score }, '*')` + listener `LANG_CHANGE` (`id`/`en`).

## 3. Integrasi Portal & SEO
- Thumbnail `600x400`: `public/games/tekno-block-blast/preview.png`, `public/images/games/tekno-block-blast.png`, `public/images/games/tekno-block-blast.webp`, `public/games/images/games/tekno-block-blast.webp`.
- Katalog & Editorial: `src/lib/games-data.ts` (kategori `puzzle`), `src/lib/i18n/dictionaries.ts` (ID/EN), `src/lib/games-editorial.ts` (ID/EN 250+ kata + 3 FAQ), `src/components/game/GameCard.tsx`.
- Release Gate: update `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, verifikasi `npm run build`, dan `git commit`.
