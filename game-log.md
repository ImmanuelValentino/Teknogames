### 2026-12-25 - Koleksi Game Nusantara, Tekno Chess Mabar & 100% GA4 game_complete (26/26 Game)
- **Folder Game:** `public/games/undercover`, `public/games/werewolf`, `public/games/cahik`, `public/games/angkringan-game`, `public/games/ashes-of-oakhaven`, `public/games/dervish`
- **Deskripsi:** Menambahkan `tekno-chess` ke kategori `game-mabar-online` (total 6 game), merilis kategori koleksi `game-nusantara` untuk 12 game lokal Indonesia (`out/sitemap.xml` 39 URL), serta melengkapi hook `postMessage` penyelesaian permainan pada 6 game (tanpa mengubah arsip biner `.apk`/`.tar.gz`) agar 26/26 game memicu event GA4 `game_complete` di `GameFrame.tsx`.
- **Fitur Utama:**
  - [x] Kategori `game-nusantara` (12 game lokal, ikon SVG `MapPin`, editorial ID/EN, meta `<= 155` karakter)
  - [x] `tekno-chess` masuk `game-mabar-online` (6 game online/duel)
  - [x] 26/26 game mengirim sinyal selesai (`GAME_OVER` / `GAME_COMPLETE` / `GAME_SCORE` / `teknogames_game_over`) dengan dedupe guard
  - [x] Terverifikasi Chrome headless terisolasi (`390x844` & `1440x900`) dan unit test JS bridge (0 error, 0 overflow, 0 emoji baru)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent


### 2026-12-25 - Tekno Tetris & Tekno Memory (Mobile UX & Safari iOS / Webview Compatibility)
- **Folder Game:** `public/games/tetris`, `public/games/tekno-memory`
- **Deskripsi:** Perbaikan tata letak mobile Tekno Tetris (`390x844`) agar 0 overlap antara kotak NEXT/COMBO dengan tombol Audio/Pause & tombol virtual 180 (papan meningkat ke `204x404px`), panduan kontrol sentuh otomatis di layar awal mobile, serta perbaikan kompatibilitas Safari iOS & In-App Webview (`100dvh`, `overscroll-behavior: none`, `touch-action`, `AudioContext` unlock, `try/catch` `localStorage`, flex HUD, dan transisi kartu 2D anti-blank pada Tekno Memory).
- **Fitur Utama:**
  - [x] Responsif Mobile `390x844` (0 Overlap, 0 Horizontal Overflow, Teruji di Chrome Headless Terisolasi)
  - [x] Panduan Kontrol Sentuh Dinamis & `pointerdown` Tanpa Delay pada Tekno Tetris
  - [x] Anti-Crash `localStorage` & `AudioContext` Unlock untuk Safari iOS & In-App Webview
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent


### 2026-12-21 - Pemeliharaan Katalog: Hapus Night Market Defender (Versi Lama) & Renew Preview CABHIK
- **Folder Game:** `public/games/nightmarket-defender` (dihapus), `public/games/cahik` (preview diperbarui)
- **Deskripsi:** Menghapus permanen game `nightmarket-defender` versi terlama (rilis 2026-12-08) beserta seluruh aset yatim & entri katalognya sambil mempertahankan versi terbaru `angkringan-game`; serta memperbarui thumbnail preview `cahik` menjadi bertuliskan **"CABHIK"** secara seragam di 4 jalur aset portal (`600x400`, < 20 KB, 0 emoji).
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-21 - Tekno Fruit Ninja: Christmas Edition (Fruit Slice Christmas)
- **Folder Game:** `public/games/fruit-christmas`
- **Deskripsi:** Game aksi arkade *single-file HTML5* (`public/games/fruit-christmas/index.html`, 0 CDN, 0 emoji) bertema malam Natal bersalju dengan 10 buah & suguhan Natal beraksesoris topi Santa/pita/syal, bom berduri, power-up Kado Santa (Frost Freeze / Frenzy) & Kristal Es (pembeku bom), Mode Classic (3 nyawa lonceng SVG) & Mode Blitz (60 detik), Combo 3+ (*3x / Christmas / Jolly Combo!*), jejak pedang es biru, Web Audio Natal, Pointer Events, i18n ID/EN (`LANG_CHANGE`), `localStorage` (`teknogames_fruit_christmas_highscore`), dan `postMessage` `GAME_OVER`.
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone (0 CDN, 0 Emoji, `noindex, follow`, AdSense `ca-pub-2185327779136938`)
  - [x] Suasana Malam Natal Bersalju + Garland Lampu + 10 Buah/Suguhan Natal + Bom & 2 Power-Up
  - [x] Mode Classic (3 Lonceng SVG) & Mode Blitz (60 Detik) + Combo 3+ + Web Audio Natal
  - [x] Preview Thumbnail `600x400` (`preview.png` 9 KB & `.webp` 23 KB) + Terdaftar di Katalog, i18n, dan Editorial
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-21 - Tekno Fruit Split (Precision 50:50 Fruit Slicing)
- **Folder Game:** `public/games/fruit-split`
- **Deskripsi:** Game kasual/arkade *single-file HTML5* (`public/games/fruit-split/index.html`, 0 CDN, 0 emoji) memotong 10 buah asimetris (Semangka, Apel, Pir, Alpukat, Mangga, Pisang, Stroberi, Nanas, Pepaya, Jeruk) berdasarkan luas area eksak (*Sutherland-Hodgman polygon clipping* + *Shoelace*) hingga 1 desimal, dilengkapi Endless Mode (3 nyawa), Challenge 10 Ronde (Grade `S/A/B/C`), variasi target `50:50`/`40:60`/`30:70`, Web Audio synth, Pointer Events, i18n ID/EN (`LANG_CHANGE`), `localStorage` (`teknogames_fruit_split_highscore`), dan `postMessage` `GAME_OVER`.
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone (0 CDN, 0 Emoji, `noindex, follow`, AdSense `ca-pub-2185327779136938`)
  - [x] 10 Buah Asimetris Canvas 2D + Polygon Clipping Area Akurat (1 Desimal) + Partikel Jus
  - [x] Endless Mode (3 Nyawa) & Challenge 10 Ronde (Grade S/A/B/C) + Web Audio API Synth
  - [x] Preview Thumbnail `600x400` (`preview.png` 15 KB & `.webp` 20 KB) + Terdaftar di Katalog, i18n, dan Editorial
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-21 - Undercover: Anti-Repeat Word History & Reset Riwayat Kata
- **Folder Game:** `public/games/undercover`
- **Deskripsi:** Menambahkan pelacakan `usedWordIds` (`teknogames_undercover_used_words` di `localStorage` dan `game_state.usedWordIds` di `undercover_rooms`) agar pasangan kata tidak pernah berulang pada mode Offline maupun Online/Rematch, auto-reset khusus kategori saat 100% kata habis dengan toast non-emoji dwibahasa, serta indikator `Sisa Kata: X/Y` dan tombol `Reset Riwayat Kata` di Lobi.
- **Fitur Utama:**
  - [x] Pelacakan `usedWordIds` bersama untuk Mode Offline & Mode Online
  - [x] Auto-reset per kategori saat pool habis + toast notifikasi ID/EN (0 emoji)
  - [x] Indikator `Sisa Kata` & tombol `Reset Riwayat Kata` di Lobi Offline & Online Host
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-21 - Perbaikan Scroll Mobile (Tekno Chess & 25 Game) + Sinkronisasi i18n ID/EN
- **Folder Game:** `public/games/tekno-chess`, `public/games/undercover`, dan seluruh 25 `public/games/*/index.html`
- **Deskripsi:** Memperbaiki scroll menu `tekno-chess` di layar mobile `360x800` (scroll vertikal mulus + tombol Mulai *sticky* + padding ringkas), memperluas aturan scroll menu `#tg-mobile-viewport-fix` di 25 game ke `@media (max-height: 640px), (max-width: 640px)`, serta menyinkronkan penuh teks header, subheader, kesulitan (`Mudah/Taktis/Master`), timer, dan tombol dengan toggle `ID`/`EN` portal (`LANG_CHANGE` + `teknogame-lang`).
- **Fitur Utama:**
  - [x] Scroll mobile mulus & tombol Mulai selalu terjangkau di `360x800`
  - [x] Sinkronisasi penuh `ID` <-> `EN` pada `tekno-chess` & `undercover` tanpa bahasa campur aduk
  - [x] Terverifikasi 10/10 PASS di Chrome headless terisolasi (`360x800` & `1920x1080`)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-16 - Audit Viewport Portrait/Landscape Seluruh 25 Game
