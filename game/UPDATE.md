# Update Game
## [3.33.0] - 2026-12-21
### Removed & Changed (Hapus Night Market Defender Versi Lama & Renew Preview CABHIK)
- **Penghapusan Bersih `nightmarket-defender` (Versi Terlama):** Menghapus entri katalog, i18n, editorial, gradasi kartu, folder `public/games/nightmarket-defender/`, dan seluruh thumbnail `nightmarket-defender.{png,webp}` agar tidak duplikat dengan versi terbaru (`angkringan-game`) serta bebas file yatim dan 404 di `out/sitemap.xml`.
- **Pembaruan Thumbnail `cahik` -> `CABHIK`:** Memperbarui desain preview `600x400` (`preview.png` 20 KB & `.webp` 16 KB, 0 emoji) dengan teks **"CABHIK"** dan menyinkronkannya ke seluruh 4 jalur aset portal (`public/games/cahik/preview.png`, `public/images/games/cahik.{png,webp}`, `public/games/images/games/cahik.webp`).

## [3.32.0] - 2026-12-21
### Added (Game Baru: Tekno Fruit Ninja: Christmas Edition — Fruit Slice Christmas)
- **Fruit Slice Christmas (`public/games/fruit-christmas/index.html`, kategori `arcade`):** Membangun game aksi tebas buah *single-file HTML5* bertema malam Natal bersalju (0 CDN, 0 emoji, 0 `alert`/`confirm`, `noindex, follow`, AdSense `ca-pub-2185327779136938`) dengan 10 buah & suguhan Natal beraksesoris topi Santa/pita/syal (*Semangka, Apel, Jeruk, Pisang, Stroberi, Kelapa, Kiwi, Ceri Natal, Candy Cane, Gingerbread*), bom hiasan Natal berduri, power-up **Kado Santa** (*Frost Freeze* / *Frenzy*) & **Kristal Es** (pembeku bom), Mode Classic (3 nyawa lonceng SVG) & Mode Blitz (60 detik), Combo 3+ (*3x / Christmas / Jolly Combo!*), jejak pedang es biru, Web Audio Natal + Mute SVG, Pointer Events (`touch-action: none`), i18n `ID`/`EN` (`LANG_CHANGE`), `teknogames_fruit_christmas_highscore`, dan `postMessage` `GAME_OVER`.
- **Thumbnail & Katalog Portal:** Membuat thumbnail `600x400` (`preview.png` 9 KB & `.webp` 23 KB) di 4 jalur aset portal serta mendaftarkan metadata, i18n ID/EN, dan konten editorial + FAQ di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.

## [3.31.0] - 2026-12-21
### Added (Game Baru: Tekno Fruit Split — Potong Buah Presisi 50:50)
- **Tekno Fruit Split (`public/games/fruit-split/index.html`, kategori `casual`):** Membangun game kasual/arkade *single-file HTML5* mandiri (0 CDN, 0 emoji, 0 `alert`/`confirm`, `noindex, follow`, AdSense `ca-pub-2185327779136938`) dengan 10 jenis buah asimetris Canvas 2D (*Semangka, Apel, Pir, Alpukat, Mangga, Pisang, Stroberi, Nanas, Pepaya, Jeruk*), pemotongan poligon presisi (*Sutherland-Hodgman clipping* + rumus *Shoelace* hingga 1 desimal), 2 mode (**Endless Mode** 3 nyawa & **Challenge 10 Ronde** Grade `S/A/B/C`), variasi target `50:50` / `40:60` / `30:70`, efek partikel jus, Web Audio API synth + Mute SVG, Pointer Events (`touch-action: none`), dwibahasa `ID`/`EN` (`LANG_CHANGE`), penyimpanan `teknogames_fruit_split_highscore`, dan `postMessage` `GAME_OVER`.
- **Thumbnail & Katalog Portal:** Membuat thumbnail `600x400` (`preview.png` 15 KB & `.webp` 20 KB) di 4 jalur aset portal serta mendaftarkan metadata, i18n ID/EN, dan konten editorial + FAQ di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.

## [3.30.0] - 2026-12-21
### Added (Undercover: Anti-Repeat Word History, Auto-Reset Pool & Indikator Sisa Kata)
- **Riwayat Kata Anti-Duplikat (`public/games/undercover/words-data.js`, `offline-engine.js`, `online-supabase.js`, `app.js`, `index.html`):** Menambahkan pelacakan `usedWordIds` di `localStorage` (`teknogames_undercover_used_words`) dan `game_state.usedWordIds` pada tabel `undercover_rooms` sehingga pasangan kata tidak berulang antar ronde Offline maupun Online/Rematch; auto-reset khusus kategori saat pool habis 100% dengan toast non-emoji dwibahasa (`ID`/`EN`); serta indikator `Sisa Kata: X/Y` dan tombol sekunder **Reset Riwayat Kata** di Lobi Offline & Online Host.

