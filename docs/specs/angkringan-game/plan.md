# Rencana Teknis — Integrasi Game Angkringan Game

## 1. Ringkasan Arsitektur
- **Slug & Rute:** `angkringan-game` -> halaman bermain `/play/angkringan-game`, aset statis di `public/games/angkringan-game/`.
- **Sumber Game:** `Angkringan-Game-main/` (Python 3.13 + Pygame).
- **Build Web:** Kompilasi ke WebAssembly menggunakan `Angkringan-Game-main/tools/build_web.py` (Pygbag 0.9.3) dalam mode offline (tanpa `--server`, akun + hash password SHA-256 lokal disimpan di `localStorage` browser).
- **Output Build:** `index.html`, `nightmarketdefender.apk`, `nightmarketdefender.tar.gz`, `favicon.png` disalin ke `public/games/angkringan-game/`.

## 2. Kepatuhan SEO (`SEO.md`), Desain (`Design.md`), & Panduan Game (`game-guide.md`)
- **Meta Iframe Game (`public/games/angkringan-game/index.html`):**
  - Tambahkan `<meta name="robots" content="noindex, follow">` dan `<link rel="canonical" href="https://teknotama.com/games/play/angkringan-game">`.
  - Perbarui `<title>Angkringan Game: Penjaga Pasar Malam</title>`.
- **Aset Pratinjau (`600x400`, <= 200 KB):**
  - Bangun `preview.png` dan versi `.webp` dari artwork `Angkringan-Game-main/assets/images/background_level1.png` + teks judul bersih tanpa emoji.
  - Simpan pada 4 jalur aset portal:
    1. `public/games/angkringan-game/preview.png`
    2. `public/images/games/angkringan-game.png`
    3. `public/images/games/angkringan-game.webp`
    4. `public/games/images/games/angkringan-game.webp`
- **Pengecualian CDN Pygbag:** Sama seperti `nightmarket-defender` dan `cahik`, runtime WebAssembly Pygbag memuat `pythons.js` dari `https://pygame-web.github.io/cdn/0.9.3/`.
- **Zero-Emoji & Proteksi Inti:** Tidak ada emoji di metadata, katalog, maupun laporan; `public/ads.txt`, `.env*`, AdSense `ca-pub-2185327779136938`, dan GA4 `G-BB3GKDLTSQ` tidak disentuh.

## 3. Dampak File
- **Baru:**
  - `docs/specs/angkringan-game/{spec.md,plan.md,tasks.md}`
  - `public/games/angkringan-game/{index.html,favicon.png,nightmarketdefender.apk,nightmarketdefender.tar.gz,preview.png}`
  - `public/images/games/angkringan-game.{png,webp}`
  - `public/games/images/games/angkringan-game.webp`
- **Diubah:**
  - `src/lib/games-data.ts` (tambah entri `angkringan-game` di `INITIAL_GAMES`, kategori `action`)
  - `src/lib/i18n/dictionaries.ts` (tambah entri `id` & `en` untuk `angkringan-game`)
  - `src/lib/games-editorial.ts` (tambah konten editorial `id` & `en` untuk `angkringan-game`)
  - `src/components/game/GameCard.tsx` (tambah gradasi fallback `case "angkringan-game"`)
  - `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`

## 4. Verifikasi
- Cek eksistensi seluruh file build dan ukuran thumbnail `<= 200 KB`.
- Jalankan `npm run build` (`next build --webpack`) hingga exit code 0.
- Verifikasi output statis `out/play/angkringan-game.html` (canonical, title, description, JSON-LD), `out/games/angkringan-game/index.html` (`noindex, follow`), dan `out/sitemap.xml` memuat `/games/play/angkringan-game`.