- **Folder Game:** `public/games/*` (seluruh 25 game aktif)
- **Deskripsi:** Penyeragaman `<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">` tunggal (menghapus duplikasi viewport pada 3 build Pygbag), penambahan aturan CSS scroll vertikal modal/menu pada tinggi layar pendek (`max-height: 500px`, `max-height: 100dvh; overflow-y: auto`), dan injeksi listener `orientationchange` + `visualViewport.resize` untuk sinkronisasi ukuran kanvas/DPR saat beralih ke Landscape Fullscreen.
- **Fitur Utama:**
  - [x] Viewport tunggal `viewport-fit=cover` pada 25/25 game (0 emoji baru, `noindex` & AdSense utuh)
  - [x] Scrollable overlay/menu pada layar landscape pendek (`800x360` & `844x390`)
  - [x] Sinkronisasi `orientationchange` -> `resize` (0ms, 120ms, 320ms)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-15 - Angkringan Game: Penjaga Pasar Malam
- **Folder Game:** `public/games/angkringan-game`
- **Deskripsi:** Game aksi pertahanan 2D pixel-art Nusantara dari source `Angkringan-Game-main` untuk melindungi gerobak angkringan dari gelombang Pocong, Kuntilanak, Nenek Gayung, dan Genderuwo. Dibangun ke WebAssembly via `tools/build_web.py` (Pygbag 0.9.3, mode offline `localStorage` dengan autentikasi akun lokal ber-password SHA-256 serta perbaikan rasio canvas web).
- **Fitur Utama:**
  - [x] Build WebAssembly Pygbag (`nightmarketdefender.apk` + `nightmarketdefender.tar.gz` + `index.html`)
  - [x] Mode Offline Browser `localStorage` dengan Akun Lokal Ber-Password & Perbaikan Rasio Canvas
  - [x] Meta `noindex, follow` + Canonical `/games/play/angkringan-game`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`
- **Status Akhir:** READY
- **Dibuat oleh:** Tim Game (di-build & diintegrasikan oleh AI Agent)

### 2026-12-09 - Undercover: Classified Dossier (Hotfix Multiplayer Mr. White & Voting)
- **Folder Game:** public/games/undercover
- **Perbaikan:** Guard render per-fase (`lastMrWhiteKey`, `lastVotingKey`, dll.), deadline lokal anti-clock-skew, Host-only timeout dengan grace period 4s, dukungan Enter, catch-up sync saat `SUBSCRIBED`, dan `.maybeSingle()` bebas HTTP 406; lulus simulasi E2E 5 instance Chrome terisolasi (Ronde 1 eliminasi & tebakan Mr. White -> Ronde 2 voting -> eliminasi Undercover -> Game Over) dengan 0 error.

### 2026-12-14 - Tekno Block Blast (Cyber Neon 8x8 Block Puzzle)
- **Folder Game:** public/games/tekno-block-blast
- **Deskripsi:** Game puzzle balok 8x8 *single-file HTML5* (`public/games/tekno-block-blast/index.html`, 0 CDN, 0 emoji) bertema Cyber Neon dengan Smart Piece Generator, Ghost Snap Preview, Line Clear Glow Highlight, Combo Streak + Multi-Clear + All Clear, Classic Mode & Stage Mode (target permata), kontrol Pointer Events + 62px touch drag offset + Tap-to-Place, Web Audio API synth, Auto-Save per langkah (`teknogames_block_blast_stats` & `teknogames_block_blast_session`), serta modal internal Backup/Restore Save Code (`TBB-<base64>-<checksum>`).
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone (0 CDN Eksternal, 0 Emoji, 0 `alert`/`prompt`) + AdSense `ca-pub-2185327779136938` & `noindex, follow`
  - [x] Classic & Stage Mode, Smart Piece Generator, Ghost Snap & Line Clear Glow, Combo Streak & Partikel Neon
  - [x] Auto-Save Otomatis Per Langkah + Offline Base64 Save Code (`TBB-...`) dengan Validasi Checksum
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, dan `games-editorial.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-14 - Tekno Chess (Strategy / Board Game: Vs AI, 2P Local & Online 6-Digit)
- **Folder Game:** public/games/tekno-chess
- **Deskripsi:** Game catur klasik bertema *Modern Tactical Chess* dengan 12 bidak vektor Staunton SVG, mesin aturan catur penuh (FEN, SAN, rokade, *en passant*, promosi pion SVG, skakmat, pat, materi tidak cukup, aturan 50 langkah, pengulangan 3 kali), AI Minimax + Alpha-Beta + PST 3 level (*Easy, Tactical, Master*) + Undo, mode 2P lokal dengan Auto-Flip 180 derajat, dan mode Online room 6 digit Supabase Realtime (CAS `updated_at`, Tawar Seri, Menyerah, Room Chat Broadcast, `sessionStorage` + URL sync, auto-cleanup).
- **Fitur Utama:**
  - [x] Arsitektur Modular Multi-File (`chess-engine.js`, `ai-engine.js`, `online-supabase.js`, `svg-pieces.js`, `audio.js`, `app.js`, `supabase-chess-schema.sql`)
  - [x] 12 Bidak Staunton SVG Tajam (0 Emoji, 0 Unicode Bidak) + Web Audio Synth + Modal Internal (0 `alert`/`confirm`)
  - [x] Statistik `teknogames_tekno_chess_stats` + `postMessage` `GAME_OVER` + Meta `noindex, follow` + AdSense `ca-pub-2185327779136938`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, dan `games-editorial.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-08 - Dervish (Geometric Arena & Roguelite)
- **Folder Game:** public/games/dervish
- **Deskripsi:** Game pertarungan arena geometris HTML5 (`index.html`, `styles.css`, `game-1.js`..`game-4.js`, 0 CDN) dengan mode Roguelite (pilihan kelas, skill `Q`, Essence) dan mode Singleplayer Arena (Deathmatch, Battle Royale, loadout primer/sekunder, momentum slide `Shift` + `Spasi`).
- **Fitur Utama:**
  - [x] Pure HTML5 Canvas + CSS + JS Lokal (0 CDN Eksternal, 0 `alert`/`confirm`)
  - [x] Auto-Save Skor, Audio & Kamera di `localStorage`
  - [x] Meta `noindex, follow` + Canonical `/games/play/dervish`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, dan `games-editorial.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** Tim Game (diintegrasikan oleh AI Agent)

