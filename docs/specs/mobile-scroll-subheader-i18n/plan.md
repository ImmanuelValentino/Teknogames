# Rencana Teknis — Perbaikan Scroll Mobile, Standarisasi Subheader & Konsistensi Bahasa (ID/EN)

## 1. Perbaikan Scroll Mobile (`public/games/tekno-chess/` & `public/games/*/index.html`)
- **`public/games/tekno-chess/styles.css`:**
  - Tetapkan `html, body { height: 100%; overflow-x: hidden; overflow-y: auto; -webkit-overflow-scrolling: touch; touch-action: pan-y; }`.
  - Pastikan `.chess-app` mendukung scroll penuh (`min-height: 100dvh; padding-bottom: 24px;`) dan `.menu-view` memiliki padding bawah cukup (`padding-bottom: 28px;`).
  - Pada `@media (max-width: 640px)`, rapatkan padding `.top-hud`, `.menu-hero`, dan `.config-card`, serta jadikan tombol CTA utama `.config-card .btn-primary` *sticky* (`position: sticky; bottom: 8px; z-index: 10; box-shadow: 0 6px 18px rgba(0,0,0,0.45);`) agar tombol Mulai selalu terjangkau saat menu di-scroll.
- **Audit 25 Game (`public/games/*/index.html`):**
  - Perluas aturan `#tg-mobile-viewport-fix` dari `@media (max-height: 500px)` menjadi `@media (max-height: 640px), (max-width: 640px)` dengan `max-height: 100dvh; overflow-y: auto; -webkit-overflow-scrolling: touch; touch-action: pan-y;` pada kontainer menu/overlay/modal/screen agar layar menu di dalam iframe `64dvh` (`~512px` pada `360x800`) tidak pernah terpotong.

## 2. Standarisasi Subheader & Breadcrumb (`PlayPageView.tsx`, `GameFrame.tsx`, Game Internal)
- **`src/components/game/PlayPageView.tsx`:** Seragamkan `aria-label` breadcrumb berdasarkan bahasa aktif (`Jejak navigasi` / `Breadcrumb`), pastikan breadcrumb tampil pada seluruh `/play/[slug]`.
- **`src/components/game/GameFrame.tsx`:** Pertahankan bilah informasi konsisten (ikon kategori, `<h1>` judul game, label kategori terlokalisasi) beserta tombol kontrol yang seluruh labelnya terlokalisasi penuh.
- **Internal Game (`tekno-chess`, `undercover`):** Rapatkan `.top-hud` / `.hud` pada mobile `< 640px` agar tidak memakan ruang vertikal berlebihan dan pastikan subheader (`.brand-sub`, `.dossier-stamp`, `#hudStatusText`) ikut terlokalisasi.

## 3. Konsistensi Bahasa Penuh (`ID` / `EN`)
- **`src/lib/i18n/dictionaries.ts`:**
  - Ubah `id.play.landscapeFullscreen` menjadi `"Layar Penuh Lanskap"` dan `id.play.rotateHint` menjadi `"Putar HP ke posisi mendatar (Lanskap) untuk area bermain lebih luas"`.
- **`public/games/tekno-chess/index.html` & `app.js`:**
  - Lengkapi kamus `TEXTS.id` & `TEXTS.en`: `hudSub` (`Papan Taktis` / `Tactical Board`), `diffEasy` (`Mudah` / `Easy`), `diffMed` (`Taktis` / `Tactical`), `diffHard` (`Master` / `Master`), `timeBlitz` (`Kilat 3m` / `Blitz 3m`), `timeRapid` (`Cepat 10m` / `Rapid 10m`), `lblHostColor` (`Warna Host` / `Host Side`), `btnUndo` (`Urungkan` / `Undo`), `lblRoomChat` (`Obrolan Room` / `Room Chat`), serta `placeholder` input nama dan atribut `title` tombol HUD.
  - Perbarui `applyI18n()` agar menyegarkan `#hudModeLabel`, tombol waktu, label kesulitan, dan `title`/`placeholder` secara otomatis saat menerima `postMessage` `LANG_CHANGE` atau membaca `localStorage.getItem('teknogame-lang')`.
- **`public/games/undercover/index.html`:**
  - Tambahkan bridge i18n ringan (`LANG_CHANGE` + `localStorage.getItem('teknogame-lang')`) yang menyelaraskan header (`STATUS`, `MENU UTAMA` / `MAIN MENU`), subheader, judul mode (`Main Online` / `Play Online`, `Main Offline` / `Play Offline`), dan tombol utama sesuai bahasa portal tanpa merusak logika multipemain.

## 4. Verifikasi & Release Gate
- Build statis `npm run build` (`next build --webpack`) hingga exit code 0.
- Uji Chrome headless terisolasi (`--user-data-dir` terpisah) pada `360x800` dan `1920x1080` untuk `tekno-chess`, `undercover`, `werewolf`, `tekno-block-blast`, dan `angkringan-game`: verifikasi scroll `tekno-chess` mencapai tombol `#btnStartAi`, subheader/breadcrumb konsisten, dan toggle `ID` <-> `EN` menyinkronkan portal + iframe tanpa bahasa campur aduk.
- Perbarui `UPDATE.md` (`3.29.0`), `game/UPDATE.md`, `game-log.md`, `laporan.md`, tandai `tasks.md`, dan `git commit`.