## [3.29.0] - 2026-12-21
### Fixed & Changed (Scroll Mobile Tekno Chess, Standarisasi Subheader & Konsistensi Bahasa ID/EN)
- **Perbaikan Scroll Mobile (`public/games/tekno-chess/styles.css` & 25 `public/games/*/index.html`):** Mengaktifkan scroll vertikal mulus (`overflow-y: auto; -webkit-overflow-scrolling: touch; touch-action: pan-y`), padding mobile ringkas, serta tombol CTA Mulai *sticky* di bawah menu `tekno-chess` agar selalu terjangkau pada `360x800`; memperluas aturan `#tg-mobile-viewport-fix` pada seluruh 25 game ke `@media (max-height: 640px), (max-width: 640px)` agar menu dalam iframe `64dvh` tidak terpotong.
- **Standarisasi Subheader & Konsistensi Bahasa Penuh ID/EN (`dictionaries.ts`, `PlayPageView.tsx`, `tekno-chess`, `undercover`):** Menyelaraskan tombol `Layar Penuh Lanskap` (`ID`) / `Landscape Fullscreen` (`EN`), `aria-label` breadcrumb terlokalisasi, lokalisasi penuh `tekno-chess` (`Papan Taktis`/`Tactical Board`, `Mudah/Taktis/Master`, `Kilat 3m/Cepat 10m`, `Urungkan`, `Obrolan Room`), serta sinkronisasi `LANG_CHANGE` + `teknogame-lang` pada `undercover`.

## [3.28.1] - 2026-12-16
### Changed (Docs: Pembaruan Design.md Sesuai Desain Web Aktual)
- **Pembaruan Dokumentasi Desain (`Design.md`):** Menyelaraskan seluruh isi `Design.md` dengan desain web aktual pada `globals.css` dan `src/components/`: token warna mode terang (`#fffafa`, `#e5d9d5`, `#101010`, merah brand `#d9141d`) & mode gelap (`#17181c`, `#202127`, `#292a31`, `#ff6b70`), tipografi `Segoe UI` / system-ui, susunan Navbar + Hero (`16px` section spacing, 2 kartu thumbnail bertumpuk), kartu katalog `3:2`, halaman bermain dengan Dual-Layer & Landscape Fullscreen, Modal Feedback, audit viewport 25 game, dan lokalisasi ID/EN.

## [3.28.0] - 2026-12-16
### Added (Responsivitas Mobile, Landscape Fullscreen & Audit Viewport 25 Game)
- **Dual-Layer & Landscape Fullscreen (`GameFrame.tsx`, `PlayPageView.tsx`, `games-data.ts`, `dictionaries.ts`, `globals.css`):** Menambahkan mekanisme fullscreen ganda (Native Fullscreen API + CSS Viewport Fallback `fixed inset-0 z-[9999] w-screen h-[100dvh]` dengan lock scroll body untuk dukungan iOS Safari), properti `preferredOrientation` untuk 15 game landscape, tombol **Landscape Fullscreen** dengan `screen.orientation.lock('landscape')` / `unlock()`, banner petunjuk rotasi non-emoji saat tetap di portrait, floating controls aman safe-area (`Keluar` & `Muat Ulang`), serta perbaikan tinggi frame mobile (`min-h-[380px] h-[64dvh] max-h-[560px]`) dan wrap bilah kontrol bebas overflow di `360px`.
- **Audit Viewport 25 Game (`public/games/*/index.html`):** Menyeragamkan tag `<meta name="viewport" ... viewport-fit=cover>` tunggal, menambahkan CSS scroll modal/menu pada layar landscape pendek (`max-height: 500px`), serta handler `orientationchange` dan `visualViewport` untuk memicu kalkulasi ulang ukuran kanvas/DPR secara dinamis; terverifikasi 20/20 PASS di Chrome headless terisolasi (`360x800`, `800x360`, `844x390`, `1920x1080`).