### 2026-12-08 - Night Market Defender (Nusantara Action Defense)
- **Folder Game:** public/games/nightmarket-defender
- **Deskripsi:** Game aksi pertahanan 2D pixel-art Nusantara melawan gelombang Pocong, Kuntilanak, Nenek Gayung, dan Genderuwo. Dibangun dari source Python/Pygame ke WebAssembly via `tools/build_web.py` (Pygbag, mode offline `localStorage` tanpa backend server) dengan 4 karakter penjaga dan upgrade kuliner lokal.
- **Fitur Utama:**
  - [x] Build WebAssembly Pygbag (`nightmarketdefender.apk` + `nightmarketdefender.tar.gz` + `index.html`)
  - [x] Mode Offline Browser `localStorage` Tanpa Ketergantungan Backend Server
  - [x] Meta `noindex, follow` + Canonical `/games/play/nightmarket-defender`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, dan `games-editorial.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** Tim Game (di-build & diintegrasikan oleh AI Agent)

### 2026-12-08 - Mech Protocol: Overdrive (Sci-Fi Horde Survival)
- **Folder Game:** public/games/mech-protocol-overdrive
- **Deskripsi:** Game aksi bertahan hidup sci-fi single-file HTML5 (`public/games/mech-protocol-overdrive/index.html`, 0 CDN): 5 karakter Mech, 12 senjata dasar + 8 evolusi ultimate + 10 passive trait, 3 sektor pertempuran, 6 skin Mech, Hangar Armory upgrade permanen, Daily/Weekly Directives, percepatan 1x/2x/3x (`TAB`), dan Auto-Upgrade (`Z`). Disesuaikan ke mode statis (`localStorage` + `postMessage` `GAME_OVER` tanpa endpoint `/api/*`).
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone (0 CDN Eksternal, 0 `alert`/`confirm`)
  - [x] Auto-Save `localStorage` + Sinkronisasi Skor `GAME_OVER` ke Papan Rekor Portal
  - [x] Meta `noindex, follow` + Canonical `/games/play/mech-protocol-overdrive`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, dan `games-editorial.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** Tim Game (diintegrasikan oleh AI Agent)

### 2026-12-08 - CAHIK: Cindaku Arena (Multiplayer Social Deduction RPG)
- **Folder Game:** public/games/cahik
- **Deskripsi:** Game eksplorasi peta Desa Cindaku 2D real-time multiplayer + deduksi sosial (Cindaku, Villager, Seer, Bodyguard, Hunter, Mayor) yang dikompilasi dari Python/Pygame ke WebAssembly (Pygbag `templates/cahik.tmpl`) dengan autentikasi & room realtime Supabase.
- **Fitur Utama:**
  - [x] Build WebAssembly Pygbag (`cabhik-main.apk` + `cabhik-main.tar.gz` + `index.html`)
  - [x] Meta `noindex, follow` + Canonical `/games/play/cahik`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, dan `games-editorial.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** Tim Game (di-build & diintegrasikan oleh AI Agent)

### 2026-12-08 - Ashes of Oakhaven: The Hollow Crown (2D Action RPG)
- **Folder Game:** public/games/ashes-of-oakhaven
- **Deskripsi:** Game 2D Action RPG berlatar dunia fantasi gelap Oakhaven (desa aman, 5 stage wilayah, 2 dungeon, pertarungan bos, NPC quest, toko, tas inventaris, tebasan pedang, skill Ash Cleave, dan Perfect Dodge Slow-Mo). Diintegrasikan ke struktur slug portal dengan penyimpanan `localStorage` (`oakhaven_save_v1`) tanpa ketergantungan endpoint PHP.
- **Fitur Utama:**
  - [x] Integrasi HTML5 Canvas 2D + Aset Lokal (0 CDN Eksternal, 0 `alert`/`confirm`)
  - [x] Auto-Save Progres RPG di `localStorage` (`js/storage.js` mode statis tanpa 404 PHP)
  - [x] Meta `noindex, follow` + Canonical `/games/play/ashes-of-oakhaven`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `games-data.ts`, `dictionaries.ts`, dan `games-editorial.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** Tim Game (diintegrasikan oleh AI Agent)

### 2026-12-08 - Buah Nusantara Merge (Physics Drop & Merge Tropical Puzzle)
- **Folder Game:** public/games/buah-nusantara-merge
- **Deskripsi:** Game Teka-Teki / Kasual Single-File HTML5 (public/games/buah-nusantara-merge/index.html) dengan fisika tumbukan lingkaran 2D multi-substep: menggabungkan 9 tingkatan buah Nusantara (Duku, Rambutan, Salak, Manggis, Belimbing, Jambu Merah, Mangga Harumanis, Nanas, hingga Durian Raja), ledakan jackpot Double Durian +150, garis batas bahaya 2 detik, combo berantai, Web Audio synth + mute toggle, kontrol sentuh & keyboard (A/D/Panah + Spasi), skor `teknogames_buah-nusantara-merge_highscore` + `postMessage` `GAME_OVER`.
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone (0 CDN, 0 Emoji) + AdSense Auto Ads `ca-pub-2185327779136938`
  - [x] 9 Tingkat Buah Nusantara dengan Grafis Vektor Canvas 2D & Animasi Roll
  - [x] Web Audio Pop Synth, Dukungan ID/EN (`LANG_CHANGE`), & UI Adaptif `360x640`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Terdaftar di `src/lib/games-data.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-08 - Smash Badminton: Istora Clash (Sports Badminton 1P & 2P)
- **Folder Game:** public/games/smash-badminton
- **Deskripsi:** Game Olahraga Bulu Tangkis 2D Single-File HTML5 (public/games/smash-badminton/index.html) berlatar arena Istora dengan fisika hambatan udara shuttlecock (*exponential drag + gravity*), 3 variasi pukulan (Lob, Net Dropshot, Jumping Smash), 3 level AI (Klub, Pelatnas, Juara Dunia), Mode Duel Lokal 2 Pemain (1 keyboard), kontrol tombol sentuh mobile lengkap, Web Audio synth, skor `teknogames_smash-badminton_highscore` + `postMessage` `GAME_OVER`.
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone (0 CDN, 0 Emoji) + AdSense Auto Ads `ca-pub-2185327779136938`
  - [x] Fisika Shuttlecock Aerodinamis, Net Tape Bounce, Jumping Smash + Camera Shake
  - [x] Mode Turnamen 1P (3 Tier AI) & Mode 2P Lokal + Kontrol Sentuh `360x640`
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Kategori `sports` di `src/lib/games-data.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-08 - Garuda Penalty: Adu Penalti Nusantara (Sports Shootout 1P & 2P)
- **Folder Game:** public/games/garuda-penalty
- **Deskripsi:** Game Olahraga Sepak Bola Single-File HTML5 (public/games/garuda-penalty/index.html) berlatar stadion malam Gelora: 3 babak turnamen melawan kiper AI progresif (Zona Nusantara, Semifinal Asia, Final Dunia) dengan format best-of-5 + sudden death, peran bergantian Penendang (drag/swipe/powerbar/curve) & Kiper (membaca *telegraph* gerak penendang), serta Mode Duel Lokal 2 Pemain (*blind pick* bergantian), Web Audio synth, skor `teknogames_garuda-penalty_highscore` + `postMessage` `GAME_OVER`.
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone (0 CDN, 0 Emoji) + AdSense Auto Ads `ca-pub-2185327779136938`
  - [x] Mode Turnamen 1P (3 Babak Progresif) & Mode 2P Lokal Blind-Pick + Sudden Death
  - [x] Efek Jaring Melentur, Penonton Stadion, Kontrol Sentuh & Keyboard Lengkap
  - [x] Preview Thumbnail `600x400` (`preview.png` & `.webp`) + Kategori `sports` di `src/lib/games-data.ts`
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-12-07 - Tekno Tetris: Cyber Neon Competitive Stacker (SRS+, 7-Bag, Handling)
- **Folder Game:** public/games/tetris
- **Deskripsi:** Game baru bergenre Puzzle / Arcade kompetitif Single-File HTML5 (public/games/tetris/index.html) mengadopsi standar fisika TETR.IO: board 10x20 + 20 baris buffer, 7-Bag randomizer, SRS+ wall kick (termasuk I-piece simetris dan rotasi 180 derajat), Lock Delay 500ms (maks 15 move reset), sub-frame DAS/ARR/SDF handling dengan menu pengaturan (	eknogames_tetris_handling), deteksi T-Spin (Mini/Single/Double/Triple), B2B 1.5x, Combo, All Clear, Web Audio API synth, dan skor 	eknogames_tetris_highscore + postMessage GAME_OVER.
- **Fitur Utama:**
  - [x] Single-File HTML5 Standalone + Header AdSense Auto Ads ca-pub-2185327779136938
  - [x] Fisika SRS+, 7-Bag, Lock Delay 500ms (15-Move Reset), & Sub-Frame DAS/ARR/SDF
  - [x] Kontrol Keyboard Penuh (preventDefault Arrow/Space) + Gestur & Tombol Virtual Mobile
  - [x] T-Spin, B2B, Combo, All Clear & Web Audio API Synth
  - [x] Preview Thumbnail 600x400 (preview.png & .webp) + Terdaftar di src/lib/games-data.ts
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-12-07 - Undercover: Classified Dossier (Offline & Online Multiplayer Supabase)
- **Folder Game:** public/games/undercover
- **Deskripsi:** Game baru bergenre Social Deduction / Party Game bertema Modern Spy / Classified Dossier untuk 4–20 pemain dalam Mode Offline (Pass-and-Play 1 perangkat) maupun Mode Online Multiplayer via Supabase Realtime (undercover_rooms). Dilengkapi 64 pasang kata universal dalam 4 kategori, peran Civilian, Undercover, dan Mr. White (beserta kesempatan tebakan terakhir 20 detik), anti-spam Create/Join CAS, isolasi sesi multi-tab (sessionStorage + URL param), penanganan Back browser & ghost player, countdown voting 45 detik dengan indikator 10 detik terakhir, rekap voting 6 detik, Room Chat Realtime Broadcast, dan toggle Hide/Unhide kata pribadi.
- **Fitur Utama:**
  - [x] Arsitektur Modular Multi-File (index.html, styles.css, config.js, words-data.js, svg-icons.js, udio.js, pp.js, offline-engine.js, online-supabase.js, supabase-undercover-schema.sql)
  - [x] 64 Pasang Kata Universal (4 Kategori + Campuran) & Auto-Balance 4–20 Pemain
  - [x] Mode Online Multiplayer Supabase CAS + Realtime + Broadcast Room Chat
  - [x] Mode Offline Pass-and-Play 1 Perangkat + Layar Transisi Aman
  - [x] Preview Thumbnail 600x400 (preview.png & .webp) + Terdaftar di src/lib/games-data.ts
  - [x] Zero-Emoji Policy 100% Ikon SVG Kustom & ca-pub-2185327779136938 AdSense Header
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-12-05 - Werewolf: Anti-Spam Create/Join, Browser Back & Ghost Cleanup, serta Indikator 10 Detik Voting
- **Folder Game:** public/games/werewolf
- **Deskripsi:** Menerapkan 3 perbaikan dan fitur pada Mode Online Werewolf: (1) Lock isCreatingRoom/isJoiningRoom dengan disable tombol + status loading dan CAS idempotency check di joinRoom untuk mencegah spam click membuat room ganda atau duplikat pemain, (2) Penanganan tombol Back browser (popstate) dengan modal konfirmasi keluar room, sinyal darurat pagehide/eforeunload via etch(..., { keepalive: true }), serta pembersihan/skip *ghost player* dan migrasi Host otomatis saat timeout atau transisi ronde, dan (3) Banner peringatan 10 detik terakhir pada fase voting (#votingUrgentWarning) yang menampilkan daftar nama pemain hidup yang belum memilih secara real-time dengan ikon lertTriangle SVG.
- **Fitur Utama:**
  - [x] Anti-Spam Lock & CAS Idempotency pada Create/Join Room
  - [x] Penanganan Browser Back (popstate), Keepalive pagehide, & Ghost Player Auto-Cleanup
  - [x] Indikator Pemain Belum Voting pada 10 Detik Terakhir (Zero-Emoji SVG)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-11-30 - Werewolf: Fitur Host Kick Pemain di Lobi Online
- **Folder Game:** public/games/werewolf
- **Deskripsi:** Menambahkan tombol Kick (cross SVG) di daftar pemain lobi khusus Host untuk mengeluarkan pemain tamu secara real-time (kickOnlinePlayer) beserta auto-balance role dan modal pemberitahuan #onlineNoticeModal untuk pemain yang dikeluarkan.
- **Fitur Utama:**
  - [x] Tombol Kick Pemain di Lobi Khusus Host (cross SVG)
  - [x] Sinkronisasi Hapus Pemain & Auto-Balance Role via OCC
  - [x] Modal Pemberitahuan In-Game untuk Pemain yang Di-Kick
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-11-30 - Werewolf: Hotfix Restore Session Saat Ctrl+R (Hapus Sisa ipKey & Sync Parent URL)
- **Folder Game:** public/games/werewolf
- **Deskripsi:** Memperbaiki bug ReferenceError: ipKey is not defined pada 
estoreSessionOnLoad() di online-supabase.js yang menyebabkan pemulihan sesi gagal secara diam-diam saat halaman di-refresh (Ctrl+R), serta menyinkronkan parameter URL ?room=...&pid=... ke window.parent (jika dimainkan di dalam iframe /play/werewolf).
- **Fitur Utama:**
  - [x] Fix ReferenceError: ipKey pada 
estoreSessionOnLoad()
  - [x] Sinkronisasi Parameter ?room=&pid= ke Parent Frame
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-11-30 - Werewolf: Per-Tab Session (sessionStorage + URL Param) & Penghapusan IP Lock
- **Folder Game:** public/games/werewolf
- **Deskripsi:** Mengubah manajemen sesi online Werewolf di online-supabase.js dari localStorage + IP publik (pi.ipify.org) menjadi kombinasi sessionStorage per-tab dan URL parameter (?room=...&pid=...). Perubahan ini memungkinkan pemain membuka banyak tab Chrome sekaligus untuk testing maupun mabar dalam 1 jaringan WiFi tanpa bentrok *auto-rejoin* IP, sekaligus tetap mempertahankan sesi saat tab di-refresh atau dibuka kembali (Ctrl+Shift+T).
- **Fitur Utama:**
  - [x] Isolasi Sesi Per-Tab via sessionStorage + URL Param ?room=&pid=
  - [x] Tahan Refresh & Reopen Tab tanpa Kehilangan Sesi
  - [x] Bebas Bentrok Multi-Tab & 1 Jaringan WiFi (Tanpa Lookup pi.ipify.org)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-11-28 - [DELETED] Lembah Bromo: Hang Glider
- **Folder Game:** public/games/lembah-bromo (DIHAPUS)
- **Deskripsi:** Game lembah-bromo telah dihapus dari direktori public/games/lembah-bromo/, registrasi katalog di src/lib/games-data.ts, serta output statis out/ atas permintaan pengguna.
- **Fitur Utama:**
  - [x] Penghapusan direktori public/games/lembah-bromo/
  - [x] Penghapusan entri lembah-bromo dari src/lib/games-data.ts
- **Status Akhir:** REMOVED
- **Dibuat oleh:** AI Agent
### 2026-11-28 - Werewolf: Hotfix Tombol Keluar Room (Custom Modal Anti-Sandbox)
- **Folder Game:** public/games/werewolf
- **Deskripsi:** Mengganti pemanggilan window.confirm() pada tombol Keluar Room (tnHudLeaveRoom dan tnLeaveOnlineRoom) dengan modal konfirmasi in-game #leaveRoomConfirmModal, karena iframe portal di GameFrame.tsx tidak mengaktifkan llow-modals sehingga confirm() selalu mengembalikan alse.
- **Fitur Utama:**
  - [x] Modal Konfirmasi Keluar Room In-Game (#leaveRoomConfirmModal)
  - [x] Kompatibel dengan Iframe Sandbox Portal TeknoGame
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-11-28 - Werewolf: Custom Max Players, Voting Countdown, Role Privacy Toggle, Vote Result Pause & Dead Target Fix
- **Folder Game:** public/games/werewolf
- **Deskripsi:** Pembaruan 5 fitur dan perbaikan bug pada game Werewolf (Mode Online & Offline): (1) Host dapat mengatur batas maksimal pemain room (max_players 5-30) di lobi beserta validasi join dan tombol Mulai Game, (2) Timer hitung mundur otomatis 45 detik pada fase voting dengan auto-advance saat waktu habis menggunakan guard isSubmittingVote dan Optimistic Concurrency Control, (3) Tombol toggle Hide/Unhide peran pribadi (eye/eyeOff SVG) di HUD atas dan modal info peran, (4) Jeda rekap hasil voting 6 detik di #screenVoteResult dengan progress bar sebelum lanjut ke fase berikutnya (Online & Offline), serta (5) Filter ketat live === true dan status !== 'dead' serta validasi submit agar pemain yang sudah gugur tidak bisa dipilih pada malam berikutnya.
- **Fitur Utama:**
  - [x] Custom Max Players Room oleh Host (5-30 Pemain) + Validasi Join
  - [x] Countdown Otomatis Fase Voting 45 Detik & Auto-Advance Anti-AFK
  - [x] Toggle Hide/Unhide Personal Role Anti-Intip (Zero-Database Local State)
  - [x] Layar Rekap Hasil Voting 6 Detik + Progress Bar (Online & Offline)
  - [x] Filter Ketat & Validasi Target Hidup pada Aksi Malam (Bodyguard, Werewolf, Seer, Hunter)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
### 2026-11-26 - Werewolf: Auto-Shuffle Role, Room Chat Broadcast, Hemat Query Supabase, Session IP Auto-Restore, & Keluar Room
- **Folder Game:** `public/games/werewolf`
- **Deskripsi:** Revisi dan optimasi besar pada game Werewolf: menghapus fase pilih kartu manual di mode online & offline (role langsung diacak dan dibagikan otomatis saat game mulai), menambahkan Room Chat diskusi berbasis Supabase Realtime Broadcast (dengan toggle Host dan pemisahan Dead/Spectator Chat), menghentikan polling 1.2 detik agar hemat query Supabase, menambahkan auto-restore sesi berbasis IP publik + fallback Device ID di `localStorage`, serta mengaktifkan tombol Keluar Room persisten di HUD dengan transfer Host otomatis dan pembersihan room kosong.
- **Fitur Utama:**
  - [x] Auto-Shuffle & Distribusi Role Langsung (`status: 'playing'`, `sub_phase: 'role_reveal'`) tanpa grid kartu tertutup
  - [x] Room Chat Diskusi Ephemeral via Supabase Realtime Broadcast + Dead/Spectator Chat + Toggle Host
  - [x] Zero Polling + CAS State Lokal (`updateRoomStateAtomically`) + Debounce Role Config 300ms
  - [x] Session Cache Berbasis IP Publik + Fallback Device ID untuk Auto-Reconnect Saat Refresh
  - [x] Tombol Keluar Room Persisten di HUD dengan Transfer Host & Cleanup Room Kosong
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-24 - Sinkronisasi Fitur 2 Bahasa (ID / EN) ke Seluruh 13 Game HTML5
- **Folder Game:** `src/components/game/GameFrame.tsx`, `public/games/*` (seluruh 13 game)
- **Deskripsi:** Menghubungkan sistem pergantian bahasa portal (`teknogame-lang` di `localStorage`, event `storage`, dan `postMessage` `{ type: "LANG_CHANGE", lang }` dari `GameFrame.tsx`) ke seluruh 13 game HTML5 (`becak-drift`, `candi-stacker`, `circuit-flow`, `cyber-bird`, `kapal-feri`, `kopi-klotok`, `layangan-sanur`, `lembah-bromo`, `nusantara-runner`, `packing-master`, `pasar-terapung`, `tekno-memory`, `werewolf`). Setiap game otomatis mengikuti bahasa aktif saat dimuat maupun saat tombol ID/EN di Navbar diklik secara langsung tanpa perlu reload.
- **Fitur Utama:**
  - [x] Sinkronisasi `postMessage` (`LANG_CHANGE`) pada `GameFrame.tsx` saat `lang` berubah dan saat `iframe` selesai dimuat (`onLoad`)
  - [x] Pembacaan preferensi awal dari `localStorage` (`teknogame-lang`) + listener `message` & `storage` di masing-masing game
  - [x] Kamus I18N (ID/EN) internal untuk HUD, modal mulai/selesai, kontrol, pesan dinamis, dan label Canvas tanpa dependensi eksternal maupun emoji
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-21 - Fitur CMS Indexing & Ranking Game (/manage-games)
- **Folder Game:** `src/app/manage-games`, `src/lib/cms-supabase.ts`, `src/app/page.tsx`
- **Deskripsi:** Menambahkan sistem Content Management System (CMS) untuk indexing dan kurasi urutan game dari Top 1 hingga terakhir. Urutan dikontrol penuh oleh Admin melalui panel `/manage-games` dengan antarmuka drag-and-drop dan tombol geser. Game yang ditempatkan pada posisi Top 1 secara otomatis menjadi Kartu Utama di Hero Banner Beranda, dan susunan katalog game langsung menyesuaikan secara instan melalui Supabase database (`cms_settings`).
- **Fitur Utama:**
  - [x] Panel CMS di rute `/manage-games` terlindungi kata sandi rahasia Supabase
  - [x] Antarmuka Drag-and-Drop Native + Tombol Geser Panah Cepat & Shortcut "Jadikan Top 1"
  - [x] Live Highlight Box untuk memantau game pemegang posisi Top 1 Hero Homepage
  - [x] Sinkronisasi instan ke Beranda: Top 1 menjadi Hero Banner, Top 2 kartu kedua, katalog tersusun berurutan
  - [x] Fitur Ganti Kata Sandi Admin langsung ke database Supabase
  - [x] Zero-Emoji Policy 100% menggunakan Lucide React icons
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Werewolf: Hotfix Tembakan Pemburu & Penanganan Tombol Diskusi Online
- **Folder Game:** `public/games/werewolf`
- **Deskripsi:** Memperbaiki 3 isu pada fase siang game Werewolf: (1) Menghilangkan teks anomali 'PEMBURU () GUGUR!' yang muncul saat malam damai akibat kebocoran elemen panel, (2) Memastikan panel dan tombol 'Lepaskan Tembakan Terakhir' HANYA muncul pada layar pemain Pemburu (Hunter) yang benar-benar gugur dan disembunyikan secara absolut untuk pemain lain atau saat malam damai, serta (3) Mengaktifkan fungsi klik tombol 'Lewati Diskusi' dan 'Lanjut ke Voting' di Mode Online bersama sinkronisasi hitung mundur timer diskusi 120 detik.
- **Fitur Utama:**
  - [x] Rule CSS Global `.hidden { display: none !important; }` dan proteksi inline style
  - [x] Isolasi Panel Tembakan Terakhir Khusus Hunter yang Gugur
  - [x] Fungsionalitas Tombol Lewati Diskusi (Host Skip Controller)
  - [x] Timer Countdown Diskusi Siang 120 Detik Online Realtime
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Werewolf: Bugfix Seer Single-Lock, Timer 30 Detik Malam, & Sinkronisasi Role Realtime
- **Folder Game:** `public/games/werewolf`
- **Deskripsi:** Memperbaiki 3 isu gameplay pada game Werewolf: (1) Membatasi Seer hanya dapat mengklik/melihat 1 identitas per malam dengan langsung mengunci dan menonaktifkan kartu target lainnya, (2) Menambahkan pembatasan waktu giliran aksi malam 30 detik (auto-submit/auto-skip saat waktu habis) serta menampilkan status peran yang sedang beraksi dan countdown waktu giliran di layar tunggu pemain lain, dan (3) Memperbaiki sinkronisasi perubahan jumlah role di room master agar user/guest lain di lobi dapat langsung melihat perubahan secara real-time via dual-sync (Realtime + Polling 1 detik).
- **Fitur Utama:**
  - [x] Seer Single-Target Lock (hanya 1 klik terawang per malam, kartu lain langsung nonaktif)
  - [x] Batas Waktu Giliran Aksi Malam 30 Detik + Auto-Submit Timeout
  - [x] Layar Tunggu Malam Informatif (Pemberitahuan Peran yang Sedang Beraksi + Timer Sisa)
  - [x] Sinkronisasi Role Lobi Realtime untuk Seluruh User/Guest (Dual-Sync Realtime + Polling)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Werewolf: Online Multiplayer Supabase & Modular Architecture Upgrade
- **Folder Game:** `public/games/werewolf`
- **Deskripsi:** Pembaruan besar game Werewolf dengan menambahkan fitur Mode Online Multiplayer berbasis Supabase Realtime dengan sistem Room Kode 6 Digit Temporary, sambil mempertahankan Mode Offline (Pass-and-Play 1 HP) secara penuh. Arsitektur game dipecah menjadi multi-file modular (`index.html`, `styles.css`, `app.js`, `offline-engine.js`, `online-supabase.js`, `svg-icons.js`, `config.js`) dengan tema visual Dark Gothic Bloody Color, pemilihan kartu acak/terkunci (Single Pick Lock), siklus malam single-target, voting rahasia, auto-cleanup room, dan skema migrasi database SQL `supabase-werewolf-schema.sql`.
- **Fitur Utama:**
  - [x] Mode Online Multiplayer (Room Kode 6 Digit Temporary via Supabase Realtime)
  - [x] Mode Offline (Pass-and-Play 1 HP) Lengkap
  - [x] Arsitektur Modular Multi-File Terpisah & Bersih Bebas Bug
  - [x] Kunci 1 Pilihan (Single Pick Lock) & Tombol Pilih Acak (Random)
  - [x] Sinkronisasi Siklus Malam & Siang (Single-Target Rule: Bodyguard, Werewolf, Seer, Hunter)
  - [x] Skema SQL Lengkap (`supabase-werewolf-schema.sql`) dengan RLS & Publikasi Realtime
  - [x] Pembersihan Room Otomatis (Auto-Delete saat Game Over & Garbage Collection > 2 jam)
  - [x] Tema Dark Gothic Bloody Color Responsif (Mobile 360x800 & Desktop)
  - [x] Zero-Emoji Policy 100% Menggunakan Ikon SVG Vektor Kustom
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - [DELETED] Kamus Kelana: Kata Tersembunyi (Dihapus Permanen)
- **Folder Game:** `public/games/kamus-kelana` (DIHAPUS)
- **Deskripsi:** Game teka-teki kata tersembunyi nusantara beserta seluruh konsep idenya telah dihapus secara permanen dari direktori game, katalog website utama, dan dokumen konsep ide (`list-game2.md`) atas instruksi pengguna.
- **Fitur Utama:**
  - [x] Penghapusan direktori `public/games/kamus-kelana/` dan aset preview
  - [x] Penghapusan registrasi game dari `src/lib/games-data.ts`
  - [x] Penghapusan styling gradient kartu dari `src/components/game/GameCard.tsx`
  - [x] Penghapusan konfigurasi generator preview dari `scripts/generate-all-previews.js`
  - [x] Pembersihan seluruh konsep & ide game dari dokumen `list-game2.md`
- **Status Akhir:** REMOVED
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Werewolf: Malam & Desa (Remake Interaktif 5-15 Pemain)
- **Folder Game:** `public/games/werewolf`
- **Deskripsi:** Remake penuh sistem moderator otomatis Werewolf untuk 5-15 pemain dalam 1 perangkat: input nama dinamis & auto-balance role, grid pemilihan kartu peran interaktif (3D flip card) dengan layar transisi aman (Privacy Screen), siklus malam berurutan (Bodyguard anti-spam 2 malam berturut-turut, Werewolf melihat rekan serigala, Seer terawang instan), pengumuman fajar, skill kematian tembakan balasan Hunter, timer diskusi desa (2-3 menit), serta sidang voting eksekusi siang.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Input Dinamis 5-15 Pemain + LocalStorage Persistence
  - [x] Pemilihan Kartu Interaktif (3D Card Pick & Flip Animation)
  - [x] Layar Transisi Aman (Privacy Screen Anti-Intip)
  - [x] Siklus Malam Berurutan & Dummy Screen Simulasi
  - [x] Skill Pembalasan Hunter Saat Gugur
  - [x] Timer Diskusi Desa & Voting Sidang Gantung
  - [x] Ilustrasi Vektor SVG Kustom (Zero-Emoji) & Web Audio API Synth
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Circuit Flow: PCB Circuit Trace & Algorithm Upgrade
- **Folder Game:** `public/games/circuit-flow`
- **Deskripsi:** Peningkatan besar pada visual dan logika koneksi sirkuit: jalur kini mengadopsi jejak tembaga PCB (*copper trace*, *circuit core*, dan *flowing electron pulse* dinamis), algoritma interaksi jalur bebas bug berbasis standar Pou Connect & Flow Free (backtracking otomatis, penimpaan tabrakan jalur, kalkulasi cakupan grid), serta 9 level puzzle yang diverifikasi 100% solvable menggunakan solver backtracking.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] PCB Circuit Trace Visuals with Flowing Electrons Animation
  - [x] Bug-Free Path Routing Logic & Automatic Backtracking
  - [x] 100% Verified Solvable Levels via Backtracking Solver
  - [x] Scoring, Grid Coverage Bonus & High Score (`teknogames_circuit-flow_highscore`)
  - [x] Web Audio API Synthesizer & Toggle Audio Mute
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - [DELETED] Batik Flow (Dihapus Permanen)
- **Folder Game:** `public/games/batik-flow` (DIHAPUS)
- **Deskripsi:** Game Batik Flow telah dihapus permanen dari direktori public, katalog web utama, dan sistem navigasi atas instruksi mutlak pengguna. Aturan larangan permanen ditambahkan pada AGENTS.md (Bagian 8) dan game-guide.md (Bagian 9) yang melarang pembuatan kembali game bertema batik atau konsep sambung alur serupa.
- **Fitur Utama:**
  - [x] Penghapusan folder `public/games/batik-flow/` dan aset terkait
  - [x] Penghapusan registrasi game dari `src/lib/games-data.ts` dan `GameCard.tsx`
  - [x] Penambahan klausul blacklist permanen di `AGENTS.md` & `game-guide.md`
- **Status Akhir:** DELETED / REMOVED PERMANENTLY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Werewolf: Malam & Desa
- **Folder Game:** `public/games/werewolf`
- **Deskripsi:** Game companion deduksi sosial misteri malam desa nusantara dengan dua mode: Mode Detektif Solo menganalisis alibi kebohongan serigala dan Mode Pass & Play pesta (Werewolf, Seer, Bodyguard, Villager) dengan voting sidang siang.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_werewolf_highscore`)
  - [x] Visual Asset (Deep Dark UI + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Lonceng desa tengah malam, lolongan malam, palu sidang) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Kamus Kelana: Kata Tersembunyi
- **Folder Game:** `public/games/kamus-kelana`
- **Deskripsi:** Teka-teki tebak kata jelajah destinasi nusantara (Bali, Bromo, Toba, Komodo, Raja Ampat) menggunakan roda kompas huruf interaktif dengan garis neon cyan, tombol acak, dan bantuan petunjuk.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_kamus-kelana_highscore`)
  - [x] Visual Asset (Canvas 2D Wheel + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Tone tangga nada tiap sambungan huruf, success chime chord, error buzz) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Pasar Terapung: Fruit Catch
- **Folder Game:** `public/games/pasar-terapung`
- **Deskripsi:** Game arcade menangkap komoditas buah lokal segar (Pisang, Durian, Rambutan, Belimbing) dari atas perahu jukung di Sungai Martapura Banjarmasin, menghindari kayu hanyut dan batu sungai tajam dengan sistem kombo bertingkat.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_pasar-terapung_highscore`)
  - [x] Visual Asset (Canvas 2D Riak Air + Jukung Tradisional + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Cipratan air, plop tangkap buah, benturan kayu, kombo chime) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Lembah Bromo: Hang Glider
- **Folder Game:** `public/games/lembah-bromo`
- **Deskripsi:** Permainan momentum lereng bukit pasir bergelombang (Tiny Wings style) menerbangkan gantole melintasi kaldera Bromo, menukik di lereng turun untuk melontarkan glider tinggi ke angkasa menghindari badai pasir kawah.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_lembah-bromo_highscore`)
  - [x] Visual Asset (Canvas 2D Sunrise Bromo + Glider Trail + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Desau angin tukik, launch swoosh, kristal belerang ping) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Kopi Klotok: Barista Rhythm
- **Folder Game:** `public/games/kopi-klotok`
- **Deskripsi:** Permainan ritme ketukan barista warung kopi klotok Jogja pada 3 jalur rel tetesan air mendidih dan biji kopi sangrai menuju cangkir tanah liat dengan kombo bertingkat.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_kopi-klotok_highscore`)
  - [x] Visual Asset (Canvas 2D + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Chime seduh, tap good, miss, crash) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Layangan Sanur: Wind Battle
- **Folder Game:** `public/games/layangan-sanur`
- **Deskripsi:** Pertarungan adu tarik-ulur layangan bebean khas Pantai Sanur Bali di udara dengan mekanisme manajemen tensi benang dan manuver menukik pemotong benang lawan.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_layangan-sanur_highscore`)
  - [x] Visual Asset (Canvas 2D + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Desau angin, whistle benang, snap cut) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Batik Flow: Sambung Canting
- **Folder Game:** `public/games/batik-flow`
- **Deskripsi:** Teka-teki logika memutar 16 ubin jalur lilin malam canting tembaga agar terhubung membentuk 3 motif adiluhung batik nusantara (Parang Rusak, Kawung, Mega Mendung).
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_batik-flow_highscore`)
  - [x] Visual Asset (Canvas 2D + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Tick putar, droplet flow, victory arpeggio) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Candi Stacker: Megalitikum
- **Folder Game:** `public/games/candi-stacker`
- **Deskripsi:** Permainan presisi menyusun tumpukan balok batu andesit bertingkat candi Borobudur dengan fisika pemotongan balok berlebih dan bonus kombo tumpukan sempurna.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_candi-stacker_highscore`)
  - [x] Visual Asset (Canvas 2D + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Thud batu, kencring sempurna, slice cut) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Becak Drift: Malioboro Rush
- **Folder Game:** `public/games/becak-drift`
- **Deskripsi:** Balapan drifting becak modern menembus lorong Malioboro Jogja, menghindari andong dan pot bunga jalanan dengan sistem pengganda skor kombo drift.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_becak-drift_highscore`)
  - [x] Visual Asset (Canvas 2D + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Bel becak, decitan drift, tabrakan) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Packing Master: Koper Rapi
- **Folder Game:** `public/games/packing-master`
- **Deskripsi:** Teka-teki penataan barang bawaan traveling ke dalam koper bagasi dengan 4 level petak matriks (3x4 s.d 5x5), fitur rotasi barang 90 derajat, dan batas waktu hitung mundur.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_packing-master_highscore`)
  - [x] Visual Asset (SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Pop item, tick putar, snap petak, victory) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Kapal Feri: Island Hopper
- **Folder Game:** `public/games/kapal-feri`
- **Deskripsi:** Navigasi petualangan kemudi kapal feri menyeberangi Selat Sunda (Merak ke Bakauheni), bermanuver menghindari karang laut tajam dan menyelamatkan pelampung darurat hingga sandar di dermaga.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_kapal-feri_highscore`)
  - [x] Visual Asset (Canvas 2D + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Klakson foghorn feri, pelampung, ombak, crash) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-20 - Nusantara Runner: Escape to Bali
- **Folder Game:** `public/games/nusantara-runner`
- **Deskripsi:** Endless runner arkade melintasi Malioboro, Bromo, hingga Pantai Kuta dengan rintangan bertingkat (lompat dan meluncur), pengumpulan tiket koin kapal, dan akselerasi kecepatan dinamis.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage: `teknogames_nusantara-runner_highscore`)
  - [x] Visual Asset (Canvas 2D + SVG Zero-Emoji) & Preview Thumbnail (preview.png)
  - [x] Web Audio API Synthesizer (Jump chirp, slide swoosh, coin chime, hit) & Audio Toggle
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-19 - Circuit Flow
- **Folder Game:** `public/games/circuit-flow`
- **Deskripsi:** Permainan teka-teki logika menghubungkan simpul terminal warna sirkuit neon tanpa saling menyilang kabel. Selesaikan 9 level matriks sirkuit dengan berbagai tingkat kerumitan.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage)
  - [x] Visual Asset (.webp/Canvas) & Preview Thumbnail (preview.png)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-19 - Tekno Memory
- **Folder Game:** `public/games/tekno-memory`
- **Deskripsi:** Permainan pencocokan memori sirkuit dengan sistem scaling ukuran grid bertahap (2x2 hingga 4x4) dan batas waktu hitung mundur. Dilengkapi ikon teknologi SVG bersih tanpa emoji.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage)
  - [x] Visual Asset (.webp/SVG) & Preview Thumbnail (preview.png)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent

### 2026-11-19 - Cyber Bird
- **Folder Game:** `public/games/cyber-bird`
- **Deskripsi:** Permainan arcade kendali drone siber melintasi pilar neon dengan akselerasi kecepatan horizontal bertahap setiap kelipatan skor.
- **Fitur Utama:**
  - [x] Gameplay HTML5 Single File (Responsive Mobile & Desktop)
  - [x] Scoring & High Score System (Local Storage)
  - [x] Visual Asset (.webp/Canvas) & Preview Thumbnail (preview.png)
- **Status Akhir:** READY
- **Dibuat oleh:** AI Agent
