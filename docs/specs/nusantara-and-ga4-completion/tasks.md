# Daftar Tugas: Koleksi Game Nusantara, Tekno Chess Mabar, & 100% GA4 Completion

Referensi: `docs/specs/nusantara-and-ga4-completion/spec.md` & `docs/specs/nusantara-and-ga4-completion/plan.md`

- [x] **T1 — Tipe, Data Katalog, Ikon & Styling (`src/types/game.ts`, `src/lib/games-data.ts`, `src/components/game/CategoryIcon.tsx`, `src/app/globals.css`):** Tambah `"game-nusantara"` dan petakan `additionalCategories` untuk `tekno-chess` (+1 ke mabar -> 6 game) serta 12 game Nusantara.
- [x] **T2 — i18n, Editorial & SEO Kategori (`src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/app/category/[category]/page.tsx`, `src/components/game/CategoryView.tsx`):** Tambah terjemahan ID/EN, editorial kaya konteks daerah Indonesia, dan cegah duplikasi kata pada judul/meta/heading.
- [x] **T3 — Hook GA4 `game_complete` (`GameFrame.tsx` + 6 game target):** Tambahkan dukungan `GAME_SCORE`, lengkapi pengiriman sinyal selesai & dedupe guard untuk `undercover`, `werewolf`, `cahik`, `angkringan-game`, `ashes-of-oakhaven`, dan `dervish`.
- [x] **T4 — Build & Audit Statis (`out/`):** Jalankan `npx tsc --noEmit`, `npm run build`, audit 39 URL `out/sitemap.xml`, batas `<= 155` karakter meta description, 26/26 token completion `postMessage`, dan 0 emoji.
- [x] **T5 — Uji E2E Headless Chrome Terisolasi:** Uji `/games/category/game-nusantara`, `/games/category/game-mabar-online` di `390x844` & `1440x900`, serta verifikasi `window.dataLayer` mencatat `game_start` & `game_complete` untuk sampel game (`werewolf`, `undercover`, `dervish`).
- [x] **T6 — Release Gate:** Perbarui `SEO.md`, `UPDATE.md` (`v3.25.0`), `laporan.md`, `game-log.md`, tandai seluruh tugas `[x]`, `git commit`, dan `git push origin main`.