## [3.27.0] - 2026-12-15
### Added (Game Baru: Angkringan Game — Penjaga Pasar Malam)
- **Angkringan Game (`public/games/angkringan-game/`, kategori `action`):** Mengompilasi source Python/Pygame `Angkringan-Game-main` ke WebAssembly melalui `tools/build_web.py` (Pygbag 0.9.3, mode offline `localStorage` tanpa backend server, autentikasi akun lokal ber-password SHA-256, dan perbaikan rasio canvas web) dengan `<meta name="robots" content="noindex, follow">` serta canonical `/games/play/angkringan-game`.
- **Katalog, Thumbnail & Editorial:** Menambahkan thumbnail `600x400` (`preview.png` 134 KB & `.webp` 40 KB) di 4 jalur aset portal serta mendaftarkan metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`) dan dokumen SDD `docs/specs/angkringan-game/`.

## [3.26.0] - 2026-12-14
### Added (Game Baru: Tekno Block Blast — Cyber Neon 8x8 + Auto-Save & Save Code)
- **Tekno Block Blast (`public/games/tekno-block-blast/index.html`, kategori `puzzle`):** Membangun game puzzle balok 8x8 *single-file HTML5* bertema Cyber Neon (0 CDN, 0 emoji, 0 `alert`/`prompt`, `noindex, follow`, AdSense `ca-pub-2185327779136938`) dengan Smart Piece Generator, Ghost Snap Preview, Line Clear Glow Highlight, Combo Streak + Multi-Clear + All Clear + partikel, Classic & Stage Mode, Pointer Events + 62px touch drag offset + Tap-to-Place, Web Audio API synth, Auto-Save dual-key (`teknogames_block_blast_stats` & `teknogames_block_blast_session`), serta Backup/Restore Save Code (`TBB-<base64>-<checksum>`).
- **Katalog, Thumbnail & Editorial:** Menambahkan thumbnail `600x400` (`preview.png` & `.webp`) di 4 jalur aset portal serta mendaftarkan metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`).

## [3.25.0] - 2026-12-14
### Added (Game Baru: Tekno Chess — 3 Mode: Vs AI, 2P Lokal & Online 6 Digit)
- **Tekno Chess (`public/games/tekno-chess/`, kategori `puzzle`):** Membangun game catur modular multi-file (*Modern Tactical Chess*, 12 bidak Staunton SVG vektor, 0 emoji, 0 Unicode bidak, Web Audio API synth, `noindex, follow`, AdSense `ca-pub-2185327779136938`) dengan mesin aturan catur penuh (`chess-engine.js`: FEN, SAN, rokade `O-O`/`O-O-O`, *en passant*, promosi pion SVG, skakmat, pat, materi tidak cukup, aturan 50 langkah, pengulangan 3 kali), AI Minimax + Alpha-Beta + PST 3 level (`ai-engine.js`), mode 2P lokal dengan Auto-Flip 180 derajat, dan mode Online 6 digit Supabase (`online-supabase.js` + `supabase-chess-schema.sql`: CAS `updated_at`, Realtime, Broadcast Room Chat, `sessionStorage` + URL sync, `pagehide` keepalive, auto-cleanup 30s & >2h).
- **Katalog, Thumbnail & Editorial:** Menambahkan thumbnail `600x400` (`preview.png` & `.webp`) di 4 jalur aset portal serta mendaftarkan metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`).

## [3.24.10] - 2026-12-09
### Fixed (Kontras Judul Tentang Portal Dark Mode)
- Mengubah warna teks utama heading pada panel Tentang Portal menjadi warna teks tema saat dark mode; aksen merah muda pada span tetap dipertahankan.

## [3.24.9] - 2026-12-09
### Changed (Memperbesar Isi Hero Beranda)
- Memperbesar headline, deskripsi, tombol CTA, dan kartu game hero untuk mengisi ruang kosong lebih baik; ukuran dasar kartu di ponsel tetap dijaga.

## [3.24.8] - 2026-12-09
### Changed (Jarak Antar-Section Beranda)
- Menyamakan jarak luar hero, tentang, dan layanan mitra menjadi 16px agar konsisten dengan katalog, papan skor, dan favorit; slot iklan serta margin bawah panel terakhir tetap dipertahankan.

## [3.24.7] - 2026-12-09
### Fixed (Konsistensi Ikon Papan Skor dan Favorit)
- Menyamakan ikon Papan Skor dan Favorit di halaman dengan ikon outline navbar, menghapus kotak merah, memperbesar ikon menjadi 24px, mengikuti warna tema, dan membangun ulang static export.

## [3.24.6] - 2026-12-09
### Fixed (Warna Ikon Semua Permainan)
- Menyamakan ikon “Semua Permainan” pada tombol dan opsi dropdown dengan warna netral tema: hitam pada light mode dan putih pada dark mode; warna ikon kategori lain tetap, lalu membangun ulang static export.

## [3.24.5] - 2026-12-09
### Changed (Pemadatan Hero Beranda)
- Menghapus badge hero, mengurangi padding dan jarak menuju katalog tanpa mengubah kartu, menonjolkan headline serta CTA utama dengan merah brand, menjaga styling light/dark melalui selector `.home-hero`, dan membangun ulang static export.

## [3.24.4] - 2026-12-09
### Fixed (Warna Hover Switch Tema)
- Mengembalikan warna normal switch sesuai tema dan menerapkan merah brand `#d9141d` hanya saat hover atau fokus.

