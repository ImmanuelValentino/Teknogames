# Daftar Tugas: Perbaikan SEO Teknis & Tracking GA4

Referensi: `docs/specs/seo-ga4-optimization/spec.md`, `docs/specs/seo-ga4-optimization/plan.md`.

## Checklist Implementasi
- [x] **T1 — Helper Meta Description (`src/lib/site.ts`):** Tambahkan fungsi `formatMetaDescription(text, maxLength = 155)` yang memotong di batas kata tanpa memutus kata di tengah.
- [x] **T2 — H1 Beranda Bermuatan Kata Kunci (`src/lib/i18n/dictionaries.ts`, `src/components/game/GameHero.tsx`):** Perbarui judul hero ID/EN agar dinamis memakai jumlah game aktif + kata kunci utama, dan sesuaikan ukuran font `<h1>` agar proporsional.
- [x] **T3 — Perapian Meta Description Beranda, Kategori & Game (`src/app/layout.tsx`, `src/app/page.tsx`, `src/app/play/[slug]/page.tsx`, `src/app/category/[category]/page.tsx`):** Ganti "17+ game" menjadi dinamis `${INITIAL_GAMES.length}+ game`, gunakan `formatMetaDescription` agar seluruh meta description <= 155 karakter dan utuh.
- [x] **T4 — Koreksi Schema JSON-LD Werewolf (`src/lib/games-editorial.ts`):** Ubah `playMode` Werewolf (ID & EN) dari `"SinglePlayer"` menjadi `"MultiPlayer"`.
- [x] **T5 — Konsistensi URL `/games` vs `/games/` (`src/app/layout.tsx`):** Tambahkan skrip normalisasi trailing slash `history.replaceState` sebelum `gtag('config', 'G-BB3GKDLTSQ')` agar kunjungan `/games` dan `/games/` tersatukan di GA4 dan selaras dengan canonical.
- [x] **T6 — Custom Event GA4 `game_start` & `game_complete` (`src/components/game/GameFrame.tsx`):** Kirim event GA4 via `window.gtag` saat iframe game dimuat (`game_start`) dan saat menerima pesan penyelesaian game (`GAME_OVER` / `teknogames_game_over` / `GAME_COMPLETE` -> `game_complete`) dengan parameter `game_slug` dan `game_category`.
- [x] **T7 — Build & Verifikasi Checklist `SEO.md` di `out/`:** Jalankan `npx tsc --noEmit`, `npm run build`, dan audit otomatis seluruh file HTML, `robots.txt`, `sitemap.xml`, `ads.txt`, serta JSON-LD di `out/`.
- [x] **T8 — Release Gate:** Perbarui `../UPDATE.md`, `UPDATE.md`, `laporan.md`, dan jalankan `git add .` & `git commit`.
