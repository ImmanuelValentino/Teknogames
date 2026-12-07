# Update Game
## [3.17.0] - 2026-12-07
### Added (New Game: Tekno Tetris - Cyber Neon SRS+ Stacker)
- **Game Baru Single-File Tekno Tetris ([public/games/tetris/index.html](public/games/tetris/index.html)):**
  - Mengimplementasikan stacker kompetitif standar TETR.IO: board 10x20 (+20 buffer), 7-Bag randomizer, SRS+ wall kicks (JLSTZ, I simetris, dan 180 derajat), Lock Delay 500ms (maks 15 reset), serta sub-frame performance.now() DAS/ARR/SDF dengan modal Handling Settings (	eknogames_tetris_handling).
  - Mendukung T-Spin (Mini/Single/Double/Triple), B2B 1.5x, Combo, All Clear, kontrol keyboard penuh (preventDefault), gestur & tombol virtual mobile 360x800, Web Audio API synth, localStorage high score (	eknogames_tetris_highscore), postMessage GAME_OVER, dan tag AdSense Auto Ads ca-pub-2185327779136938.
- **Preview & Katalog ([src/lib/games-data.ts](src/lib/games-data.ts), [GameCard.tsx](src/components/game/GameCard.tsx)):**
  - Menghasilkan preview.png (600x400) & .webp di seluruh jalur fallback portal dan mendaftarkan 	etris di kategori puzzle.
## [3.16.0] - 2026-12-07
### Added (New Game: Undercover - Classified Dossier)
- **Game Baru Undercover ([public/games/undercover/](public/games/undercover/)):**
  - Mengimplementasikan arsitektur modular multi-file (index.html, styles.css, config.js, words-data.js, svg-icons.js, udio.js, pp.js, offline-engine.js, online-supabase.js, supabase-undercover-schema.sql) bertema Modern Spy / Classified Dossier dengan tag AdSense Auto Ads ca-pub-2185327779136938.
  - Mendukung Mode Offline (Pass-and-Play 4–20 pemain) dan Mode Online Multiplayer Supabase (undercover_rooms dengan CAS updated_at, anti-spam Create/Join, kontrol Host max_players/Mr. White/Chat/Kategori/Kick, sesi sessionStorage + URL param, handler popstate/pagehide, countdown voting 45s + banner 10s terakhir, jeda rekap 6s, tebakan Mr. White 20s, Room Chat Broadcast, dan auto-cleanup).
- **Katalog & Preview Assets ([src/lib/games-data.ts](src/lib/games-data.ts), [GameCard.tsx](src/components/game/GameCard.tsx)):**
  - Menambahkan undercover ke kategori casual serta menghasilkan preview.png (600x400) dan .webp di seluruh jalur fallback portal.
## [3.15.42] - 2026-11-24
### Fixed (Latar Badge Hero Dikembalikan)
- Mengembalikan latar badge seperti semula dan mempertahankan warna merah pada teks serta ikon saja.

## [3.15.41] - 2026-11-24
### Changed (Warna Badge Hero Home)
- Menyamakan warna teks badge dan ikon Sparkles ke merah brand serta menjaga kontras dengan latar putih salju.

## [3.15.40] - 2026-11-24
### Fixed (Efek Hover Logo Navbar)
- Menghapus efek latar hover logo navbar dan mempertahankan warna brand pada dark mode.

## [3.15.39] - 2026-11-24
### Fixed (Hover Favorit Navbar Konsisten)
- Menyamakan efek hover/fokus item Favorit dengan item navbar lain di dark mode tanpa mengubah warna ikon hati.

## [3.15.38] - 2026-11-24
### Fixed (Kontras Ikon Tombol Teknotama Navbar)
- Ikon tombol teknotama.com di navbar kini mewarisi warna teks tombol pada state normal dan hover di kedua tema.

## [3.15.37] - 2026-11-24
### Fixed (Efek Konsisten pada Tombol Teknotama)
- Menyamakan tampilan normal dan hover/fokus tombol eksternal Teknotama dengan tombol footer pada light dan dark mode.

## [3.15.36] - 2026-11-24
### Changed (Menghapus Inisial pada Kartu Home)
- Menghapus teks inisial dari kartu-kartu di halaman utama tanpa mengubah gambar dan latar fallback.

## [3.15.35] - 2026-11-24
### Fixed (Warna Logo Footer Menyamai Navbar)
- Menyamakan warna teks Game pada logo footer dengan navbar di kedua tema.