## [3.24.3] - 2026-12-09
### Fixed (Warna Switch Tema dan Token CSS)
- Menyamakan latar switch tema dengan warna brand `#d9141d` pada light/dark mode, menghapus token warna global yang tidak digunakan, dan membangun ulang static export.

## [3.24.2] - 2026-12-09
### Fixed (Upgrade Keamanan Next.js)
- Memutakhirkan `next` dan `eslint-config-next` dari `16.4.3` ke `16.5.1`, serta mengaktifkan `experimental.agentUpgrade: "security"` untuk pengingat upgrade keamanan berikutnya.

## [3.24.1] - 2026-12-09
### Fixed (Konsistensi Warna Ikon Navigasi)
- Ikon Beranda, Semua Permainan, Papan Skor, dan Favorit mengikuti token `--ink` agar tampil hitam pada light mode dan putih pada dark mode; ikon Papan Skor/Favorit tetap tanpa kotak.

## [3.24.0] - 2026-12-08
### Added (Integrasi Game Baru: Dervish)
- **Dervish (`public/games/dervish/`, kategori `action`):** Mengintegrasikan game arena geometris & roguelite HTML5 (`game.html` -> `index.html`, `styles.css`, `game-1.js`..`game-4.js`, 0 CDN) dengan meta `noindex, follow` + canonical `/games/play/dervish`, thumbnail `600x400` (`preview.png` & `.webp`), serta metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`).

## [3.23.0] - 2026-12-08
### Added (Integrasi Game Baru: Night Market Defender)
- **Night Market Defender (`public/games/nightmarket-defender/`, kategori `action`):** Mem-build source Python/Pygame `nightmarket-defender` menggunakan `tools/build_web.py` (mode offline `localStorage` tanpa backend server) ke `public/games/nightmarket-defender/`, menambahkan meta `noindex, follow` + canonical `/games/play/nightmarket-defender`, membuat thumbnail `600x400` (`preview.png` & `.webp`) dari `assets/artwork/market_scene.jpg`, serta mendaftarkan metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`).

## [3.22.0] - 2026-12-08
### Added (Integrasi Game Baru: Mech Protocol: Overdrive)
- **Mech Protocol: Overdrive (`public/games/mech-protocol-overdrive/`, kategori `action`):** Mengintegrasikan single-file HTML5 Web Edition (`index.html`, 0 CDN) dengan meta `noindex, follow` + canonical `/games/play/mech-protocol-overdrive`, penyimpanan `localStorage` tanpa ketergantungan `/api/save` & `/api/run_log` Python/SQLite, sinkronisasi `postMessage` `GAME_OVER` ke portal, thumbnail `600x400` (`preview.png` & `.webp`), serta metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`).

## [3.21.0] - 2026-12-08
### Added (Integrasi Game Baru: CAHIK - Cindaku Arena)
- **CAHIK (`public/games/cahik/`, kategori `action`):** Mem-build source Python/Pygame `cabhik-main` menjadi WebAssembly menggunakan Pygbag (`templates/cahik.tmpl`), menempatkan hasil build (`index.html`, `cabhik-main.apk`, `cabhik-main.tar.gz`, `css/`, `js/`) di `public/games/cahik/` dengan meta `noindex, follow` + canonical `/games/play/cahik`, membuat thumbnail `600x400` (`preview.png` & `.webp`), serta mendaftarkan metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`).

