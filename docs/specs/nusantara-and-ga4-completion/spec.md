# Spesifikasi Fitur: Koleksi Game Nusantara, Penambahan Tekno Chess di Game Mabar, & 100% GA4 Game Complete

## 1. Latar Belakang & Tujuan Pengguna
Pasca-rilis `v3.24.1` (`1374171d`), fondasi SEO teknis, mobile UX Tekno Tetris/Memory, kategori `game-mabar-online`, serta listener event GA4 (`game_start` dan `game_complete`) sudah aktif. Namun audit kode sumber terhadap seluruh 26 game menemukan 3 celah tersisa:
1. `tekno-chess` (durasi bermain terlama di GA4 dan memiliki mode Duel Online kode room 6 digit serta 2 pemain lokal) belum dimasukkan ke kategori `game-mabar-online`.
2. Belum tersedia halaman koleksi khusus `game-nusantara` untuk mengelompokkan 12 game bertema lokal Indonesia guna menjaring kata kunci daerah (Yogyakarta, Bali, Banjarmasin, Merak-Bakauheni, Borobudur, Sumatra/Kerinci, Istora Senayan).
3. Enam game populer (`werewolf`, `undercover` mode online, `cahik`, `angkringan-game`, `ashes-of-oakhaven`, `dervish`) belum memicu sinyal `postMessage` penyelesaian permainan ke `GameFrame.tsx`, sehingga metrik konversi `game_complete` di GA4 baru mencakup 20/26 game.

## 2. Keputusan Cakupan (Tervalidasi)
- **Pembaruan `game-mabar-online`:** Tambahkan `tekno-chess` ke `additionalCategories: ["game-mabar-online"]` (total 6 game).
- **Kategori Baru `game-nusantara`:**
  - Slug URL: `/category/game-nusantara`
  - Label: `Game Nusantara` (ID) / `Indonesian Local Games` (EN)
  - Daftar 12 game: `nusantara-runner`, `kapal-feri`, `becak-drift`, `candi-stacker`, `layangan-sanur`, `kopi-klotok`, `pasar-terapung`, `buah-nusantara-merge`, `angkringan-game`, `garuda-penalty`, `smash-badminton`, dan `cahik`.
  - Seluruh game tetap mempertahankan `category` utamanya.
- **Pelacakan GA4 `game_complete` (26/26 game):**
  - Tambahkan dukungan `msgType === "GAME_SCORE"` di `GameFrame.tsx` tanpa menampilkan overlay toast skor pada event `GAME_COMPLETE` / `GAME_SCORE`.
  - Lengkapi sinyal selesai di 6 game tanpa membongkar ulang file biner `.apk`/`.tar.gz` milik `cahik` maupun `angkringan-game` (gunakan layer JS bridge / storage observer).

## 3. Kebutuhan Fungsional
- Filter beranda dan halaman `/category/game-mabar-online` menampilkan tepat 6 game (termasuk `Tekno Chess`).
- Filter beranda dan halaman `/category/game-nusantara` menampilkan tepat 12 game lokal Indonesia.
- Metadata SEO `game-nusantara` unik, tanpa pengulangan kata pada judul, meta description `<= 155` karakter (batas kata), canonical valid, JSON-LD `CollectionPage` + `BreadcrumbList`, dan otomatis masuk ke `out/sitemap.xml` (total 39 URL).
- Ikon kategori memakai ikon SVG `MapPin` dari `lucide-react` (Zero-Emoji Policy) yang mendukung mode terang & gelap.
- Seluruh 26 game memiliki jalur pengiriman sinyal `postMessage` penyelesaian permainan ke `GameFrame.tsx` dengan dedupe guard agar tidak terjadi double-counting event GA4.

## 4. Kriteria Penerimaan (Acceptance Criteria)
- [ ] `out/category/game-mabar-online.html` menampilkan 6 game termasuk `Tekno Chess`.
- [ ] `out/category/game-nusantara.html` menampilkan 12 game Nusantara dengan judul, deskripsi `<= 155` karakter, editorial ID/EN, dan JSON-LD valid.
- [ ] `out/sitemap.xml` memuat 39 URL valid tanpa entri game blacklist.
- [ ] `GameFrame.tsx` memproses `GAME_OVER`, `teknogames_game_over`, `GAME_COMPLETE`, dan `GAME_SCORE` menjadi event GA4 `game_complete`.
- [ ] Keenam game target mengirim sinyal selesai tepat 1 kali per pertandingan selesai tanpa menyentuh arsip biner `.apk`/`.tar.gz`.
- [ ] Zero-Emoji Policy terpenuhi, AdSense (`ca-pub-2185327779136938`), `public/ads.txt`, dan GA4 (`G-BB3GKDLTSQ`) utuh.
- [ ] `npx tsc --noEmit`, `npm run build`, audit `out/`, dan pengujian Chrome headless terisolasi lulus tanpa error.