## [3.15.34] - 2026-11-24
### Fixed (Warna Logo Navbar dan Tombol Kunjungi Teknotama)
- Menetapkan warna tema yang berbeda dan kontras untuk aksen Game pada logo navbar serta tombol Kunjungi Teknotama di footer.

## [3.15.33] - 2026-11-24
### Fixed (Audit Kontras dan Konsistensi Warna)
- Menyatukan aksen merah/coral, memperbaiki kontras teks dan ikon untuk tema terang/gelap, menjaga warna ikon Favorit navbar, dan memastikan warna teks dasar mengikuti tema.
- Palet khusus papan rekor tetap dipertahankan.


## [3.15.16] - 2026-11-24
### Changed (Warna Tombol Main Acak di Footer)
- Menghilangkan krem dari elemen umum dan mengubah footer menjadi hitam #101010 dengan teks putih salju serta aksen merah yang kontras.



## [3.15.17] - 2026-11-24
### Changed (Padding Bagian Permainan Favorit)
- Menghapus garis bawah judul favorit dan merapatkan padding kartu serta jarak konten.


## [3.15.18] - 2026-11-24
### Changed (Padding Bagian Papan Rekor)
- Menghapus garis bawah judul papan rekor dan menyempitkan padding serta jarak kontennya agar sama dengan bagian favorit.


## [3.15.19] - 2026-11-24
### Fixed (Gambar Game Peringkat Tertinggi di Papan Rekor)
- Mengambil thumbnail dari slug game agar peringkat pertama menampilkan gambar permainan dengan skor tertinggi.


## [3.15.20] - 2026-11-24
### Fixed (Sumber Gambar Papan Rekor Disamakan dengan Katalog)
- Menggunakan urutan sumber gambar dan fallback kartu katalog di area papan rekor, termasuk gambar peringkat tertinggi.


## [3.15.21] - 2026-11-24
### Changed (Tampilan Ringkas Peringkat 2�5)
- Menghapus thumbnail pada peringkat 2�5 dan menyesuaikan ukuran font skor agar daftar lebih ringkas.


## [3.15.22] - 2026-11-24
### Changed (Tipografi Website Lebih Jelas dan Konsisten)
- Menggunakan font sistem Segoe UI/system-ui pada judul, isi, dan kontrol website agar lebih mudah dibaca tanpa mengunduh font eksternal.



## [3.15.23] - 2026-11-24
### Fixed (Kontras Tautan Teknotama di Navbar Dark Mode)
- Mengubah warna teks dan ikon link teknotama.com menjadi putih salju pada latar merah saat dark mode.


## [3.15.24] - 2026-11-24
### Fixed (Kontras Kotak Informasi pada Light Mode)
- Menambahkan latar merah sangat tipis dan garis pemisah pada kotak informasi agar isi terlihat di light mode.


## [3.15.25] - 2026-11-24
### Fixed (Kontras Tombol Lihat yang Populer saat Hover)
- Memastikan teks tombol Lihat yang Populer berwarna gelap saat hover di light mode.


## [3.15.26] - 2026-11-24
### Fixed (Ikon Main Acak Navbar saat Hover Dark Mode)
- Menyamakan kontras teks dan ikon Main Acak dengan latar coral terang pada hover/fokus dark mode.


## [3.15.27] - 2026-11-24
### Changed (Warna Konsisten untuk Frasa Dimulai Di Sini)
- Menyamakan warna frasa hero Dimulai Di Sini di kedua tema menggunakan teks putih dan highlight merah Teknotama.


## [3.15.28] - 2026-11-24
### Fixed (Warna Teks Dimulai Di Sini Konsisten)
- Menetapkan warna teks Dimulai Di Sini ke #D9141D pada kedua tema tanpa highlight latar.


## [3.15.29] - 2026-11-24
### Changed (Efek Hover Konsisten pada Navbar Dark Mode)
- Menyamakan efek hover/fokus semua item navbar dengan Main Acak; switch tema dan bahasa tidak berubah.


## [3.15.30] - 2026-11-24
### Fixed (Kontras Hover Switch Navbar)
- Memperjelas hover/fokus switch tema dan pilihan bahasa tidak aktif; pilihan bahasa aktif dipertahankan.


## [3.15.31] - 2026-11-24
### Fixed (Kontras Tombol Layanan Teknotama)
- Memperbaiki kontras teks tombol layanan dan menyamakan warna ikon tombol footer dengan teks.


## [3.15.32] - 2026-11-24
### Fixed (Warna Ikon Favorit Navbar Tetap)
- Menjaga ikon hati Favorit tetap merah pada hover/fokus dark mode.