## [3.20.0] - 2026-12-08
### Added (Integrasi Game Baru: Ashes of Oakhaven: The Hollow Crown)
- **Ashes of Oakhaven (`public/games/ashes-of-oakhaven/`, kategori `adventure`):** Mengintegrasikan game 2D Action RPG ke portal Teknogames dengan penyesuaian `noindex, follow` + canonical `/games/play/ashes-of-oakhaven`, penyimpanan `localStorage` tanpa ketergantungan endpoint PHP `api/*.php`, thumbnail `600x400` (`preview.png` & `.webp`), serta metadata, i18n ID/EN, dan konten editorial + FAQ (`games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, `GameCard.tsx`).

## [3.19.1] - 2026-12-08
### Added (Google Search Console Site Verification)
- **Verifikasi GSC (`src/app/layout.tsx`):** Menambahkan `verification.google` (`Ah1PLcbGLxlQMDSBQG6VOTwoCrGjzWJOaTLr8d6L8g0`) pada `metadata` RootLayout agar tag `<meta name="google-site-verification" ... />` ter-render di seluruh halaman.

## [3.19.0] - 2026-12-08
### Added (3 New HTML5 Games, 4 AdSense Trust Pages, Editorial Guides & FAQ Schema)
- **3 Game HTML5 Standalone Baru (0 CDN, 0 Emoji, Dual-Input, Web Audio Synth, ID/EN):**
  - **Garuda Penalty (`public/games/garuda-penalty/index.html`, kategori `sports`):** Turnamen adu penalti 3 babak (Zona Nusantara -> Asia -> Dunia) + Sudden Death & Duel Lokal 2 Pemain (*blind-pick*), tendangan *curve/spin*, *powerbar*, *telegraph* kiper, skor `teknogames_garuda-penalty_highscore`, dan `postMessage` `GAME_OVER`.
  - **Smash Badminton: Istora Clash (`public/games/smash-badminton/index.html`, kategori `sports`):** Bulu tangkis 2D berfisika *air-drag* shuttlecock dengan Lob, Dropshot, dan Jumping Smash, 3 tier AI + Duel Lokal 2 Pemain (1 keyboard) + kontrol sentuh mobile.
  - **Buah Nusantara Merge (`public/games/buah-nusantara-merge/index.html`, kategori `casual`):** Teka-teki fisika *drop-and-merge* 9 tingkat evolusi buah lokal (Duku hingga Durian Raja), combo berantai, ledakan *Double Durian Raja* `+150`, dan batas bahaya 2 detik.
  - Seluruh thumbnail `600x400` (`preview.png` & `.webp`) dibuat pada seluruh jalur aset portal (`public/games/<slug>/preview.png`, `public/images/games/<slug>.*`, `public/games/images/games/<slug>.webp`) dan didaftarkan di `src/lib/games-data.ts` & `GameCard.tsx`.
- **4 Halaman Kepercayaan & Kebijakan AdSense (`src/components/layout/TrustPageView.tsx`):**
  - Menambahkan rute `/about`, `/privacy-policy` (memuat pengungkapan cookie periklanan Google AdSense `ca-pub-2185327779136938` & opt-out `adssettings.google.com` + `aboutads.info`, penyimpanan lokal tanpa login, serta kontak `admin@teknotama.com`), `/terms`, dan `/contact`, lengkap dengan tautan di `Footer.tsx` & `sitemap.ts` (28 URL total).
- **Konten Editorial Unik 17 Game & Pengantar Kategori (`src/lib/games-editorial.ts`, `PlayPageView.tsx`, `CategoryView.tsx`):**
  - Menulis panduan cerita, mekanik skor, 3 tips taktis, dan 3 FAQ spesifik (ID & EN) untuk seluruh 17 game (14 eksisting + 3 baru), serta menyinkronkan JSON-LD `FAQPage` pada `src/app/play/[slug]/page.tsx`.

### Changed & Fixed (Technical SEO, Canonical URL & Mobile UI Polish)
- **Canonical & URL Helpers (`src/lib/site.ts`, `src/app/layout.tsx`, `src/app/page.tsx`, `src/components/game/HomeView.tsx`):**
  - Menyeragamkan URL kanonik beranda menjadi `https://teknotama.com/games/` (mengakhiri 301 loop), menghapus skrip `window.history.replaceState` yang memotong trailing slash, menghapus duplikat JSON-LD `WebSite` di `HomeView.tsx`, serta menambahkan `getGameAssetUrl` / `getGameThumbnailUrl` untuk mencegah path gambar `/games/games/`.
- **Metadata Kategori & Game (`src/app/category/[category]/page.tsx`, `src/app/play/[slug]/page.tsx`):**
  - Memastikan kategori kosong otomatis diset `noindex, follow`, menambahkan `isAccessibleForFree: true` & `playMode` pada schema `VideoGame`, serta menjaga panjang `<title>` (`<= 62` karakter) dan `description` (`<= 158` karakter).
- **Keamanan Indeks Iframe (`public/.htaccess`):** Memperbaiki regex `X-Robots-Tag "noindex, follow"` menjadi `m#^/games/(?:games/)?[^/]+/index\.html$#`.
- **Responsive Mobile 360px (`src/components/layout/Navbar.tsx`):** Mengoptimalkan padding/gap/logo header pada viewport `360x640` sehingga bebas *horizontal overflow*.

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

