# Daftar Tugas: Kategori Game Mabar Online & Tab Baru Tautan Header

Referensi: `docs/specs/game-mabar-online/spec.md` & `docs/specs/game-mabar-online/plan.md`

- [x] **T1 — Tipe & Data Katalog (`src/types/game.ts`, `src/lib/games-data.ts`):** Tambah `"game-mabar-online"` ke `GameCategory` & `CATEGORIES`, tambah `additionalCategories?: GameCategory[]` pada 5 game mabar (`werewolf`, `undercover`, `cahik`, `garuda-penalty`, `smash-badminton`), serta tambah helper `matchesCategory()` di `getGamesByCategory()`.
- [x] **T2 — Filter Beranda, Ikon & Styling (`src/components/game/HomeView.tsx`, `src/components/game/CategoryIcon.tsx`, `src/app/globals.css`):** Pakai `matchesCategory()` di `HomeView`, pasang ikon SVG `Users` untuk `"game-mabar-online"`, dan tambah warna `.category-icon-game-mabar-online` di `globals.css`.
- [x] **T3 — i18n, Editorial & SEO Halaman Kategori (`src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/app/category/[category]/page.tsx`, `src/components/game/CategoryView.tsx`):** Tambah terjemahan ID/EN, editorial kategori ID/EN, serta pastikan `title`, `description`, `jsonLdCollection`, dan heading `GameGrid` bersih tanpa duplikasi kata.
- [x] **T4 — Tautan Header `_blank` (`src/components/layout/Navbar.tsx`):** Tambah `target="_blank" rel="noopener noreferrer"` pada tautan `TEKNOTAMA_REF_URL` di header desktop dan drawer mobile.
- [x] **T5 — Build & Verifikasi SEO (`out/`):** Jalankan `npm run build` hingga lolos 0 error, cek `out/category/game-mabar-online.html`, `out/sitemap.xml`, dan `out/index.html`.
- [x] **T6 — Release Gate:** Perbarui `UPDATE.md` (parent), `game/UPDATE.md`, `laporan.md`, tandai seluruh tugas `[x]`, lalu `git add .` & `git commit`.
