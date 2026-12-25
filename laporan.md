### [2026-12-25 15:52] - Fullstack - Koleksi Game Nusantara, Tekno Chess Mabar & 100% GA4 game_complete (26/26 Game)
- **Kondisi Sebelum:** Kategori `game-mabar-online` baru memuat 5 game (belum memasukkan `tekno-chess`), koleksi `game-nusantara` untuk 12 game lokal Indonesia belum tersedia, dan 6 game (`werewolf`, `undercover` online dedupe + `GAME_SCORE`, `cahik`, `angkringan-game`, `ashes-of-oakhaven`, `dervish`) belum mengirim sinyal selesai yang diproses `GameFrame.tsx`.
- **Perubahan Sesudah:** Menyusun SDD di `docs/specs/nusantara-and-ga4-completion/`; menambahkan `game-nusantara` (ikon SVG `MapPin`, token CSS, i18n ID/EN, editorial ID/EN, anti-duplikasi judul SEO) untuk 12 game Indonesia dan memasukkan `tekno-chess` ke `game-mabar-online` (6 game, `out/sitemap.xml` 39 URL); menambahkan dukungan `GAME_SCORE` di `GameFrame.tsx` (tanpa toast overlay untuk event non-`GAME_OVER`); serta melengkapi hook `postMessage` penyelesaian permainan dengan dedupe guard di 6 game target (layer JS bridge murni untuk `cahik` & `angkringan-game` tanpa membongkar `.apk`/`.tar.gz`).
- **Masalah yang Ditemukan:** Build pertama Next.js 16.4.3 kembali menampilkan nudge `SecurityFatalError` sebelum retry berhasil penuh; selain itu dua file `dervish/game-{1,2}.js` memiliki karakter emoji lama bawaan upstream (baris yang ditambahkan sendiri 0 emoji).
- **Penyelesaian:** Menjalankan retry `npm run build` hingga exit code 0 (`43/43` static pages), memverifikasi `out/` (`39` URL sitemap, 26/26 meta `<= 155` karakter, 26/26 token completion `postMessage`, 0 emoji pada added diff, `public/ads.txt`/`.apk`/`.tar.gz` utuh), menjalankan E2E Chrome headless terisolasi (`game-nusantara` 12 kartu, `game-mabar-online` 6 kartu, `werewolf`/`undercover`/`dervish` mencatat `game_start` & `game_complete` di `window.dataLayer`, 0 overflow, 0 error), serta unit test VM untuk dedupe `cahik` & observer `angkringan-game`.
- **File Terdampak:** `docs/specs/nusantara-and-ga4-completion/*`, `src/types/game.ts`, `src/lib/games-data.ts`, `src/components/game/CategoryIcon.tsx`, `src/app/globals.css`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/app/category/[category]/page.tsx`, `src/components/game/CategoryView.tsx`, `src/components/game/GameFrame.tsx`, `public/games/undercover/online-supabase.js`, `public/games/werewolf/{app,offline-engine,online-supabase}.js`, `public/games/cahik/js/game_bridge.js`, `public/games/angkringan-game/index.html`, `public/games/ashes-of-oakhaven/js/{entities,main}.js`, `public/games/dervish/game-{1,2}.js`, `SEO.md`, `UPDATE.md`, `laporan.md`, `game-log.md`, `out/`

### [2026-12-25 12:56] - Fullstack - Pembersihan Celah SEO, Sinkronisasi SEO.md & Penyeragaman Tab Baru Teknotama
- **Kondisi Sebelum:** SEO.md memiliki blok kode yang tidak tertutup di bagian 2E, canonical beranda tanpa trailing slash, daftar kategori belum mencantumkan game-mabar-online, dan contoh obots.txt memuat syntax markdown link; folder yatim blacklist public/lembah-bromo masih tersisa; games-editorial.ts masih menulis "17+ Judul Unik"; serta tautan 	eknotama.com di Footer.tsx dan HomeView.tsx belum memakai 	arget="_blank".
- **Perubahan Sesudah:** Memperbaiki dan menyelaraskan seluruh struktur SEO.md dengan implementasi terbaru (termasuk aturan <= 155 karakter meta description, playMode JSON-LD, dan GA4 custom events); menghapus folder yatim public/lembah-bromo dan out/lembah-bromo; menjadikan jumlah judul di games-editorial.ts dinamis mengikuti INITIAL_GAMES.length; serta menambahkan 	arget="_blank" rel="noopener noreferrer" pada tautan TEKNOTAMA_REF_URL di Footer.tsx dan HomeView.tsx.
- **Masalah yang Ditemukan:** Build pertama sempat berhenti oleh reminder gentUpgrade: "security" Next.js meskipun 38 halaman statis selesai dirender.
- **Penyelesaian:** Menjalankan ulang 
pm run build hingga exit code 0 (38 halaman statis sukses, out/lembah-bromo terkonfirmasi terhapus), memperbarui UPDATE.md, ../UPDATE.md, dan laporan.md ke 3.24.1, lalu melakukan git commit.
- **File Terdampak:** SEO.md, src/lib/games-editorial.ts, src/components/layout/Footer.tsx, src/components/game/HomeView.tsx, public/lembah-bromo/ (dihapus), UPDATE.md, ../UPDATE.md, laporan.md, out/
### [2026-12-25 12:52] - Frontend - Perbaikan Mobile UX Tekno Tetris & Kompatibilitas Safari iOS / In-App Webview
- **Kondisi Sebelum:** Kontainer iframe di `GameFrame.tsx` terkunci pendek (`h-[450px]`) di mobile dan memakai `h-screen` tanpa fallback fullscreen di Safari iOS; pada Tekno Tetris (`390x844`), `nextCanvas` statis 280px membuat kotak NEXT menimpa tombol Audio/Pause, kotak COMBO tertimpa tombol `180`, papan menyusut ke `164x324px`, dan layar awal hanya menampilkan panduan keyboard; pada Tekno Memory, akses `localStorage` tanpa `try/catch` rawan crash `SecurityError` di In-App Webview, `#hud` absolut bertabrakan dengan `#grid-container`, serta `rotateY(180deg)` rawan blank di Safari iOS.
- **Perubahan Sesudah:** Menyusun dokumen SDD di `docs/specs/mobile-ux-safari-webview/` (`spec.md`, `plan.md`, `tasks.md`); memperbarui `GameFrame.tsx` dengan tinggi mobile `h-[min(78dvh,660px)] min-h-[540px]`, `overscroll-contain touch-manipulation`, dan CSS pseudo-fullscreen fallback untuk Safari iOS/Webview; menata ulang layout mobile `public/games/tetris/index.html` (`100dvh`, `overflow: hidden` pada `.arena`/`.side-col`, tinggi dinamis `nextCanvas`/`holdCanvas` 3 piece di mobile, panduan Kontrol Sentuh otomatis untuk perangkat touch, `AudioContext` unlock, `{ passive: false }` pada gestur papan, dan `pointerdown` pada tombol virtual); serta memperbaiki `public/games/tekno-memory/index.html` (`safeGetStorage`/`safeSetStorage`, `AudioContext` unlock `try/catch`, flex header `#hud` + `#grid-container` berbasis `100dvh`, dan transisi kartu 2D anti-blank).
- **Masalah yang Ditemukan:** Tidak ada error aplikasi setelah perbaikan; build pertama Next.js 16.4.3 kembali menampilkan nudge `SecurityFatalError` sebelum retry sukses penuh.
- **Penyelesaian:** Menjalankan `npx tsc --noEmit` dan `npm run build` hingga exit code 0, lalu memverifikasi `/games/play/tetris` dan `/games/play/tekno-memory` pada viewport `390x844` di instance Chrome headless terisolasi (hasil: `iframeSize: 356x656`, `boardSize: 204x404`, `hintHasTouch: true`, seluruh cek overlap `false`, `overlapHudGrid: false`, `cardsCount: 4`, `revealedCount: 1`, 0 horizontal overflow, 0 `pageerror`) beserta verifikasi visual tangkapan layar.
- **File Terdampak:** `docs/specs/mobile-ux-safari-webview/spec.md`, `docs/specs/mobile-ux-safari-webview/plan.md`, `docs/specs/mobile-ux-safari-webview/tasks.md`, `src/components/game/GameFrame.tsx`, `public/games/tetris/index.html`, `public/games/tekno-memory/index.html`, `UPDATE.md`, `../UPDATE.md`, `laporan.md`, `game-log.md`, `out/`

### [2026-12-25 12:45] - Frontend - Perbaikan SEO Teknis & Tracking GA4 Key Events (Audit 25 Nov - 22 Des 2026)
- **Kondisi Sebelum:** H1 beranda masih generik ("Petualangan Baru Dimulai Di Sini."); meta description beranda masih menyebut "17+ game" dan meta description halaman game/kategori dipotong mentah dengan `.slice(0, 155)` sehingga memutus kata di tengah (termasuk `werewolf`, `undercover`, `tetris`); `playMode` JSON-LD Werewolf masih `SinglePlayer`; belum ada normalisasi URL `/games` vs `/games/` sebelum inisialisasi GA4; dan belum ada pengiriman custom event GA4 `game_start` maupun `game_complete`.
- **Perubahan Sesudah:** Menyusun dokumen SDD di `docs/specs/seo-ga4-optimization/` (`spec.md`, `plan.md`, `tasks.md`); memperbarui H1 beranda ID/EN secara dinamis memakai `INITIAL_GAMES.length` dan menyesuaikan ukuran tipografi di `GameHero.tsx`; menambahkan helper `formatMetaDescription` berbasis batas kata di `src/lib/site.ts` dan menerapkannya pada `layout.tsx`, `page.tsx`, `play/[slug]/page.tsx`, dan `category/[category]/page.tsx`; mengubah `playMode` Werewolf (ID/EN) menjadi `MultiPlayer` di `src/lib/games-editorial.ts`; memasang skrip normalisasi trailing slash `history.replaceState` sebelum `gtag('config', 'G-BB3GKDLTSQ')` di `src/app/layout.tsx`; serta memasang pengiriman event GA4 `game_start` (saat `iframe` `onLoad`) dan `game_complete` (via `postMessage` `GAME_OVER`/`teknogames_game_over`/`GAME_COMPLETE`) lengkap dengan `game_slug` dan `game_category` di `src/components/game/GameFrame.tsx`.
- **Masalah yang Ditemukan:** Build pertama Next.js 16.4.3 sempat berhenti dengan `SecurityFatalError` karena nudge upgrade keamanan bawaan Next.js sebelum retry berhasil penuh.
- **Penyelesaian:** Menjalankan retry `npm run build` hingga exit code 0 dan memverifikasi seluruh output statis `out/` (1 H1 beranda, 22 halaman game + 7 halaman kategori <= 155 karakter tanpa potong kata, `werewolf.html` `playMode: MultiPlayer`, 0 `aggregateRating`, skrip normalisasi sebelum `gtag`, `noindex` admin/iframe, `robots.txt`/`sitemap.xml`/`ads.txt` dan AdSense `ca-pub-2185327779136938` utuh, serta chunk JS memuat `game_start` & `game_complete`).
- **File Terdampak:** `docs/specs/seo-ga4-optimization/spec.md`, `docs/specs/seo-ga4-optimization/plan.md`, `docs/specs/seo-ga4-optimization/tasks.md`, `src/lib/site.ts`, `src/lib/i18n/dictionaries.ts`, `src/components/game/GameHero.tsx`, `src/app/layout.tsx`, `src/app/page.tsx`, `src/app/play/[slug]/page.tsx`, `src/app/category/[category]/page.tsx`, `src/lib/games-editorial.ts`, `src/components/game/GameFrame.tsx`, `UPDATE.md`, `../UPDATE.md`, `laporan.md`, `out/`

### [2026-12-25 12:43] - Frontend - Penambahan Kategori Game Mabar Online & Tab Baru Tautan Header Teknotama
- **Kondisi Sebelum:** Portal Teknogames hanya memiliki 6 kategori utama sehingga game main bareng (Werewolf, Undercover, CAHIK, Garuda Penalty, Smash Badminton) tersebar tanpa halaman kategori SEO khusus; tombol 	eknotama.com di kanan atas header (Navbar.tsx) masih membuka tautan pada tab yang sama dan menggantikan halaman Teknogames.
- **Perubahan Sesudah:** Menyusun dokumen SDD di docs/specs/game-mabar-online/ (spec.md, plan.md, 	asks.md); menambahkan kategori baru game-mabar-online (Game Mabar Online / Online Multiplayer) beserta properti dditionalCategories dan helper matchesCategory() sehingga 5 game mabar tampil di /category/game-mabar-online dan filter beranda tanpa menghilang dari kategori asal; menambahkan ikon SVG Users, token CSS tema terang/gelap, i18n ID/EN, editorial SEO ID/EN, prarender statis out/category/game-mabar-online.html, dan entri out/sitemap.xml; serta menambahkan 	arget="_blank" rel="noopener noreferrer" pada tautan TEKNOTAMA_REF_URL di header desktop dan drawer mobile Navbar.tsx.
- **Masalah yang Ditemukan:** Build awal sempat terganggu oleh tabrakan proses Node lain di folder .next yang menyebabkan error ENOENT / missing BUILD_ID.
- **Penyelesaian:** Menunggu proses Node paralel selesai lalu menjalankan ulang 
pm run build hingga lulus 100% (38 halaman statis termasuk /category/game-mabar-online), memverifikasi <title>, <meta name="description">, <link rel="canonical">, <h1>, sitemap.xml, dan 	arget="_blank" langsung pada output out/.
- **File Terdampak:** docs/specs/game-mabar-online/spec.md, docs/specs/game-mabar-online/plan.md, docs/specs/game-mabar-online/tasks.md, src/types/game.ts, src/lib/games-data.ts, src/components/game/HomeView.tsx, src/components/game/CategoryIcon.tsx, src/app/globals.css, src/lib/i18n/dictionaries.ts, src/lib/games-editorial.ts, src/app/category/[category]/page.tsx, src/components/game/CategoryView.tsx, src/components/layout/Navbar.tsx, UPDATE.md, ../UPDATE.md, laporan.md, out/

### [2026-12-21 12:38] - [Fullstack] - Hapus Night Market Defender Versi Lama & Renew Preview CABHIK
- **Kondisi Sebelum:** Katalog memiliki dua versi Night Market Defender (`nightmarket-defender` versi lama 2026-12-08 dan `angkringan-game` versi terbaru 2026-12-15), sedangkan gambar preview `cahik` masih bertuliskan "CAHIK".
- **Perubahan Sesudah:** Menghapus bersih `public/games/nightmarket-defender/`, `public/images/games/nightmarket-defender.{png,webp}`, `public/games/images/games/nightmarket-defender.webp`, serta seluruh referensi `nightmarket-defender` di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`; memperbarui thumbnail `600x400` game `cahik` menjadi bertuliskan **"CABHIK"** (0 emoji, PNG 20 KB & WebP 16 KB) di 4 jalur aset portal.
- **Masalah yang Ditemukan:** Tidak ada (skrip `scripts/generate-all-previews.js` tidak menyimpan teks hardcoded `"CAHIK"`).
- **Penyelesaian:** Menjalankan `npm run build` (`41/41` halaman statis), memverifikasi 0 orphan `nightmarket-defender` di `out/` dan `out/sitemap.xml`, memverifikasi keempat file preview `CABHIK` tersinkron di `out/`, memperbarui log rilis, dan melakukan `git commit`.
- **File Terdampak:** `public/games/nightmarket-defender/*` (dihapus), `public/images/games/nightmarket-defender.*` (dihapus), `public/games/images/games/nightmarket-defender.webp` (dihapus), `public/games/cahik/preview.png`, `public/images/games/cahik.{png,webp}`, `public/games/images/games/cahik.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/`
### [2026-12-21 12:32] - [Fullstack] - Pembuatan Game Baru Tekno Fruit Ninja: Christmas Edition (Fruit Slice Christmas)
- **Kondisi Sebelum:** Portal Teknogames belum memiliki game arkade tebas buah cepat bertema musim dingin Natal.
- **Perubahan Sesudah:** Menyusun SDD di `docs/specs/fruit-christmas/{spec,plan,tasks}.md`; membangun single-file HTML5 `public/games/fruit-christmas/index.html` (latar malam Natal bersalju + garland lampu berkedip, 10 buah/suguhan Natal beraksesoris topi Santa/pita/syal, bom hiasan Natal berduri, power-up Kado Santa & Kristal Es, Mode Classic 3 nyawa lonceng SVG & Mode Blitz 60 detik, Combo 3+, jejak pedang es biru, Web Audio Natal + Mute SVG, Pointer Events `touch-action: none`, i18n ID/EN `LANG_CHANGE`, `teknogames_fruit_christmas_highscore`, `GAME_OVER` postMessage, `noindex, follow`, AdSense `ca-pub-2185327779136938`, 0 CDN, 0 emoji); membuat thumbnail `600x400` di 4 jalur aset portal; serta mendaftarkan `fruit-christmas` di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada (seluruh uji Chrome headless terisolasi di `360x800` & `1920x1080` lulus 100%).
- **Penyelesaian:** Memverifikasi build statis `npm run build` (`42/42` halaman statis, `out/sitemap.xml` memuat `/games/play/fruit-christmas`), lulus self-audit Chrome headless, lalu memperbarui log rilis dan melakukan `git commit`.
- **File Terdampak:** `docs/specs/fruit-christmas/*`, `public/games/fruit-christmas/{index.html,preview.png}`, `public/images/games/fruit-christmas.{png,webp}`, `public/games/images/games/fruit-christmas.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/`
### [2026-12-21 12:25] - [Fullstack] - Pembuatan Game Baru Tekno Fruit Split (Potong Buah Presisi 50:50)
- **Kondisi Sebelum:** Portal Teknogames belum memiliki game kasual memotong buah berdasarkan rasio berat/luas area (50:50) dengan 10 bentuk buah asimetris.
- **Perubahan Sesudah:** Menyusun SDD di `docs/specs/fruit-split/{spec,plan,tasks}.md`; membangun single-file HTML5 `public/games/fruit-split/index.html` (10 buah asimetris Canvas 2D, Sutherland-Hodgman polygon clipping + Shoelace area hingga 1 desimal, Endless Mode 3 nyawa & Challenge 10 Ronde Grade S/A/B/C, target 50:50 + 40:60/30:70, Web Audio synth + Mute SVG, Pointer Events `touch-action: none`, dwibahasa ID/EN `LANG_CHANGE`, `teknogames_fruit_split_highscore`, `GAME_OVER` postMessage, `noindex, follow`, AdSense `ca-pub-2185327779136938`, 0 CDN, 0 emoji); membuat thumbnail `600x400` di 4 jalur aset portal; serta mendaftarkan `fruit-split` di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada (seluruh uji Chrome headless terisolasi di `360x800` dan `1920x1080` termasuk simulasi pointer drag-slice dan toggle ID/EN lulus 100%).
- **Penyelesaian:** Memverifikasi build statis `npm run build` (`41/41` halaman statis, `out/sitemap.xml` memuat `/games/play/fruit-split`), lulus self-audit Chrome headless, lalu memperbarui seluruh log rilis dan melakukan `git commit`.
- **File Terdampak:** `docs/specs/fruit-split/*`, `public/games/fruit-split/{index.html,preview.png}`, `public/images/games/fruit-split.{png,webp}`, `public/games/images/games/fruit-split.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/`
### [2026-12-21 12:18] - [Fullstack] - Undercover: Anti-Repeat Word History & Reset Pool Kata
- **Kondisi Sebelum:** `pickRandomWordPair` di `public/games/undercover/words-data.js` memilih pasangan kata secara acak murni tanpa menyimpan riwayat, sehingga pasangan kata yang sama dapat berulang antar ronde Offline maupun Online.
- **Perubahan Sesudah:** Menyusun SDD di `docs/specs/undercover-anti-repeat-words/{spec,plan,tasks}.md`; menambahkan helper `loadUsedWordIds`, `saveUsedWordIds`, `getPoolStats`, `resetUsedWordIds`, dan `pickRandomWordPair` anti-repeat pada `words-data.js` (`teknogames_undercover_used_words`); menambahkan `showToast` non-emoji di `app.js`; menghubungkan `usedWordIds` ke `offline-engine.js` dan `game_state.usedWordIds` di `online-supabase.js`; serta menambahkan indikator `Sisa Kata: X/Y` dan tombol sekunder `Reset Riwayat Kata` di Lobi Offline & Online Host (`index.html`).
- **Masalah yang Ditemukan:** Tidak ada (validasi sintaks JS, simulasi 10 ronde Offline + 8 ronde Online + 16->17 ronde pool exhaustion kategori `food` dengan pelestarian kategori `tech`, serta reset manual lulus 100%).
- **Penyelesaian:** Memusatkan logika penyaringan dan reset pool di `words-data.js` agar DRY, lalu memverifikasi kompilasi statis `npm run build` dan melakukan `git commit`.
- **File Terdampak:** `docs/specs/undercover-anti-repeat-words/*`, `public/games/undercover/{words-data.js,app.js,offline-engine.js,online-supabase.js,index.html}`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`, `out/`
### [2026-12-21 12:10] - [Fullstack] - Perbaikan Scroll Mobile Tekno Chess, Standarisasi Subheader & Konsistensi Bahasa ID/EN
- **Kondisi Sebelum:** Pada viewport mobile `360x800`, menu pengaturan `tekno-chess` terpotong di bawah dan aturan scroll `#tg-mobile-viewport-fix` hanya aktif di `max-height: 500px` (tidak menjangkau iframe `64dvh` ~512px); tombol portal `Landscape Fullscreen` serta sejumlah label `tekno-chess` (`Tactical Board`, `Easy/Tactical/Master`, `Blitz 3m/Rapid 10m`) dan `undercover` masih tampil campur aduk dalam mode `ID`/`EN`.
- **Perubahan Sesudah:** Menyusun SDD di `docs/specs/mobile-scroll-subheader-i18n/{spec,plan,tasks}.md`; memperbaiki `public/games/tekno-chess/styles.css` (scroll vertikal mulus, padding mobile ringkas, tombol Mulai *sticky*) dan memperluas `#tg-mobile-viewport-fix` pada 25 game ke `@media (max-height: 640px), (max-width: 640px)`; melokalisasi `Layar Penuh Lanskap` (`dictionaries.ts`), `aria-label` breadcrumb (`PlayPageView.tsx`), seluruh teks/subheader/opsi `tekno-chess` (`index.html`, `app.js`), serta menambahkan listener `LANG_CHANGE` + `teknogame-lang` di `undercover/index.html`.
- **Masalah yang Ditemukan:** `npm run build` di sandbox sempat terkena transient `EPERM: mkdir` dan peringatan `SecurityFatalError` pada Next.js 16.4.3 saat dijalankan di luar sandbox pertama kali.
- **Penyelesaian:** Menjalankan ulang `npm run build` hingga exit code 0 (`40/40` halaman statis), lalu memverifikasi 10/10 PASS di Chrome headless terisolasi pada `360x800` dan `1920x1080` untuk `tekno-chess`, `undercover`, `werewolf`, `tekno-block-blast`, dan `angkringan-game` (tombol Mulai terjangkau, breadcrumb/subheader konsisten, toggle `ID` <-> `EN` sinkron penuh, 0 error, 0 overflow, 0 emoji, AdSense utuh).
- **File Terdampak:** `docs/specs/mobile-scroll-subheader-i18n/*`, `src/lib/i18n/dictionaries.ts`, `src/components/game/PlayPageView.tsx`, `public/games/tekno-chess/{index.html,styles.css,app.js}`, `public/games/undercover/index.html`, `public/games/*/index.html` (25 file), `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`, `out/`
### [2026-12-16 10:15] - [Docs] - Pembaruan Design.md Sesuai Desain Web Aktual
- **Kondisi Sebelum:** `Design.md` masih merujuk palet lama (latar `#e9e4e5`, aksen rose `#ce7c8a`, font Bahnschrift/Georgia, katalog monogram) dan belum mendokumentasikan fitur desain terbaru seperti aksen merah `#d9141d`/`#ff6b70`, Modal Feedback, jarak section `16px`, dwibahasa ID/EN, dan mode Landscape Fullscreen.
- **Perubahan Sesudah:** Memperbarui `Design.md` secara menyeluruh agar 100% selaras dengan implementasi aktual di `src/app/globals.css`, `Navbar.tsx`, `GameHero.tsx`, `GameCard.tsx`, `GameFrame.tsx`, `PlayPageView.tsx`, dan `FeedbackModal.tsx` (tanpa mengubah kode aplikasi).
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menyelaraskan tabel token warna terang/gelap, tipografi, struktur beranda, halaman bermain & Landscape Fullscreen, Modal Feedback, responsivitas 25 game, serta daftar rute & lokalisasi, lalu memperbarui log rilis dan melakukan commit.
- **File Terdampak:** `Design.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`
### [2026-12-16 10:00] - [Fullstack] - Responsivitas Mobile, Landscape Fullscreen & Audit Viewport 25 Game
- **Kondisi Sebelum:** Mode fullscreen pada `GameFrame.tsx` hanya memakai `requestFullscreen()` (tidak bekerja penuh di iOS Safari), belum ada tombol Landscape Fullscreen maupun kunci orientasi/petunjuk rotasi, tinggi frame mobile statis `450px`, dan 25 file `public/games/*/index.html` belum memiliki handler `orientationchange` maupun viewport `viewport-fit=cover` seragam.
- **Perubahan Sesudah:** Menyusun dokumen SDD di `docs/specs/mobile-landscape-fullscreen/{spec,plan,tasks}.md`; menambahkan `preferredOrientation` untuk 15 game landscape di `src/types/game.ts` dan `src/lib/games-data.ts`; menambahkan kamus ID/EN di `src/lib/i18n/dictionaries.ts`; mengimplementasikan Dual-Layer Fullscreen (Native API + CSS Viewport Fallback `fixed inset-0 z-[9999] w-screen h-[100dvh]`), tombol Landscape Fullscreen + `screen.orientation.lock/unlock`, banner petunjuk rotasi non-emoji, floating controls aman safe-area (`Keluar` & `Muat Ulang`), dan kontrol mobile responsif (`min-h-[380px] h-[64dvh] max-h-[560px]`, `flex-wrap`, `>= 40x40px`) di `GameFrame.tsx`, `PlayPageView.tsx`, dan `globals.css`; serta menyeragamkan viewport `viewport-fit=cover`, CSS scroll landscape (`max-height: 500px`), dan listener `orientationchange` pada 25/25 `public/games/*/index.html`.
- **Masalah yang Ditemukan:** Pada skrip pengujian statis lokal, rute `/games/play/<slug>` sempat terkena 404 karena direktori RSC `out/play/<slug>/` dicek sebelum `out/play/<slug>.html`.
- **Penyelesaian:** Memprioritaskan pengecekan `<path>.html` pada server uji statis, lalu memverifikasi 20/20 PASS di Chrome headless terisolasi (`360x800`, `800x360`, `844x390`, `1920x1080`) untuk `angkringan-game`, `smash-badminton`, `tekno-chess`, `tekno-block-blast`, dan `werewolf` (0 console error, 0 horizontal overflow, 0 emoji, AdSense utuh, masuk/keluar Landscape Fullscreen & banner rotasi terverifikasi) serta lulus `npm run build` (`40/40` halaman statis).
- **File Terdampak:** `docs/specs/mobile-landscape-fullscreen/*`, `docs/specs/angkringan-game/tasks.md`, `src/types/game.ts`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/components/game/GameFrame.tsx`, `src/components/game/PlayPageView.tsx`, `src/app/globals.css`, `public/games/*/index.html` (25 file), `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`, `out/`
### [2026-12-15 14:00] - [Fullstack] - Integrasi Game Baru Angkringan Game: Penjaga Pasar Malam
- **Kondisi Sebelum:** Folder source `Angkringan-Game-main` belum dikompilasi ke WebAssembly dan belum terdaftar pada halaman katalog game Teknogames.
- **Perubahan Sesudah:** Menyusun dokumen SDD di `docs/specs/angkringan-game/{spec,plan,tasks}.md`, mengompilasi `Angkringan-Game-main` ke `public/games/angkringan-game/` via Pygbag 0.9.3 (mode offline `localStorage`, akun lokal ber-password SHA-256, dan perbaikan rasio canvas), memasang `<meta name="robots" content="noindex, follow">` + canonical, membuat thumbnail `600x400` di 4 jalur aset portal, serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Build Pygbag pertama di dalam sandbox gagal mengunduh template `default.tmpl` dari CDN (`HTTP 403`) karena isolasi jaringan.
- **Penyelesaian:** Menjalankan ulang `tools/build_web.py` dengan akses jaringan sehingga paket WebAssembly terbentuk utuh (7.0 MB), lalu memverifikasi metadata SEO dan kompilasi statis `npm run build`.
- **File Terdampak:** `docs/specs/angkringan-game/*`, `public/games/angkringan-game/*`, `public/images/games/angkringan-game.*`, `public/games/images/games/angkringan-game.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-14 11:36] - [Fullstack] - Pembuatan Game Baru Tekno Block Blast (Classic & Stage + Auto-Save & Save Code)
- **Kondisi Sebelum:** Portal Teknogames belum memiliki game puzzle balok 8x8 bergaya Block Blast dengan penyimpanan sesi per langkah dan fitur backup kode simpan luring.
- **Perubahan Sesudah:** Membangun single-file HTML5 `public/games/tekno-block-blast/index.html`, menyusun dokumen SDD `docs/specs/tekno-block-blast/{spec,plan,tasks}.md`, membuat thumbnail `600x400` di 4 jalur aset portal, serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada (validasi sintaks JS, audit zero-emoji, dan uji codec `TBB-<base64>-<checksum>` lulus).
- **Penyelesaian:** Mengimplementasikan papan 8x8 Canvas ber-DPR tinggi, Smart Piece Generator, Pointer Events + 62px touch offset, Auto-Save dual-key, dan modal internal ekspor/impor kode simpan.
- **File Terdampak:** `docs/specs/tekno-block-blast/*`, `public/games/tekno-block-blast/*`, `public/images/games/tekno-block-blast.*`, `public/games/images/games/tekno-block-blast.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-14 11:15] - [Fullstack] - Pembuatan Game Baru Tekno Chess (Vs AI, 2P Lokal & Online 6 Digit)
- **Kondisi Sebelum:** Portal Teknogames belum memiliki game catur strategi dengan dukungan mode Vs AI, Pass-and-Play 2 pemain lokal, dan multiplayer online 6 digit.
- **Perubahan Sesudah:** Membangun `public/games/tekno-chess/` (`index.html`, `styles.css`, `config.js`, `svg-pieces.js`, `audio.js`, `chess-engine.js`, `ai-engine.js`, `online-supabase.js`, `app.js`, `supabase-chess-schema.sql`), menyusun dokumen SDD `docs/specs/tekno-chess/{spec,plan,tasks}.md`, membuat thumbnail `600x400` di 4 jalur aset portal, serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada (seluruh unit test mesin catur & AI, validasi sintaks JS, serta audit zero-emoji lulus).
- **Penyelesaian:** Mengimplementasikan mesin aturan catur penuh + Minimax Alpha-Beta + sinkronisasi FEN berbasis CAS Supabase Realtime dan memverifikasi build statis Next.js.
- **File Terdampak:** `docs/specs/tekno-chess/*`, `public/games/tekno-chess/*`, `public/images/games/tekno-chess.*`, `public/games/images/games/tekno-chess.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-11 16:52] - Frontend - Penambahan Fitur Feedback Pengguna & Lapor Bug (Web3Forms)
- **Kondisi Sebelum:** Portal Teknogames belum memiliki modal formulir feedback atau pelaporan bug interaktif yang terhubung langsung ke email dari Navbar, halaman bermain `/play/[slug]`, dan Footer.
- **Perubahan Sesudah:** Menyusun dokumen SDD di `docs/specs/user-feedback/` (`spec.md`, `plan.md`, `tasks.md`); merapikan `NEXT_PUBLIC_WEB3FORMS_ACCESS_KEY=` di `.env.example` tanpa mengubah `.env.local`; menambahkan kamus ID/EN `feedback` di `src/lib/i18n/dictionaries.ts`; membuat `src/components/FeedbackModal.tsx` (4 kategori pill SVG 2x2/4-col, rating wajib 1–5 bintang `>= 40x40px`, dropdown game otomatis dengan pre-select `/play/[slug]`, textarea 1000 karakter + counter + placeholder dinamis, kontak opsional, honeypot `botcheck`, metadata otomatis `subject`/`from_name`/`page_url`/`device_info`/`language`, Dark `#292a31` & Light mode, 0 emoji); serta memasang pemicu di `ClientLayout.tsx`, `Navbar.tsx` (desktop & hamburger mobile), `PlayPageView.tsx`, dan `Footer.tsx` tanpa floating button.
- **Masalah yang Ditemukan:** Tidak ada error pada aplikasi; pada skrip uji statis lokal, path `%5Bslug%5D` sempat perlu `decodeURIComponent` agar chunk halaman `/play/[slug]` termuat di server uji.
- **Penyelesaian:** Memperbaiki server uji statis dan memverifikasi di Chrome headless terisolasi untuk Desktop `1920x1080` dan Mobile `360x800` (Dark/Light, ID/EN, validasi rating wajib, pre-select `werewolf`, payload Web3Forms valid, star touch target `40x40px`, `overflow: false`, 0 `pageerror`, 0 emoji) serta lulus `npx tsc --noEmit` dan `npm run build`.
- **File Terdampak:** `docs/specs/user-feedback/spec.md`, `docs/specs/user-feedback/plan.md`, `docs/specs/user-feedback/tasks.md`, `.env.example`, `src/lib/i18n/dictionaries.ts`, `src/components/FeedbackModal.tsx`, `src/components/layout/ClientLayout.tsx`, `src/components/layout/Navbar.tsx`, `src/components/layout/Footer.tsx`, `src/components/game/PlayPageView.tsx`, `UPDATE.md`, `../UPDATE.md`, `laporan.md`, `out/`

### [2026-12-11 16:22] - Docs - Migrasi dan Restrukturisasi Dokumentasi ke Spec-Driven Development (SDD)
- **Kondisi Sebelum:** Spesifikasi produk, detail teknis stack/infrastruktur, aturan kualitas, dan alur kerja agen masih tercampur di `PRD.md` (v2.1.0), `Design.md`, `TEKNOGAME_DEVELOPMENT_GUIDE.md`, dan `AGENTS.md` versi lama tanpa pemisahan ketat *What/Why* vs *How* maupun tahapan `clarify`/`analyze`.
- **Perubahan Sesudah:** Memisahkan dokumen proyek ke 4 berkas inti SDD (`constitution.md`, `spec.md` bebas detail teknis, `plan.md` arsitektur & stack terkini, `tasks.md` template + tugas atomik) dan folder `docs/specs/README.md`; menandai `PRD.md` & `../PRD.md` dengan header *Deprecated*; memperbarui `AGENTS.md` & `../AGENTS.md` untuk mewajibkan alur 7 tahap (`constitution` -> `specify` -> `clarify` -> `plan` -> `tasks` -> `analyze` -> `implement`) serta pengecualian bugfix ringan `<= 2` file.
- **Masalah yang Ditemukan:** Tidak ada (seluruh pengecekan silang SDD memastikan `spec.md` bebas detail teknis dan seluruh dokumen baru bebas emoji serta konsisten dengan `game-guide.md` dan `SEO.md`).
- **Penyelesaian:** Membaca seluruh dokumen eksisting sebelum menyusun pemisahan SDD, melakukan verifikasi otomatis konsistensi silang dokumen, lalu menjalankan `npm run build` dan `git commit`.
- **File Terdampak:** `constitution.md`, `spec.md`, `plan.md`, `tasks.md`, `docs/specs/README.md`, `AGENTS.md`, `../AGENTS.md`, `PRD.md`, `../PRD.md`, `UPDATE.md`, `../UPDATE.md`, `laporan.md`

### [2026-12-09 18:03] - Fullstack - Perbaikan Bug Mr. White & Voting Undercover, Pemasangan GA4 G-BB3GKDLTSQ & Ref Link Teknotama
- **Kondisi Sebelum:** Pada `public/games/undercover/online-supabase.js`, sinkronisasi Realtime yang masuk selama fase `mr_white_guess` dan `voting` memanggil ulang `renderMrWhiteGuessPhase` (mengosongkan `input.value`) dan `renderVotingPhase` (menghapus ulang daftar target DOM); selain itu timeout client non-host menggunakan selisih `phase_ends_at - Date.now()` rentan menyebabkan fase voting atau tebakan Mr. White ter-skip saat jam antar perangkat berbeda, serta query `.single()` pada cek room memicu HTTP `406` di console. Pada portal `src/`, Google Tag `G-BB3GKDLTSQ` belum terpasang dan tautan tombol menuju `teknotama.com` memakai `target="_blank"` tanpa parameter `?ref=`.
- **Perubahan Sesudah:** Menambahkan guard kunci render per-fase (`lastWordRevealKey`, `lastDiscussionKey`, `lastVotingKey`, `lastVoteResultKey`, `lastMrWhiteKey`), sinkronisasi deadline lokal (`resolveLocalEndsAt` berbasis `phase_duration_ms`), pembatasan timeout ke `isHostOrDesignatedFallback` (dengan grace period 4 detik untuk Mr. White), dukungan tombol `Enter`, pemulihan `disconnected` pada `visibilitychange`, `SUBSCRIBED` catch-up `SELECT`, serta mengganti `.single()` menjadi `.maybeSingle()`. Memasang tag `gtag.js` `G-BB3GKDLTSQ` (Stream ID `16391444160`) di `src/app/layout.tsx` dan menyeragamkan tautan `TEKNOTAMA_REF_URL` (`https://teknotama.com/?ref=teknogames`) tanpa `target="_blank"` di `Navbar.tsx`, `Footer.tsx`, `HomeView.tsx`, `PlayPageView.tsx`, dan `TrustPageView.tsx`.
- **Masalah yang Ditemukan:** Pengujian 5 browser awal sempat mendapati timeout catch-up Realtime lobi (1/5 kali) dan HTTP `406` dari `.single()` saat pengecekan kode room; build pertama Next.js 16.4.3 kembali memunculkan `SecurityFatalError`.
- **Penyelesaian:** Menambahkan catch-up `SELECT` satu kali saat channel Realtime berstatus `SUBSCRIBED` dan mengganti `.single()` ke `.maybeSingle()`, menguji ulang simulasi 5 browser Chrome terisolasi (Ronde 1 Mr. White mengetik clue & tebakan -> Ronde 2 clue & voting -> Game Over) dengan 0 console/page error, serta mengulang `npm run build` hingga exit code 0 dan memverifikasi `out/index.html`.
- **File Terdampak:** `public/games/undercover/online-supabase.js`, `public/games/undercover/offline-engine.js`, `src/lib/site.ts`, `src/app/layout.tsx`, `src/components/layout/Navbar.tsx`, `src/components/layout/Footer.tsx`, `src/components/game/HomeView.tsx`, `src/components/game/PlayPageView.tsx`, `src/components/layout/TrustPageView.tsx`, `game-log.md`, `UPDATE.md`, `../UPDATE.md`, `laporan.md`, `out/`

### [2026-12-09 12:50] - [Frontend] - Kontras Judul Tentang Portal
- **Kondisi Sebelum:** Teks utama heading berwarna gelap di panel gelap, dengan rasio kontras terukur 1,19:1.
- **Perubahan Sesudah:** Heading memakai warna teks terang dari token tema saat dark mode; aksen merah muda tetap terlihat.
- **Masalah yang Ditemukan:** Aturan `.card-natural .section-heading` mempertahankan warna hitam, sementara aturan dark mode hanya mewarnai teks aksen.
- **Penyelesaian:** Menambahkan override dark mode untuk heading panel menggunakan `var(--ink)` dan mempertahankan selector warna aksen yang lebih spesifik.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 12:41] - [Frontend] - Memperbesar Isi Hero Beranda
- **Kondisi Sebelum:** Headline, deskripsi, CTA, dan kartu game hero relatif kecil sehingga ruang kosong pada hero tampak terlalu luas.
- **Perubahan Sesudah:** Headline menjadi 64px pada layar lebar, deskripsi dan CTA diperbesar, serta kartu unggulan diperbesar mulai breakpoint sm; lebar dasar kartu mobile tetap.
- **Masalah yang Ditemukan:** Skala awal membuat headline desktop membungkus menjadi tiga baris.
- **Penyelesaian:** Memperlebar kolom teks menjadi 8/12 pada breakpoint xl dan menetapkan headline 64px; verifikasi menunjukkan dua baris pada 1368px dan tidak ada overflow horizontal pada 390px.
- **File Terdampak:** `src/components/game/GameHero.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 12:11] - [Frontend] - Menyamakan Jarak Section Beranda
- **Kondisi Sebelum:** Jarak luar hero 32px, tentang portal dan layanan mitra 24px, sedangkan katalog, papan skor, dan favorit 16px.
- **Perubahan Sesudah:** Jarak antar-section konten diseragamkan menjadi 16px. Slot iklan dan margin bawah panel mitra terakhir tidak diubah.
- **Masalah yang Ditemukan:** Preview perlu menerjemahkan base path `/games`; build pertama gagal `EBUSY` saat server preview memakai `out/` sebagai working directory. Assertion awal juga salah menganggap node iklan yang diinjeksi Google sebagai slot lokal.
- **Penyelesaian:** Memakai rewrite lokal untuk `/games/`, menghentikan server preview sebelum build ulang, lalu build berhasil. Assertion browser diperbaiki untuk memeriksa margin section yang relevan; komponen slot iklan tidak diubah.
- **File Terdampak:** `src/components/game/GameHero.tsx`, `src/components/game/HomeView.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `docs/superpowers/specs/2026-12-09-home-section-spacing-design.md`, `docs/superpowers/plans/2026-12-09-home-section-spacing.md`, `out/*`

### [2026-12-09 11:58] - [Frontend] - Ikon Papan Skor dan Favorit
- **Kondisi Sebelum:** Ikon di halaman memakai warna merah, kotak latar/border, dan ukuran 16px; ikon Favorit terisi, berbeda dari navbar.
- **Perubahan Sesudah:** Ikon outline tanpa kotak, berukuran 24px, mengikuti warna tema yang sama dengan navbar.
- **Masalah yang Ditemukan:** Markup halaman memberi treatment berbeda pada ikon Papan Skor dan Favorit.
- **Penyelesaian:** Menghapus wrapper kotak dan memakai `--ink` pada ikon Trophy serta Heart tanpa fill; ukuran 24px, kesamaan warna light/dark, dan tampilan mobile 390px diverifikasi di browser.
- **File Terdampak:** `src/components/game/HomeView.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 11:53] - [Frontend] - Warna Ikon Semua Permainan
- **Kondisi Sebelum:** Ikon gamepad kategori “Semua Permainan” di tombol dropdown berwarna pink, berbeda dari warna teks hitam pada light mode.
- **Perubahan Sesudah:** Ikon pada tombol dan opsi dropdown mengikuti warna netral tema, hitam pada light mode dan putih pada dark mode; warna kategori lain tidak berubah.
- **Masalah yang Ditemukan:** Komponen menggunakan warna khusus kategori “all” untuk ikon netral yang diminta.
- **Penyelesaian:** Menggunakan variant `neutral` untuk kategori `all` di tombol serta opsi dropdown, lalu memverifikasi kedua tema.
- **File Terdampak:** `src/components/game/GameGrid.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 11:44] - [Frontend] - Memadatkan Hero Beranda
- **Kondisi Sebelum:** Hero masih menampilkan badge, ruang dalam dan jarak menuju katalog lebih lebar, serta selector tema terikat pada kelas spacing `mb-12`.
- **Perubahan Sesudah:** Badge dihapus, padding hero dan jarak katalog dipersempit, headline serta CTA utama diberi aksen `#d9141d`, tanpa mengubah markup kartu game.
- **Masalah yang Ditemukan:** Perubahan kelas spacing melepaskan styling light/dark; selector CTA sekunder juga menahan warna teks gelap pada dark mode. Dev server mengalami error HMR setelah build produksi.
- **Penyelesaian:** Memindahkan selector tema ke `.home-hero`, merapikan spesifisitas CTA sekunder, memeriksa computed style dan kontras desktop light/dark serta lebar mobile, lalu menguji kedua CTA pada static export hasil build.
- **File Terdampak:** `src/components/game/GameHero.tsx`, `src/app/globals.css`, `src/lib/i18n/dictionaries.ts`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 11:21] - [Frontend] - Merah Switch Tema Hanya Saat Hover
- **Kondisi Sebelum:** Latar switch merah permanen pada light dan dark mode, sehingga warna hover tidak lagi menjadi perubahan khusus.
- **Perubahan Sesudah:** Warna normal switch kembali mengikuti tema; `#d9141d` hanya aktif saat hover atau fokus keyboard.
- **Masalah yang Ditemukan:** Aturan CSS global dasar menimpa warna normal kondisional dari komponen.
- **Penyelesaian:** Menghapus aturan merah dasar dan memulihkan kelas warna normal light/dark; merah brand tetap pada selector hover/focus-visible.
- **File Terdampak:** `src/app/globals.css`, `src/components/layout/Navbar.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 11:16] - [Frontend] - Warna Switch Tema dan Pembersihan Token CSS
- **Kondisi Sebelum:** Switch tema berwarna putih/abu-abu pada kondisi normal dan memakai coral `#ff6b70` saat hover/focus. Empat token warna lama di `globals.css` tidak digunakan portal dan sebagian nilainya tidak cocok dengan nama token.
- **Perubahan Sesudah:** Latar, border, dan ikon switch memakai `#d9141d` dengan ikon putih pada kedua tema; token `--lavender`, `--amber`, `--emerald`, dan `--orange` dihapus dari definisi tema; static export dibangun ulang.
- **Masalah yang Ditemukan:** Tidak ada pada implementasi; dev server mencatat error koneksi HMR saat verifikasi, tetapi nilai computed style dapat diperiksa ulang.
- **Penyelesaian:** Memusatkan warna switch pada selector global dan menghapus variabel yang tidak memiliki konsumen; computed style light/dark diverifikasi di browser.
- **File Terdampak:** `src/app/globals.css`, `src/components/layout/Navbar.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 11:06] - [Frontend] - Upgrade Keamanan Next.js 16.5.1
- **Kondisi Sebelum:** Aplikasi memakai Next.js dan `eslint-config-next` versi `16.4.3`, yang dihentikan oleh build dengan rekomendasi upgrade keamanan.
- **Perubahan Sesudah:** Memutakhirkan kedua paket ke `16.5.1`, mengaktifkan `experimental.agentUpgrade: "security"`, dan menghasilkan ulang static export.
- **Masalah yang Ditemukan:** `npm install` memberi peringatan EPERM saat pembersihan file SWC lama tetapi selesai. Audit penuh masih mencatat 8 advisory dev-dependency (7 moderate, 1 critical); `npm audit --omit=dev` menemukan 0. ESLint menemukan 17 error dan 232 warning pada project yang sudah ada.
- **Penyelesaian:** Konfirmasi versi `16.5.1`, production audit bersih, dan `npm run build` lulus dengan TypeScript serta 37 rute. Advisory dev dan error lint tidak diperluas karena bukan bagian upgrade runtime ini.
- **File Terdampak:** `package.json`, `package-lock.json`, `next.config.ts`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `out/*`

### [2026-12-09 10:37] - [Frontend] - Konsistensi Warna Ikon Navigasi
- **Kondisi Sebelum:** Ikon Beranda berwarna abu-abu dan ikon Papan Skor/Favorit tidak secara konsisten mengikuti warna teks berdasarkan tema.
- **Perubahan Sesudah:** Ikon Beranda, Semua Permainan, Papan Skor, dan Favorit menggunakan token `--ink`, yaitu hitam pada light mode dan putih pada dark mode. Ikon Papan Skor/Favorit tetap tanpa kotak.
- **Masalah yang Ditemukan:** Beberapa ikon masih memakai kelas warna tetap atau mewarisi warna yang tidak mengikuti token tema.
- **Penyelesaian:** Menggunakan token warna tema yang sudah tersedia di seluruh ikon navigasi terkait.
- **File Terdampak:** `src/components/layout/Navbar.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-12-08 15:32] - [Fullstack] - Integrasi Game Dervish
- **Kondisi Sebelum:** Folder `dervish/` berada di root repo dengan entry `game.html` dan belum terdaftar di portal Teknogames.
- **Perubahan Sesudah:** Menyalin `styles.css` dan `game-1.js`..`game-4.js` serta menyalin `game.html` menjadi `public/games/dervish/index.html` dengan meta `noindex, follow` & canonical `/games/play/dervish`, membuat thumbnail `600x400` (`preview.png` & `.webp`), serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menyesuaikan entry file ke `index.html` sesuai konvensi slug portal dan membangun static export.
- **File Terdampak:** `public/games/dervish/*`, `public/images/games/dervish.*`, `public/games/images/games/dervish.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-08 15:00] - [Fullstack] - Build Pygbag & Integrasi Game Night Market Defender
- **Kondisi Sebelum:** Folder `nightmarket-defender/` berada di root repo dalam bentuk source Python/Pygame dan belum di-build ke web maupun terdaftar di portal Teknogames.
- **Perubahan Sesudah:** Menjalankan `tools/build_web.py --output ../public/games/nightmarket-defender` (Pygbag, mode offline `localStorage` tanpa backend), menambahkan meta `noindex, follow` & canonical `/games/play/nightmarket-defender`, membuat thumbnail `600x400` dari `assets/artwork/market_scene.jpg`, serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Mengompilasi Python/Pygame ke WASM via `build_web.py` dan mengintegrasikan aset serta metadata ke portal static export.
- **File Terdampak:** `public/games/nightmarket-defender/*`, `public/images/games/nightmarket-defender.*`, `public/games/images/games/nightmarket-defender.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-08 13:57] - [Fullstack] - Integrasi Game Mech Protocol: Overdrive
- **Kondisi Sebelum:** Folder `MECH_PROTOCOL_OVERDRIVE/` berada di root repo bersama server lokal Python/SQLite (`run_web.py`, `main.py`) dan belum terintegrasi ke portal Teknogames.
- **Perubahan Sesudah:** Menyalin single-file HTML5 Web Edition ke `public/games/mech-protocol-overdrive/index.html`, menambahkan meta `noindex, follow` & canonical `/games/play/mech-protocol-overdrive`, mengganti fetch `/api/save` & `/api/run_log` menjadi `localStorage` lokal + `postMessage` `GAME_OVER`, membuat thumbnail `600x400` dari `docs/screenshots/gameplay_ironclad.png`, serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menyesuaikan versi web single-file ke standar static export portal tanpa ketergantungan backend Python.
- **File Terdampak:** `public/games/mech-protocol-overdrive/*`, `public/images/games/mech-protocol-overdrive.*`, `public/games/images/games/mech-protocol-overdrive.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-08 13:46] - [Fullstack] - Build Pygbag & Integrasi Game CAHIK: Cindaku Arena
- **Kondisi Sebelum:** Folder `cabhik-main/` masih berupa source Python/Pygame + Pygbag (belum ter-build ke web) dan belum terdaftar di portal Teknogames.
- **Perubahan Sesudah:** Menginstall `pygbag`, mem-build `cabhik-main` dengan `templates/cahik.tmpl`, menyalin output `build/web/*` ke `public/games/cahik/`, menambahkan meta `noindex, follow` & canonical di `index.html`, membuat thumbnail `600x400` (`preview.png` & `.webp`) dari sprite karakter CAHIK, serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada (Pygbag build sukses).
- **Penyelesaian:** Mengompilasi Python/Pygame ke WASM via Pygbag agar dapat dimuat di iframe portal /games/play/cahik.
- **File Terdampak:** `public/games/cahik/*`, `public/images/games/cahik.*`, `public/games/images/games/cahik.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-08 13:39] - [Fullstack] - Integrasi Game Ashes of Oakhaven: The Hollow Crown
- **Kondisi Sebelum:** Folder `ashes-of-oakhaven/` berada di root repo dengan struktur project PHP terpisah (`api/*.php`, `GDD/`, `Dockerfile`) dan belum terdaftar di katalog portal Teknogames.
- **Perubahan Sesudah:** Menyalin file runtime (`index.html`, `css/`, `js/`, `assets/`) ke `public/games/ashes-of-oakhaven/`, menonaktifkan pemanggilan `api/load.php` & `api/save.php` di `js/storage.js` agar memakai `localStorage` tanpa error 404, menambahkan meta `noindex, follow` & canonical di `index.html`, membuat thumbnail `600x400` (`preview.png` & `.webp`) dari `title_bg.png`, serta mendaftarkan game di `games-data.ts`, `dictionaries.ts`, `games-editorial.ts`, dan `GameCard.tsx`.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menyesuaikan struktur dan storage game ke standar static export portal.
- **File Terdampak:** `public/games/ashes-of-oakhaven/*`, `public/images/games/ashes-of-oakhaven.*`, `public/games/images/games/ashes-of-oakhaven.webp`, `src/lib/games-data.ts`, `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`
### [2026-12-08 11:22] - [Frontend] - Penambahan Meta Tag Verifikasi Google Search Console
- **Kondisi Sebelum:** `src/app/layout.tsx` belum memiliki meta tag `google-site-verification` untuk verifikasi kepemilikan di Google Search Console.
- **Perubahan Sesudah:** Menambahkan `verification: { google: "Ah1PLcbGLxlQMDSBQG6VOTwoCrGjzWJOaTLr8d6L8g0" }` pada `export const metadata` di `src/app/layout.tsx`.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menggunakan Metadata API Next.js agar tag `<meta name="google-site-verification" ... />` otomatis dirender rapi di `<head>` seluruh halaman.
- **File Terdampak:** `src/app/layout.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`
### [2026-12-08 10:35] - [SEO & Fullstack] - Upgrade SEO/AdSense Portal, 4 Halaman Trust, Editorial 17 Game & 3 Game Baru (v3.19.0)
- **Kondisi Sebelum:** Pada `v3.18.0`, beranda kanonik masih memakai `/games` tanpa trailing slash disertai `history.replaceState` yang memotong `/` dan JSON-LD `WebSite` ganda di `HomeView.tsx`; URL gambar OG memakai `/games/games/...` melalui `getGamePortalUrl`; regex `X-Robots-Tag` di `public/.htaccess` belum mencocokkan `/games/games/<slug>/index.html`; `Navbar.tsx` meluap `+10px` pada viewport `360px`; kategori `sports` masih kosong (`0` game); portal belum memiliki 4 halaman kebijakan/trust Google AdSense (`/about`, `/privacy-policy`, `/terms`, `/contact`); serta seluruh halaman game memakai template teks generik tanpa `FAQPage` JSON-LD spesifik game.
- **Perubahan Sesudah:**
  1. Memperbaiki kanonik & URL aset di `src/lib/site.ts` (`getGamePortalUrl("")` -> `https://teknotama.com/games/`, tambah `getGameAssetUrl` / `getGameThumbnailUrl`), menghapus `history.replaceState` di `src/app/layout.tsx`, menghapus JSON-LD `WebSite` duplikat di `HomeView.tsx`, memperbarui regex `X-Robots-Tag` di `public/.htaccess`, menonaktifkan index bila kategori kosong, dan menata responsivitas `Navbar.tsx` agar bersih pada lebar `360px`.
  2. Membangun 4 halaman trust AdSense dwibahasa (`/about`, `/privacy-policy` memuat kebijakan cookie Google AdSense + tautan opt-out + `localStorage` tanpa login, `/terms`, `/contact` dengan `admin@teknotama.com`) via `TrustPageView.tsx` serta menautkannya di `Footer.tsx` & `sitemap.ts` (28 URL total).
  3. Mengisi kategori `sports` dan `casual` dengan 3 game HTML5 standalone baru (0 CDN, 0 emoji, Web Audio synth, ID/EN, `600x400` PNG+WebP): `garuda-penalty`, `smash-badminton`, dan `buah-nusantara-merge`.
  4. Membuat modul editorial `src/lib/games-editorial.ts` berisi panduan unik & 3 FAQ spesifik (ID/EN) untuk seluruh 17 game dan 7 kategori, lalu menyinkronkannya ke `PlayPageView.tsx`, `CategoryView.tsx`, dan JSON-LD `FAQPage` di `src/app/play/[slug]/page.tsx`.
- **Masalah yang Ditemukan:** Saat pengujian E2E `buah-nusantara-merge` dan `garuda-penalty`, terdeteksi dua hal: (a) skor akhir `0` awalnya tidak menulis entri `localStorage` bila kunci belum ada, dan (b) jepitan dinding/lantai *substep* pada `buah-nusantara-merge` perlu berjalan setelah resolusi tumbukan antarlingkaran agar tumpukan berat tidak menekan dasar keranjang.
- **Penyelesaian:** Menambahkan persistensi `localStorage` saat inisiasi skor pertama kali (`=== null`) pada ketiga game, memindahkan *wall/floor clamping* setelah resolusi lingkaran di `buah-nusantara-merge`, membangun ulang `npm run build` (`next build --webpack`) hingga 32/32 rute ekspor sukses (`0` error TS), serta mengonfirmasi seluruh cek statis XML/SEO (`28` URL, `0` error) dan Chrome headless (`360x640`, `768x1024`, `1440x900`: `0` console error, `0` horizontal overflow, `0` broken images, dan uji penuh `Start -> Gameplay -> GAME_OVER -> localStorage -> Restart` lulus di ketiga game).
- **File Terdampak:** `src/lib/site.ts`, `src/lib/games-data.ts`, `src/lib/games-editorial.ts`, `src/lib/i18n/dictionaries.ts`, `src/app/layout.tsx`, `src/app/page.tsx`, `src/app/sitemap.ts`, `src/app/about/page.tsx`, `src/app/privacy-policy/page.tsx`, `src/app/terms/page.tsx`, `src/app/contact/page.tsx`, `src/app/category/[category]/page.tsx`, `src/app/play/[slug]/page.tsx`, `src/components/layout/Navbar.tsx`, `src/components/layout/Footer.tsx`, `src/components/layout/TrustPageView.tsx`, `src/components/game/HomeView.tsx`, `src/components/game/GameCard.tsx`, `src/components/game/PlayPageView.tsx`, `src/components/game/CategoryView.tsx`, `public/.htaccess`, `public/games/garuda-penalty/*`, `public/games/smash-badminton/*`, `public/games/buah-nusantara-merge/*`, `public/images/games/*`, `public/games/images/games/*`, `TEKNOGAME_DEVELOPMENT_GUIDE.md`, `UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`, `out/*`

### [2026-12-07 09:48] - Fullstack - Audit dan Revisi SEO Teknis Menyeluruh Teknogames
- **Kondisi Sebelum:** `src/app/layout.tsx` memiliki tag `<title>`, `description`, `canonical`, `og:*`, dan `twitter:*` hardcoded di `<head>` yang berduplikasi dengan Next.js Metadata API serta memakai URL placeholder gambar OG dan domain `www.teknotama.com`. Halaman `src/app/page.tsx` berstatus `"use client"` tanpa `metadata`/`CollectionPage`, halaman kategori belum memiliki `openGraph`/`twitter`/`BreadcrumbList`, halaman `play/[slug]` masih memuat `aggregateRating` dan `FAQPage`, `manage-games` dan 14 `public/games/*/index.html` belum memiliki `noindex`, `public/robots.txt` belum tersedia, dan `GameCard`/`GameHero` memakai `alt=""`.
- **Perubahan Sesudah:** Menghapus meta tag duplikat di `layout.tsx` dan menyeragamkan canonical `https://teknotama.com/games` serta OG image valid; memisahkan `HomeView.tsx` sehingga `src/app/page.tsx` menjadi Server Component dengan metadata & JSON-LD `CollectionPage`; melengkapi metadata dan JSON-LD `CollectionPage`+`BreadcrumbList` di `category/[category]/page.tsx`; menambahkan `gamePlatform` dan menghapus `aggregateRating`/`FAQPage` di `play/[slug]/page.tsx`; menambahkan `src/app/manage-games/layout.tsx` (`noindex, nofollow`); memperbarui `alt` deskriptif di `GameCard.tsx` & `GameHero.tsx`; membuat `public/robots.txt`, menambahkan `X-Robots-Tag` di `public/.htaccess`, dan menyisipkan `<meta name="robots" content="noindex, follow">` ke 14 `public/games/*/index.html`.
- **Masalah yang Ditemukan:** `npx tsc --noEmit` awal mendeteksi tipe rute stale di `.next/dev/types/validator.ts` setelah penambahan `manage-games/layout.tsx`, dan `npm run build` pertama terhenti oleh `SecurityFatalError` Next.js 16.4.3.
- **Penyelesaian:** Menjalankan `npx next typegen` sebelum `npx tsc --noEmit` (lolos), mengulang `npm run build` (`next build --webpack`) hingga exit code 0, serta memverifikasi 36 file HTML di `out/`, `out/robots.txt`, `out/sitemap.xml`, dan `out/ads.txt` dengan hasil 0 kegagalan.
- **File Terdampak:** `src/app/layout.tsx`, `src/app/page.tsx`, `src/components/game/HomeView.tsx`, `src/app/category/[category]/page.tsx`, `src/app/play/[slug]/page.tsx`, `src/app/manage-games/layout.tsx`, `src/components/game/GameCard.tsx`, `src/components/game/GameHero.tsx`, `public/robots.txt`, `public/.htaccess`, `public/games/*/index.html` (14 file), `UPDATE.md`, `../UPDATE.md`, `laporan.md`, `out/`

### [2026-12-07 09:38] - [Fullstack] - Pembuatan Game Baru: Tekno Tetris (Single-File TETR.IO Stacker)
- **Kondisi Sebelum:** Portal TeknoGame belum memiliki game puzzle stacker bergaya TETR.IO.
- **Perubahan Sesudah:**
  1. Membuat public/games/tetris/index.html (Single-File HTML5) dengan fisika SRS+, 7-Bag, 10x20+20 buffer, Lock Delay 500ms (15-move reset), sub-frame DAS/ARR/SDF handling + modal Handling Settings, T-Spin/B2B/Combo/All Clear, Web Audio synth, kontrol keyboard & mobile touch, serta header AdSense ca-pub-2185327779136938.
  2. Menghasilkan aset preview.png (600x400) & .webp di seluruh path portal dan mendaftarkan 	etris di src/lib/games-data.ts dan GameCard.tsx.
- **Masalah yang Ditemukan:** Pada uji E2E 360x800, .board-wrap perlu lex: 1; min-width: 0; agar kanvas menyesuaikan lebar sisa kolom mobile.
- **Penyelesaian:** Menambahkan lex: 1; min-width: 0; pada .board-wrap, lolos uji E2E headless Chrome (360x800 & 1920x1080) dengan 0 error, 0 emoji, dan 	sc --noEmit sukses.
- **File Terdampak:** public/games/tetris/index.html, public/games/tetris/preview.png, public/tetris/preview.png, public/images/games/tetris.*, public/games/images/games/tetris.webp, src/lib/games-data.ts, src/components/game/GameCard.tsx, game-log.md, UPDATE.md, game/UPDATE.md, laporan.md, out/*
### [2026-12-07 09:25] - [Fullstack] - Pembuatan Game Baru: Undercover (Offline & Online Multiplayer)
- **Kondisi Sebelum:** Portal TeknoGame belum memiliki game Social Deduction bertema kata (*Undercover*).
- **Perubahan Sesudah:**
  1. Membuat game modular public/games/undercover/ (index.html, styles.css, config.js, words-data.js berisi 64 pasang kata universal, svg-icons.js zero-emoji, udio.js, pp.js, offline-engine.js, online-supabase.js, dan supabase-undercover-schema.sql).
  2. Mengimplementasikan seluruh mekanisme inti: 3 peran (Civilian, Undercover, Mr. White dengan tebakan 20s), auto-balance 4–20 pemain, speakingOrder bebas Mr. White di giliran 1 Ronde 1, toggle Hide/Unhide kata pribadi, Room Chat Realtime Broadcast, anti-spam Create/Join CAS, sesi sessionStorage + URL param, handler popstate/pagehide anti-ghost, countdown voting 45s + banner 10s terakhir, dan jeda rekap 6s.
  3. Menghasilkan aset preview.png (600x400) & .webp di seluruh path portal dan mendaftarkan undercover di src/lib/games-data.ts dan GameCard.tsx.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Audit sintaks JS, audit zero-emoji/console.log, 	sc --noEmit, dan 
pm run build berjalan lancar.
- **File Terdampak:** public/games/undercover/*, public/undercover/preview.png, public/images/games/undercover.*, public/games/images/games/undercover.webp, src/lib/games-data.ts, src/components/game/GameCard.tsx, game-log.md, UPDATE.md, game/UPDATE.md, laporan.md, out/*
### [2026-12-05 08:05] - [Fullstack] - Audit Teknis Menyeluruh (End-to-End Web & 12 Game)
- **Kondisi Sebelum:**
  1. **[Sedang]** Seluruh 12 game di src/lib/games-data.ts masih memakai 	humbnailUrl: "/games/images/games/.webp" (path rusak/tidak ada), dan GameCard.tsx masih menyimpan sisa case lembah-bromo.
  2. **[Sedang]** 
pm run lint mencatat error eact-hooks/set-state-in-effect pada SearchModal.tsx, LeaderboardModal.tsx, dan manage-games/page.tsx.
  3. **[Minor]** Terdapat import/variabel tidak terpakai (getGamePortalUrl di layout.tsx, DEVICE_ID_KEY dan IP_CACHE_KEY di online-supabase.js).
  4. Hasil audit browser terisolasi (headless Chrome) pada 12 game (ecak-drift, candi-stacker, circuit-flow, cyber-bird, kapal-feri, kopi-klotok, layangan-sanur, 
usantara-runner, packing-master, pasar-terapung, 	ekno-memory, werewolf) menunjukkan 0 console error, 0 404, 0 horizontal overflow di 360x800, 0 emoji, dan 0 console.log.
- **Perubahan Sesudah:**
  1. Memperbarui seluruh 12 	humbnailUrl di src/lib/games-data.ts menjadi /games/<slug>/preview.png dan menghapus case lembah-bromo di GameCard.tsx.
  2. Mengubah SearchModal.tsx dan LeaderboardModal.tsx ke useMemo sehingga bebas setState sinkron di dalam useEffect.
  3. Menghapus import dan konstanta tidak terpakai di layout.tsx dan online-supabase.js, serta menghapus skrip audit sementara.
- **Masalah yang Ditemukan:** Tidak ada error kritis/blocking.
- **Penyelesaian:** Perbaikan path thumbnail, refaktor useMemo, pembersihan dead code, 	sc --noEmit sukses, dan rebuild out/.
- **File Terdampak:** src/lib/games-data.ts, src/components/game/GameCard.tsx, src/components/game/SearchModal.tsx, src/components/game/LeaderboardModal.tsx, src/app/layout.tsx, public/games/werewolf/online-supabase.js, UPDATE.md, laporan.md, out/*
### [2026-12-05 07:53] - [Games] - Anti-Spam Create/Join, Ghost Player Cleanup, & Indikator 10 Detik Voting Werewolf
- **Kondisi Sebelum:** Tombol Buat/Gabung Room rentan spam click, tombol Back atau tutup tab menyisakan ghost player yang membuat fase stuck, dan fase voting belum menampilkan daftar pemain yang belum memilih pada 10 detik terakhir.
- **Perubahan Sesudah:** Menambahkan boolean lock + CAS idempotency pada Create/Join Room, handler popstate + pagehide keepalive + auto-cleanup ghost player & migrasi Host, serta banner #votingUrgentWarning real-time pada emain <= 10 detik.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Lock UI/CAS, keepalive disconnect & ghost timeout cleanup, serta filter pendingVoters real-time.
- **File Terdampak:** public/games/werewolf/online-supabase.js, public/games/werewolf/app.js, public/games/werewolf/index.html, public/games/werewolf/styles.css, public/games/werewolf/svg-icons.js, game-log.md, UPDATE.md, laporan.md, out/*
### [2026-11-30 11:00] - [Games] - Penambahan Fitur Host Kick Pemain di Lobi Werewolf
- **Kondisi Sebelum:** Host belum memiliki tombol untuk mengeluarkan pemain tamu dari lobi online.
- **Perubahan Sesudah:** Menambahkan tombol .btn-kick-player di lobi khusus Host (kickOnlinePlayer via updateRoomStateAtomically), auto-balance role setelah kick, serta deteksi kicked_ids di handleRoomStateSync dengan modal pemberitahuan #onlineNoticeModal.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Implementasi kick player berbasis OCC dan modal pemberitahuan in-game.
- **File Terdampak:** public/games/werewolf/online-supabase.js, public/games/werewolf/index.html, public/games/werewolf/styles.css, game-log.md, UPDATE.md, laporan.md, out/*
### [2026-11-30 10:38] - [Games] - Hotfix Restore Session Werewolf Saat Ctrl+R
- **Kondisi Sebelum:** estoreSessionOnLoad() di online-supabase.js masih memiliki sisa baris saveSessionCache(currentRoomCode, myPlayerId, myPlayerName, ipKey) dengan variabel ipKey yang sudah dihapus, sehingga melempar ReferenceError yang tertangkap catch dan mengembalikan pengguna ke menu utama saat Ctrl+R.
- **Perubahan Sesudah:** Menghapus baris duplikat ber-ipKey tersebut dan menyinkronkan parameter ?room=...&pid=... juga ke window.parent saat dijalankan di dalam iframe /play/werewolf.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Pembersihan sisa variabel ipKey dan sinkronisasi URL parent frame.
- **File Terdampak:** public/games/werewolf/online-supabase.js, game-log.md, UPDATE.md, laporan.md, out/*
### [2026-11-30 10:30] - [Games] - Isolasi Sesi Multi-Tab Werewolf (sessionStorage + URL Params)
- **Kondisi Sebelum:** online-supabase.js memakai localStorage (shared antar-tab) dan pi.ipify.org untuk *auto-rejoin* berbasis IP publik, sehingga tidak bisa membuka beberapa pemain di tab Chrome berbeda atau mabar di 1 WiFi tanpa saling menimpa.
- **Perubahan Sesudah:** Menghapus getClientIdentityKey()/pi.ipify.org dan mengganti saveSessionCache/estoreSessionOnLoad agar menggunakan sessionStorage per-tab + parameter URL ?room=...&pid=....
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Isolasi sesi per-tab yang tetap persisten saat refresh dan reopen tab.
- **File Terdampak:** public/games/werewolf/online-supabase.js, game-log.md, UPDATE.md, laporan.md, out/*
### [2026-11-30 09:46] - [Frontend] - Normalisasi Trailing Slash Parameter Tracker Landing Page
- **Kondisi Sebelum:** Saat mengakses https://teknotama.com/games?ref=teknotamacom di server Apache, trailing slash otomatis ditambahkan menjadi https://teknotama.com/games/?ref=teknotamacom.
- **Perubahan Sesudah:** Menambahkan normalisasi window.history.replaceState di skrip <head> pada src/app/layout.tsx untuk mengubah /games/ menjadi /games sambil mempertahankan query parameter (?ref=teknotamacom) dan hash tanpa reload.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Normalisasi path client-side sebelum hidrasi React.
- **File Terdampak:** src/app/layout.tsx, UPDATE.md, laporan.md, out/*
### [2026-11-28 10:21] - [Fullstack] - Penghapusan Game Lembah Bromo
- **Kondisi Sebelum:** Game lembah-bromo masih tersedia di public/games/lembah-bromo/ dan terdaftar di src/lib/games-data.ts.
- **Perubahan Sesudah:** Direktori public/games/lembah-bromo/ beserta output statisnya dihapus dan entri lembah-bromo dihapus dari src/lib/games-data.ts.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menghapus folder game, membersihkan entri di games-data.ts, dan rebuild static export.
- **File Terdampak:** public/games/lembah-bromo/* (dihapus), src/lib/games-data.ts, game-log.md, UPDATE.md, laporan.md
### [2026-11-28 10:09] - [Games] - Hotfix Tombol Keluar Room Werewolf di Dalam Iframe
- **Kondisi Sebelum:** Tombol keluar room (tnHudLeaveRoom dan tnLeaveOnlineRoom) memanggil window.confirm(). Karena GameFrame.tsx memakai sandbox="allow-scripts allow-same-origin allow-pointer-lock" tanpa llow-modals, browser langsung memblokir dialog confirm() dan mengembalikan alse sehingga leaveRoom(true) tidak pernah terpanggil.
- **Perubahan Sesudah:** Menambahkan modal konfirmasi in-game #leaveRoomConfirmModal di index.html dan mengikatnya ke handleLeaveOnlineClick di pp.js untuk memanggil leaveRoom(true) saat user menekan "Ya, Keluar".
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Mengganti window.confirm() dengan modal HTML/CSS in-game.
- **File Terdampak:** public/games/werewolf/index.html, public/games/werewolf/app.js, game-log.md, UPDATE.md, laporan.md
### [2026-11-28 10:02] - [Games] - Pembaruan 5 Fitur & Perbaikan Bug Target Mati Werewolf
- **Kondisi Sebelum:**
  1. Batas maksimal pemain room online di-hardcode 30 tanpa kontrol Host.
  2. Fase voting belum memiliki countdown otomatis sehingga macet jika ada pemain AFK.
  3. Lencana peran di HUD selalu terbuka dan rentan diintip saat bermain berdekatan.
  4. Mode offline masih memakai lert() tanpa layar rekap voting berjeda, dan #screenVoteResult belum memiliki progress bar visual.
  5. Validasi submitNightAction dan status dead belum dikunci ketat sehingga berisiko memproses target yang sudah gugur.
- **Perubahan Sesudah:**
  1. Menambahkan pengaturan max_players (5-30) oleh Host di lobi, sinkronisasi kuota, serta validasi join & start game.
  2. Mengimplementasikan countdown voting 45 detik berbasis phase_ends_at dengan auto-advance OCC saat  0:00.
  3. Menambahkan toggle Hide/Unhide peran pribadi (eye/eyeOff SVG) secara lokal di HUD dan modal detail peran.
  4. Menyempurnakan #screenVoteResult dengan progress bar dan jeda 6 detik di Mode Online maupun Offline.
  5. Menyeragamkan status kematian (live: false, status: 'dead') dan validasi ketat target hidup di UI maupun submit aksi malam.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Memperbarui index.html, styles.css, pp.js, svg-icons.js, online-supabase.js, dan offline-engine.js di public/games/werewolf/.
- **File Terdampak:** public/games/werewolf/index.html, public/games/werewolf/styles.css, public/games/werewolf/app.js, public/games/werewolf/svg-icons.js, public/games/werewolf/online-supabase.js, public/games/werewolf/offline-engine.js, game-log.md, UPDATE.md, laporan.md
### [2026-11-28 09:46] - [Frontend] - Pemasangan Script & Meta Google AdSense Auto Ads (ca-pub-2185327779136938)
- **Kondisi Sebelum:** src/app/layout.tsx masih menggunakan <Script strategy="afterInteractive"> dengan ID publisher lama ca-pub-3146007647541379 di dalam <body>, dan ke-13 file public/games/*/index.html belum memiliki tag <meta name="google-adsense-account"> maupun script Auto Ads di <head>.
- **Perubahan Sesudah:** Menambahkan <meta name="google-adsense-account" content="ca-pub-2185327779136938"> dan <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2185327779136938" crossorigin="anonymous"> di <head> pada src/app/layout.tsx (menggantikan loader lama) serta pada seluruh 13 file public/games/*/index.html.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Memperbarui src/app/layout.tsx dan menyisipkan tag <meta> serta <script> sebelum </head> di seluruh file index.html game.
- **File Terdampak:** src/app/layout.tsx, public/games/*/index.html (13 file), UPDATE.md, laporan.md, out/*
### [2026-11-24 19:10] - [Frontend] - Kembalikan Latar Badge Hero
- **Kondisi Sebelum:** Latar badge hero berubah menjadi putih saat warna teks dan ikon disesuaikan ke merah.
- **Perubahan Sesudah:** Latar dan border kembali seperti semula; teks dan ikon tetap merah #D9141D.
- **Masalah yang Ditemukan:** Perubahan sebelumnya turut mengubah background di luar permintaan.
- **Penyelesaian:** Menghapus aturan background/border baru dan mengembalikan class latar sebelumnya.
- **File Terdampak:** `src/app/globals.css`, `src/components/game/GameHero.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 19:09] - [Frontend] - Warna Badge Hero Home
- **Kondisi Sebelum:** Teks badge Game Online Gratis Tanpa Download dan ikon Sparkles berwarna rose muda pada latar merah gelap.
- **Perubahan Sesudah:** Teks serta ikon menjadi #D9141D, dengan latar putih salju dan border merah agar kontras terjaga.
- **Masalah yang Ditemukan:** Warna badge tidak sesuai merah brand yang diminta.
- **Penyelesaian:** Menambahkan class badge khusus dan menghapus override dark mode yang mengganti warnanya.
- **File Terdampak:** `src/components/game/GameHero.tsx`, `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 19:02] - [Frontend] - Hilangkan Efek Hover Logo Navbar
- **Kondisi Sebelum:** Hover tautan logo ikut mendapat latar dan warna dari aturan umum navbar; pada dark mode tampil sebagai blok coral.
- **Perubahan Sesudah:** Hover logo tidak lagi mengubah latar atau warna teks brand.
- **Masalah yang Ditemukan:** Pengecualian sebelumnya kalah prioritas dari aturan hover umum.
- **Penyelesaian:** Membuat selector khusus tautan logo dengan prioritas lebih tinggi dan mempertahankan warna teks saat dark mode.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:54] - [Frontend] - Hover Favorit Navbar Konsisten
- **Kondisi Sebelum:** Item Favorit memakai latar putih sendiri saat hover/fokus dark mode, berbeda dari item navbar lain yang memakai coral.
- **Perubahan Sesudah:** Favorit memakai efek hover/fokus coral yang sama seperti item lain; ikon hati tetap merah.
- **Masalah yang Ditemukan:** Latar hover Favorit tidak konsisten dengan navbar.
- **Penyelesaian:** Menghapus override latar putih khusus Favorit dan memakai aturan hover navbar bersama.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:52] - [Frontend] - Ikon Tombol Teknotama Navbar Mengikuti Teks
- **Kondisi Sebelum:** SVG pada tombol teknotama.com navbar memiliki warna putih tetap sehingga berbeda dari teks tombol, terutama pada dark mode dan hover.
- **Perubahan Sesudah:** Ikon mewarisi warna teks tombol melalui currentColor.
- **Masalah yang Ditemukan:** Warna ikon ditentukan terpisah dari warna teks.
- **Penyelesaian:** Mengubah aturan ikon tombol sponsor navbar agar memakai currentColor di kedua tema.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:47] - [Frontend] - Konsistensi Efek Tombol Teknotama
- **Kondisi Sebelum:** Tombol menuju teknotama.com di navbar, halaman utama, halaman permainan, dan footer memakai warna serta efek hover yang berbeda.
- **Perubahan Sesudah:** Semua CTA eksternal memakai merah-putih dengan hover merah tua di light mode, serta coral-hitam dengan hover putih-hitam di dark mode. Ikon mengikuti warna teks.
- **Masalah yang Ditemukan:** Efek tombol partner dan navbar tidak konsisten dengan tombol footer.
- **Penyelesaian:** Menambahkan class bersama dan aturan tema/state yang mengatasi aturan khusus komponen.
- **File Terdampak:** `src/app/globals.css`, `src/app/page.tsx`, `src/components/game/PlayPageView.tsx`, `src/components/layout/Footer.tsx`, `src/components/layout/Navbar.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:45] - [Frontend] - Hapus Inisial dari Kartu Home
- **Kondisi Sebelum:** Kartu pilihan, favorit, hero, dan papan skor di halaman utama menampilkan huruf inisial dari judul permainan di atas gambar atau latar fallback.
- **Perubahan Sesudah:** Teks inisial dihilangkan dari kartu pada home page; gambar permainan, badge, judul, dan latar fallback tetap dipakai.
- **Masalah yang Ditemukan:** Inisial judul tampil sebagai teks dekoratif pada kartu.
- **Penyelesaian:** Menghapus elemen inisial home-only dan menonaktifkan monogram untuk GameCard yang dipakai di home page.
- **File Terdampak:** `src/app/page.tsx`, `src/components/game/GameHero.tsx`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:42] - [Frontend] - Warna Logo Footer Menyamai Navbar
- **Kondisi Sebelum:** Teks Game pada logo footer selalu coral, berbeda dari warna logo navbar pada light mode.
- **Perubahan Sesudah:** Warna Game footer menjadi #D9141D pada light mode dan #FF6B70 pada dark mode, sama seperti navbar.
- **Masalah yang Ditemukan:** Aksen logo footer tidak mengikuti warna tema yang digunakan navbar.
- **Penyelesaian:** Menambahkan class khusus dan aturan warna untuk kedua tema.
- **File Terdampak:** `src/app/globals.css`, `src/components/layout/Footer.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:41] - [Frontend] - Warna Logo Navbar dan Tombol Kunjungi Teknotama
- **Kondisi Sebelum:** Warna aksen logo Game dan tombol Kunjungi Teknotama bergantung pada aturan generik sehingga perbedaan warna antar tema tidak konsisten terlihat.
- **Perubahan Sesudah:** Logo memakai merah #D9141D pada light mode dan coral #FF6B70 pada dark mode. Tombol footer memakai latar merah dengan teks putih pada light mode, lalu coral dengan teks hitam pada dark mode; hover tetap kontras.
- **Masalah yang Ditemukan:** Aturan generik dan utilitas warna tidak cukup eksplisit untuk kedua elemen.
- **Penyelesaian:** Menambahkan class khusus dan aturan tema berprioritas tinggi untuk state normal dan hover.
- **File Terdampak:** `src/app/globals.css`, `src/components/layout/Navbar.tsx`, `src/components/layout/Footer.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:32] - [Frontend] - Audit Kontras dan Konsistensi Warna
- **Kondisi Sebelum:** Sebagian aksen masih memakai merah muda/merah lama; warna teks dasar body dipatok terang; ikon Favorit navbar pada hover dark mode berhadapan dengan latar coral sehingga kontras rendah; beberapa kontrol/footer menggunakan warna lama.
- **Perubahan Sesudah:** Aksen utama diseragamkan ke #D9141D dan coral #FF6B70, warna teks dasar mengikuti token light/dark, ikon Favorit tetap merah dengan hover putih salju di dark mode, serta separator dan kontrol memakai warna tema yang konsisten. Palet #F5EDDA pada papan rekor dipertahankan.
- **Masalah yang Ditemukan:** Kontras rendah pada beberapa teks/icon dan warna komponen yang tidak selaras dengan palet aktif.
- **Penyelesaian:** Menyesuaikan token/aturan CSS tema dan kelas warna komponen; teks kecil memakai warna dengan kontras lebih kuat pada latarnya.
- **File Terdampak:** `src/app/globals.css`, `src/app/layout.tsx`, `src/app/not-found.tsx`, `src/app/page.tsx`, `src/components/game/CategoryView.tsx`, `src/components/game/GameGrid.tsx`, `src/components/game/PlayPageView.tsx`, `src/components/layout/ClientLayout.tsx`, `src/components/layout/Footer.tsx`, `src/components/layout/Navbar.tsx`, `src/lib/games-data.ts`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 21:28] - [Frontend] - Warna Ikon Favorit Navbar Tetap
- **Kondisi Sebelum:** Aturan hover navbar mengubah semua ikon menjadi hitam, termasuk ikon hati Favorit.
- **Perubahan Sesudah:** Ikon hati tetap merah saat item Favorit di-hover atau difokuskan; warna teks item tetap mengikuti efek navbar.
- **Masalah yang Ditemukan:** Warna ikon hati berubah dari merah ke hitam saat hover.
- **Penyelesaian:** Menambahkan class khusus pada tautan Favorit dan override warna SVG dengan prioritas tema.
- **File Terdampak:** `src/components/layout/Navbar.tsx`, `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 21:12] - [Frontend] - Kontras Tombol Layanan Teknotama
- **Kondisi Sebelum:** Tombol layanan atas memakai teks merah gelap pada latar merah; ikon tombol footer berwarna abu, berbeda dari teks.
- **Perubahan Sesudah:** Tombol atas memakai teks dan ikon putih dengan hover merah gelap; ikon footer mengikuti warna teks tombol.
- **Masalah yang Ditemukan:** Kontras tombol atas rendah dan ikon footer tidak seragam dengan teks.
- **Penyelesaian:** Memperbarui token warna tombol layanan serta aturan warna SVG tombol sponsor footer.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 20:55] - [Frontend] - Kontras Hover Switch Navbar
- **Kondisi Sebelum:** Hover pada switch tema dan bahasa memakai warna umum yang kurang membedakan tombol dari latar.
- **Perubahan Sesudah:** Switch tema dan pilihan bahasa tidak aktif mendapat latar coral serta ikon/teks gelap; bahasa aktif tetap merah-putih.
- **Masalah yang Ditemukan:** Ikon switch tema dan state bahasa tidak aktif kurang menonjol saat diarahkan kursor.
- **Penyelesaian:** Menambahkan aturan hover dan focus-visible khusus untuk switch tema serta tombol bahasa tidak aktif.
- **File Terdampak:** `src/components/layout/Navbar.tsx`, `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 20:38] - [Frontend] - Efek Hover Konsisten pada Navbar
- **Kondisi Sebelum:** Hanya tombol Main Acak yang punya state hover/fokus coral khusus dark mode; item navbar lain memakai efek berbeda.
- **Perubahan Sesudah:** Semua tautan dan tombol navbar memakai latar coral serta teks/ikon hitam pada hover/fokus dark mode, kecuali switch tema dan bahasa.
- **Masalah yang Ditemukan:** Efek kursor tidak seragam dan ikon beberapa item kurang terlihat.
- **Penyelesaian:** Memperluas selector dark mode untuk interaksi navbar dan mengecualikan kontrol beratribut aria-pressed.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 20:22] - [Frontend] - Warna Teks Dimulai Di Sini Konsisten
- **Kondisi Sebelum:** Highlight teks memakai warna putih di atas latar merah.
- **Perubahan Sesudah:** Teks memakai warna #D9141D secara konsisten di light dan dark mode tanpa latar highlight.
- **Masalah yang Ditemukan:** Gaya sebelumnya tidak sesuai warna yang diminta.
- **Penyelesaian:** Mengatur warna foreground dan text fill pada selector hero yang sama untuk kedua tema.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 20:05] - [Frontend] - Warna Konsisten Frasa Dimulai Di Sini
- **Kondisi Sebelum:** Frasa pada judul hero berganti dari merah gelap ke coral antara light dan dark mode.
- **Perubahan Sesudah:** Frasa memakai Snow White di atas highlight merah Teknotama yang konsisten pada kedua tema.
- **Masalah yang Ditemukan:** Warna tema sebelumnya berubah saat berganti mode.
- **Penyelesaian:** Menetapkan warna teks dan latar highlight di rule bersama serta menghapus override dark mode khusus.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 19:47] - [Frontend] - Kontras Hover Main Acak Navbar
- **Kondisi Sebelum:** Ikon Main Acak berwarna abu statis dan kurang terlihat saat hover di dark mode.
- **Perubahan Sesudah:** Tombol memakai latar coral dengan teks serta ikon hitam saat hover dan fokus keyboard di dark mode.
- **Masalah yang Ditemukan:** Warna ikon statis tidak menyesuaikan warna hover tombol.
- **Penyelesaian:** Menambahkan class tombol dan aturan tema khusus untuk hover/focus-visible beserta ikon.
- **File Terdampak:** `src/components/layout/Navbar.tsx`, `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 19:32] - [Frontend] - Kontras Tombol Lihat yang Populer saat Hover
- **Kondisi Sebelum:** Saat hover di light mode, tombol berubah berlatar putih dan teksnya juga putih sehingga tidak terbaca.
- **Perubahan Sesudah:** Teks dan ikon tombol memakai warna gelap pada hover light mode; dark mode tetap mengikuti aturan teks terang.
- **Masalah yang Ditemukan:** Warna hover dari utility text-white bertabrakan dengan latar hover putih.
- **Penyelesaian:** Menetapkan warna teks eksplisit pada aturan hover tombol hero di light mode.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 19:18] - [Frontend] - Kontras Kotak Isi Light Mode
- **Kondisi Sebelum:** Kotak informasi pada kartu detail game di light mode menggunakan warna yang sama dengan panel sehingga batas dan isinya kurang terlihat.
- **Perubahan Sesudah:** Kotak memperoleh tint merah tipis dan garis pembatas lembut; teks tetap gelap untuk kontras.
- **Masalah yang Ditemukan:** Aturan tema terang menimpa latar g-black/20 dengan Snow White.
- **Penyelesaian:** Memisahkan aturan kotak isi dari aturan tombol dan memberi latar merah transparan khusus untuk kotak tersebut.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 19:05] - [Frontend] - Warna Tautan Teknotama di Navbar Dark Mode
- **Kondisi Sebelum:** Teks dan ikon pada tombol teknotama.com tetap gelap di light dan dark mode.
- **Perubahan Sesudah:** Saat dark mode, latar tombol merah dan teks serta ikon menjadi Snow White; light mode mempertahankan teks gelap.
- **Masalah yang Ditemukan:** Warna teks pada tautan tidak berbeda antartema.
- **Penyelesaian:** Menambahkan override tema gelap pada tombol sponsor navbar dengan kombinasi merah dan putih yang kontras.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:41] - [Frontend] - Tipografi Website Lebih Jelas dan Konsisten
- **Kondisi Sebelum:** Judul, isi, dan kontrol memakai kombinasi Space Grotesk, Plus Jakarta Sans, Georgia, serta monospace dengan tracking lebar.
- **Perubahan Sesudah:** Font sistem Segoe UI/system-ui dipakai pada judul, isi, dan kontrol; monospace hanya tersedia untuk utilitas kode. Judul memakai kapitalisasi normal.
- **Masalah yang Ditemukan:** Build gagal saat mencoba mengambil Inter dari Google Fonts karena koneksi jaringan ditolak.
- **Penyelesaian:** Menghapus kebutuhan unduh font dan memakai font sistem lokal agar build bisa berjalan offline; tracking kontrol dikurangi.
- **File Terdampak:** `src/app/layout.tsx`, `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:32] - [Frontend] - Tampilan Ringkas Peringkat 2�5
- **Kondisi Sebelum:** Baris peringkat 2�5 menampilkan thumbnail besar dan angka skor dengan ukuran besar.
- **Perubahan Sesudah:** Thumbnail dihapus, nomor peringkat dan nama game tetap ditampilkan, sementara angka poin diperkecil agar lebih proporsional.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Merapikan layout daftar skor pada section papan rekor.
- **File Terdampak:** `src/app/page.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:22] - [Frontend] - Samakan Sumber Gambar Papan Rekor dengan Katalog
- **Kondisi Sebelum:** Kartu peringkat pertama hanya mencoba satu URL thumbnail dan berakhir pada artwork fallback ketika URL tidak tersedia.
- **Perubahan Sesudah:** Papan rekor memakai urutan kandidat gambar dan fallback yang sama seperti kartu katalog, mencakup file WebP dan preview PNG.
- **Masalah yang Ditemukan:** URL thumbnail tunggal tidak cocok dengan aset yang berhasil dipakai katalog.
- **Penyelesaian:** Menambahkan fallback URL berdasarkan slug di komponen artwork papan rekor untuk peringkat pertama dan daftar peringkat.
- **File Terdampak:** `src/app/page.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:12] - [Frontend] - Gambar Game Peringkat Tertinggi di Papan Rekor
- **Kondisi Sebelum:** Kartu peringkat pertama menerima URL thumbnail placeholder dari data game sehingga gambar tidak muncul.
- **Perubahan Sesudah:** URL gambar dibuat dari slug game pada skor tertinggi untuk memuat thumbnail yang sesuai.
- **Masalah yang Ditemukan:** Metadata thumbnail memiliki path placeholder.
- **Penyelesaian:** Menggunakan path /images/games/{slug}.webp dari ID/slug game saat menyiapkan skor lokal.
- **File Terdampak:** `src/app/page.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 18:02] - [Frontend] - Padding Bagian Papan Rekor
- **Kondisi Sebelum:** Header papan rekor memiliki garis bawah dan padding lebar sebelum konten skor.
- **Perubahan Sesudah:** Garis dihapus dan padding serta jarak konten dirapatkan, konsisten dengan bagian permainan favorit.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menyamakan kelas styling section papan rekor dengan section favorit.
- **File Terdampak:** `src/app/page.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 17:55] - [Frontend] - Padding Bagian Permainan Favorit
- **Kondisi Sebelum:** Header favorit memiliki garis bawah dan jarak/padding lebar sebelum daftar game.
- **Perubahan Sesudah:** Garis dihapus, padding kartu dipersempit, dan jarak antara header dengan konten dirapatkan.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Mengubah kelas styling pada section favorit.
- **File Terdampak:** `src/app/page.tsx`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 17:48] - [Frontend] - Penyamaan Warna Main Acak Footer
- **Kondisi Sebelum:** Tombol Main Acak mewarisi warna merah gelap berbeda dari aksen tautan footer.
- **Perubahan Sesudah:** Warna tombol dan hover disamakan dengan aksen footer serta tetap kontras di kedua tema.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menambahkan aturan CSS khusus footer untuk state normal dan hover.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 17:42] - [Frontend] - Footer Hitam dan Pengurangan Warna Krem
- **Kondisi Sebelum:** Footer memakai permukaan abu terang dan beberapa state umum memakai warna krem.
- **Perubahan Sesudah:** Footer memakai #101010 dengan teks #FFFAFA, teks sekunder abu terang, serta tombol dan tautan beraksen merah; warna krem di elemen umum diganti Snow White. Krem tetap dipakai pada papan rekor sesuai palet.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Memperbarui token dan aturan CSS footer untuk kedua tema serta warna permukaan state interaksi.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 17:42] - [Frontend] - Footer Hitam dan Pengurangan Warna Krem
- **Kondisi Sebelum:** Footer memakai permukaan abu terang dan beberapa state umum memakai warna krem.
- **Perubahan Sesudah:** Footer memakai #101010 dengan teks #FFFAFA, teks sekunder abu terang, serta tombol dan tautan beraksen merah; warna krem di elemen umum diganti Snow White. Krem tetap dipakai pada papan rekor sesuai palet.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Memperbarui token dan aturan CSS footer untuk kedua tema serta warna permukaan state interaksi.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 17:33] - [Frontend] - Penyelarasan Palet Warna Teknotama
- **Kondisi Sebelum:** Palet website menggunakan abu kemerahan dan aksen pink yang belum mengikuti identitas warna Teknotama.
- **Perubahan Sesudah:** Mengatur token light/dark, latar, teks, garis, aksen merah #D9141D, hover, serta highlight papan rekor #F5EDDA agar kontras tetap jelas.
- **Masalah yang Ditemukan:** File game/UPDATE.md belum tersedia pada struktur project.
- **Penyelesaian:** Menambahkan catatan pembaruan pada UPDATE.md dan membuat game/UPDATE.md sebagai log versi khusus game sesuai workflow.
- **File Terdampak:** `src/app/globals.css`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`

### [2026-11-24 09:30] - [Frontend] - Penyesuaian Warna Ikon Kategori di Bawah Game agar Seragam dengan Navbar
- **Kondisi Sebelum:**
  1. Ikon kategori pada bilah kontrol di bawah iframe game (`GameFrame.tsx`) menggunakan prop `variant="dark"` secara statis.
  2. Saat mode terang, ikon tetap berwarna terang/pudar (misalnya hijau mint `#6ee7b7` untuk Adventure) sehingga kontrasnya rendah dan tidak serasi dengan ikon kategori di navbar (`#047857`).
- **Perubahan Sesudah:**
  1. Menghapus prop `variant="dark"` pada `CategoryIcon` di `GameFrame.tsx` dan `PlayPageView.tsx`, sehingga warnanya otomatis adaptif sesuai tema: menggunakan `--category-icon-light` saat light mode dan `--category-icon-dark` saat dark mode persis seperti di navbar kategori.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Memperbarui pemanggilan komponen `CategoryIcon` dan memverifikasi build.
- **File Terdampak:** `src/components/game/GameFrame.tsx`, `src/components/game/PlayPageView.tsx`, `UPDATE.md`, `laporan.md`

### [2026-11-24 09:22] - [Frontend] - Penyesuaian Spasi di Atas Permainan Lainnya Untuk Anda
- **Kondisi Sebelum:**
  1. Pada halaman gameplay (`/play/[slug]`), terdapat jarak vertikal kosong yang lebar (~40px) di antara kartu gameplay/informasi dan judul "Permainan Lainnya Untuk Anda" / "More Games For You" akibat kombinasi `space-y-6` pada kontainer utama dan padding section.
- **Perubahan Sesudah:**
  1. Menggunakan class `.play-page-recommendations` dengan `margin-top: 6px !important` dan `padding-top: 0 !important` serta inline style penjamin pada section di `PlayPageView.tsx` agar margin bawaan `space-y-6` tidak memaksa jarak berlebih.
  2. Memastikan `GoogleAdSlot` hanya dirender bersyarat jika `adSlot` terisi sehingga tidak menyisakan ruang kosong.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Menambahkan class spesifik di `globals.css` dan memperbarui `PlayPageView.tsx`.
- **File Terdampak:** `src/components/game/PlayPageView.tsx`, `src/app/globals.css`, `UPDATE.md`, `laporan.md`

### [2026-11-24 09:00] - [Frontend] - Perbaikan Kontras Teks Judul Breadcrumb pada Dark Mode
- **Kondisi Sebelum:**
  1. Pada halaman gameplay (`/play/[slug]`) dan kategori (`/category/[category]`), teks judul terakhir pada jejak navigasi / breadcrumb (misalnya "Nusantara Runner: Escape to Bali", "Kapal Feri", dll.) berwarna hitam (`#161616`) karena aturan statis `main nav[aria-label="Jejak navigasi"] > span:last-child { color: #161616; }` di `globals.css` tanpa override dark mode.
  2. Saat dark mode aktif dengan background gelap (`#17181c`), teks judul menjadi hitam di atas background hitam sehingga tidak terbaca / tidak terlihat sama sekali.
- **Perubahan Sesudah:**
  1. Mengubah aturan di `src/app/globals.css` agar memakai `var(--ink)` untuk light mode, serta menambahkan selector dark mode `html[data-theme="dark"] main nav[aria-label*="navigasi"] > span:last-child` dengan warna terang `#f3f4f6 !important`.
  2. Memperbarui `PlayPageView.tsx` dan `CategoryView.tsx` dengan class utilitas adaptif `text-slate-900 dark:text-slate-100`.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Memperbarui CSS selector di `globals.css` dan komponen terkait, lalu memverifikasi build static page.
- **File Terdampak:** `src/app/globals.css`, `src/components/game/PlayPageView.tsx`, `src/components/game/CategoryView.tsx`, `UPDATE.md`, `laporan.md`

### [2026-11-26 10:36] - [Games & Backend] - Revisi Arsitektur Werewolf: Auto-Shuffle, Room Chat Broadcast, Hemat Query, Session IP, & Keluar Room
- **Kondisi Sebelum:**
  1. Mode online/offline masih menampilkan grid kartu tertutup sebelum reveal peran, dan engine online masih menjalankan polling `SELECT` setiap 1.2 detik.
  2. Belum tersedia fitur Room Chat diskusi, auto-restore sesi berbasis IP saat refresh, serta tombol keluar room di HUD selama permainan aktif.
- **Perubahan Sesudah:**
  1. Menghapus grid kartu tertutup di `index.html`, `online-supabase.js`, dan `offline-engine.js`; saat Host mulai game (`status: 'playing'`), role langsung diacak dan dibagikan ke masing-masing pemain.
  2. Menambahkan Room Chat berbasis Supabase Realtime Broadcast (`#roomChatDrawer`, toggle Host `chat_enabled`, badge unread, serta pemisahan Dead Chat untuk pemain gugur) dan ikon SVG baru di `svg-icons.js` (0 emoji).
  3. Menghapus polling `roomPollingInterval`, menerapkan `SELECT` tunggal saat gabung/restore, CAS optimistik berbasis memori lokal, dan debounce 300ms pada pengaturan role.
  4. Menambahkan `getClientIdentityKey()` (IP publik via `api.ipify.org` dengan cache 24 jam + fallback Device ID) dan `restoreSessionOnLoad()` untuk auto-reconnect saat refresh.
  5. Mengaktifkan `#btnHudLeaveRoom` di HUD dengan transfer Host otomatis, `DELETE` room bila kosong, pembersihan `localStorage`, dan `removeChannel` Realtime.
- **Masalah yang Ditemukan:** Validasi sintaks JS semua modul Werewolf lulus (`OK`).
- **Penyelesaian:** Menggabungkan seluruh perubahan secara modular di `public/games/werewolf/*` dan mendokumentasikannya di `game-log.md`, `UPDATE.md`, dan `laporan.md`.
- **File Terdampak:** `public/games/werewolf/index.html`, `public/games/werewolf/styles.css`, `public/games/werewolf/app.js`, `public/games/werewolf/online-supabase.js`, `public/games/werewolf/offline-engine.js`, `public/games/werewolf/svg-icons.js`, `game-log.md`, `UPDATE.md`, `laporan.md`

### [2026-11-24 14:02] - [Games] - Responsivitas Badge Role HUD & Peningkatan Kapasitas Room Werewolf ke 30 Pemain
- **Kondisi Sebelum:**
  1. `.hud-left` di `public/games/werewolf/styles.css` belum memiliki `flex-wrap: wrap`, sehingga di layar sempit badge `#hudMyRoleBadge` berisiko terpotong.
  2. Batas maksimal pemain dalam satu room Werewolf adalah 15 orang.
- **Perubahan Sesudah:**
  1. Menambahkan `flex-wrap: wrap` pada `.hud-left` dan `flex-shrink: 0` pada `.hud-right` agar badge peran `#hudMyRoleBadge` selalu tampil utuh di layar selama permainan berlangsung.
  2. Menaikkan batas maksimal pemain dari 15 menjadi 30 pemain pada mode online (`online-supabase.js`), offline (`offline-engine.js`), dan teks UI/i18n (`index.html`).
- **Masalah yang Ditemukan:** Validasi sintaks JS semua skrip Werewolf lulus.
- **Penyelesaian:** Menyesuaikan CSS flex-wrap HUD dan konstanta batas maksimal pemain.
- **File Terdampak:** `public/games/werewolf/styles.css`, `public/games/werewolf/online-supabase.js`, `public/games/werewolf/offline-engine.js`, `public/games/werewolf/index.html`, `UPDATE.md`, `laporan.md`

### [2026-11-24 13:59] - [Games] - Pembagian Kartu Langsung ke Semua Pemain Werewolf Online
- **Kondisi Sebelum:**
  1. Pemilihan kartu bergiliran 1-by-1 berisiko gagal mengunci kartu bila terjadi konflik CAS saat auto-pick (`autoPickHandledTurnKey` terkunci sebelum retry berhasil), sehingga ada pemain yang tetap tidak mendapat kartu.
- **Perubahan Sesudah:**
  1. Mengubah `startOnlineGame()` di `public/games/werewolf/online-supabase.js` agar langsung membagikan 1 kartu acak unik ke setiap pemain saat permainan dimulai.
  2. `renderOnlineCardPick()` langsung menampilkan kartu peran milik masing-masing pemain (`is-mine`), deskripsi peran, tombol `Saya Siap` dengan penghitung sisa pemain belum siap, dan timer auto-ready 15 detik.
- **Masalah yang Ditemukan:** Validasi sintaks JS `online-supabase.js` lulus.
- **Penyelesaian:** Menghilangkan fase rebutan/antrean tulis DB saat pembagian kartu online.
- **File Terdampak:** `public/games/werewolf/online-supabase.js`, `UPDATE.md`, `laporan.md`

### [2026-11-24 13:23] - [Games] - Pemilihan Kartu Werewolf Online Bergiliran 1-by-1 (3 Detik/Pemain)
- **Kondisi Sebelum:**
  1. Seluruh pemain memilih kartu secara bersamaan dengan timer global 30 detik.
- **Perubahan Sesudah:**
  1. Mengubah fase `card_pick` di `public/games/werewolf/online-supabase.js` menjadi bergiliran 1-by-1 sesuai urutan pemain masuk room (`card_pick_turn_index`).
  2. Setiap pemain mendapat timer 3 detik (`card_pick_turn_start_time`); jika melewati 3 detik belum memilih, kartu tersisa otomatis dipilihkan (`auto-pick`) dengan fallback Host pada detik ke-4 agar antrean tidak macet.
  3. Menambahkan teks status giliran aktif di `public/games/werewolf/index.html` (ID/EN).
- **Masalah yang Ditemukan:** Validasi sintaks JS `index.html` dan `online-supabase.js` lulus.
- **Penyelesaian:** Mengelola giliran dan reset timestamp per giliran di dalam `updateRoomStateAtomically`.
- **File Terdampak:** `public/games/werewolf/online-supabase.js`, `public/games/werewolf/index.html`, `UPDATE.md`, `laporan.md`

### [2026-11-24 12:38] - [Games] - Popup Peran In-Game, Counter Belum Siap, dan Perbaikan Desync Voting Werewolf
- **Kondisi Sebelum:**
  1. Badge peran di HUD belum memiliki popup detail deskripsi peran saat diklik.
  2. Status menunggu di fase pilih kartu belum menunjukkan berapa orang lagi yang belum menekan tombol Siap.
  3. Saat voting, perbedaan kondisi `undefined` vs `null` pada `p.vote`, tidak adanya guard `status !== 'day_voting'`, polling yang hanya mengecek `updated_at`, serta penghapusan room 10 detik setelah Game Over menyebabkan sebagian pemain sudah selesai sementara pemain lain masih tertahan di layar voting.
- **Perubahan Sesudah:**
  1. Mengubah `#hudMyRoleBadge` menjadi tombol interaktif yang membuka `#roleInfoModal` (ikon, nama, dan deskripsi peran) sepanjang permainan.
  2. Menampilkan sisa pemain yang belum siap pada tombol menunggu di `renderOnlineCardPick` (`waiting_other_players_count`) dan sisa pemain yang belum memilih di `renderOnlineDayVoting` (`vote_submitted_count`).
  3. Menambahkan guard `status !== 'day_voting'` dan `isSubmittingVote` di `submitVoteOnline`, pengecekan ketat `vote !== null && vote !== undefined`, preservasi pilihan target saat polling, pengecekan `room.status !== currentRoomData.status` di `startRoomPolling`, serta menghentikan polling dan menunda `deleteCurrentRoom` menjadi 30 detik sekali jalan di `renderOnlineGameOver`.
- **Masalah yang Ditemukan:** Validasi sintaks JS seluruh skrip Werewolf lulus.
- **Penyelesaian:** Menyelaraskan sinkronisasi state voting dan UI popup peran di `index.html`, `app.js`, dan `online-supabase.js`.
- **File Terdampak:** `public/games/werewolf/index.html`, `public/games/werewolf/app.js`, `public/games/werewolf/online-supabase.js`, `UPDATE.md`, `laporan.md`

### [2026-11-24 12:24] - [Games] - Perbaikan Seer Auto-Close, Indikator & Timer Pick Card, Rekap Voting, dan Role HUD Werewolf
- **Kondisi Sebelum:**
  1. Saat giliran Seer, polling 1.2 detik memanggil `renderOnlineNight` berulang kali dan mengosongkan daftar target serta menyembunyikan hasil terawangan Seer.
  2. Kartu yang sudah diambil pemain memiliki kelas `taken` sehingga tampak redup, dan belum ada tampilan kuota sisa kartu maupun timer auto-pick.
  3. Setelah semua pemain selesai voting, game langsung lompat ke malam berikutnya tanpa menampilkan jumlah suara tiap pemain dan siapa yang tereliminasi.
  4. HUD atas belum menampilkan peran pemain selama permainan berlangsung.
- **Perubahan Sesudah:**
  1. Menambahkan guard `lastRenderedNightKey` di `renderOnlineNight` serta memigrasikan `submitNightAction` dan `advanceNightStep` ke `updateRoomStateAtomically`.
  2. Menambahkan kelas `.is-mine` + badge `MILIKMU`/`YOURS`, nama pengambil kartu di bagian belakang kartu terambil, badge kuota terpilih/sisa kartu (`#cardPickQuotaBadge`), serta timer 30 detik dengan auto-pick & auto-ready saat waktu habis.
  3. Menambahkan layar `#screenVoteResult` (`day_vote_result`) yang menampilkan rekapitulasi suara setiap pemain dan pemain yang tereliminasi sebelum masuk ke malam/game over.
  4. Menambahkan badge peran `#hudMyRoleBadge` pada HUD atas melalui `WerewolfApp.setHudRole(role)`.
- **Masalah yang Ditemukan:** Validasi sintaks JS semua skrip Werewolf lulus.
- **Penyelesaian:** Menyelaraskan state sinkronisasi online dan UI layar baru dalam `index.html`, `styles.css`, `app.js`, `online-supabase.js`, dan `offline-engine.js`.
- **File Terdampak:** `public/games/werewolf/index.html`, `public/games/werewolf/styles.css`, `public/games/werewolf/app.js`, `public/games/werewolf/online-supabase.js`, `public/games/werewolf/offline-engine.js`, `UPDATE.md`, `laporan.md`

### [2026-11-24 12:04] - [Games] - Perbaikan Bug Race Condition Pick Card Werewolf Online
- **Kondisi Sebelum:**
  1. `pickCardAtomically` dan `syncPlayerReadyState` di `public/games/werewolf/online-supabase.js` langsung menimpa kolom JSONB `game_state` menggunakan cache lokal tanpa membaca state terbaru atau mengecek versi `updated_at`.
  2. Ketika banyak pemain memilih kartu atau menekan "Saya Siap" hampir bersamaan, update saling menimpa (lost update) sehingga pemain lain kehilangan kartu atau kehabisan kartu yang bisa dipilih.
- **Perubahan Sesudah:**
  1. Menambahkan helper `updateRoomStateAtomically` yang membaca `game_state` dan `updated_at` terbaru, memvalidasi ulang ketersediaan kartu/pemain, lalu melakukan update CAS (`.eq('updated_at', freshRow.updated_at)`) dengan retry otomatis jika terjadi konflik.
  2. Menerapkan `isPickingCard` lock untuk mencegah klik ganda saat memilih kartu, serta memakai `updateRoomStateAtomically` pada `syncPlayerReadyState`.
- **Masalah yang Ditemukan:** Validasi sintaks JS `online-supabase.js` lulus.
- **Penyelesaian:** Menyerahkan serialisasi penulisan `game_state` ke CAS `updated_at` di Supabase tanpa perlu perubahan skema SQL.
- **File Terdampak:** `public/games/werewolf/online-supabase.js`, `UPDATE.md`, `laporan.md`

### [2026-11-24 08:20] - [Backend / Server Config] - Perbaikan 403 Forbidden pada /games/manage-games/ di .htaccess
- **Kondisi Sebelum:**
  1. Next.js static export menghasilkan `manage-games.html` sekaligus folder `manage-games/` (berisi payload RSC tanpa `index.html`).
  2. Di `public/.htaccess`, rule rewrite `.html` memakai `RewriteCond %{REQUEST_FILENAME} !-d`, sehingga saat user membuka `/games/manage-games/` (yang merupakan folder fisik tanpa `index.html`), rewrite dilewati dan `Options -Indexes` memicu `403 Forbidden`.
- **Perubahan Sesudah:**
  1. Memperbarui `public/.htaccess` agar me-rewrite `^(.+?)/?$` ke `/games/$1.html` selama bukan file fisik (`!-f`) dan file `$1.html` tersedia.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Memperbarui rule di `public/.htaccess` dan mencatat agar file `.htaccess` ikut di-upload ulang ke server setelah `npm run build`.
- **File Terdampak:** `public/.htaccess`, `UPDATE.md`, `laporan.md`

### [2026-11-24 08:11] - [Frontend] - Konversi Preview ke WebP Menyeluruh & Pengurangan Efek Blur GPU di Hero
- **Kondisi Sebelum:**
  1. `GameHero.tsx` dan `thumbnailUrl` di `games-data.ts` masih menggunakan `.png` (`/games/<slug>/preview.png`).
  2. `GameHero.tsx` memakai dua layer `blur-[120px]` besar serta beberapa `backdrop-blur-md` yang membebani rendering GPU/CPU mobile.
- **Perubahan Sesudah:**
  1. Mengarahkan sumber preview di `GameHero.tsx` dan `thumbnailUrl` di `src/lib/games-data.ts` ke `/games/images/games/<slug>.webp` (dengan fallback ke `.png` di `GameHero.tsx`).
  2. Mengganti dua elemen `blur-[120px]` di `GameHero.tsx` menjadi `radial-gradient` CSS biasa dan menghilangkan `backdrop-blur` berlapis pada badge/footer kartu Hero.
- **Masalah yang Ditemukan:** `npx tsc --noEmit` lulus tanpa error.
- **Penyelesaian:** Memverifikasi TypeScript dengan `npx tsc --noEmit` dan melakukan commit sesuai workflow.
- **File Terdampak:** `src/components/game/GameHero.tsx`, `src/lib/games-data.ts`, `UPDATE.md`, `laporan.md`

### [2026-11-24 08:05] - [Frontend] - Perbaikan Hydration Mismatch pada Head AdSense & Urutan Game Beranda
- **Kondisi Sebelum:**
  1. `<script async src="...adsbygoogle.js">` di dalam `<head>` pada `layout.tsx` menyuntikkan skrip `show_ads_impl` sebelum React hydration selesai sehingga memicu *Hydration failed* pada `<head>`.
  2. `useState` di `src/app/page.tsx` memanggil `getCachedGameOrder()` (`localStorage`) saat render awal sehingga urutan kartu Hero berbeda antara server (`nusantara-runner`) dan client (`werewolf`).
- **Perubahan Sesudah:**
  1. Mengganti loader AdSense di `layout.tsx` menggunakan `next/script` (`strategy="afterInteractive"`) di dalam `<body>`.
  2. Menginisialisasi `games` di `src/app/page.tsx` dengan `INITIAL_GAMES` lalu menerapkan `getCachedGameOrder()` di dalam `useEffect`.
- **Masalah yang Ditemukan:** `npx tsc --noEmit` lulus tanpa error; `npm run build` di sandbox tetap terkendala jaringan untuk Google Fonts.
- **Penyelesaian:** Memverifikasi TypeScript dengan `npx tsc --noEmit` dan melakukan commit perubahan.
- **File Terdampak:** `src/app/layout.tsx`, `src/app/page.tsx`, `UPDATE.md`, `laporan.md`

### [2026-11-24 08:02] - [Frontend] - Sembunyikan Placeholder Slot Iklan Sementara (Mode Auto Ads)
- **Kondisi Sebelum:**
  1. Ketika `NEXT_PUBLIC_ADSENSE_CLIENT_ID` dan `NEXT_PUBLIC_ADSENSE_SLOT_*` masih kosong, `GoogleAdSlot.tsx` dan `AdBottomAnchor.tsx` tetap menampilkan kotak placeholder *"Slot Google AdSense"* ke pengunjung.
- **Perubahan Sesudah:**
  1. Menambahkan early return `null` di `GoogleAdSlot.tsx` saat `client` atau `slot` kosong, serta di `AdBottomAnchor.tsx` saat `NEXT_PUBLIC_ADSENSE_CLIENT_ID` atau `NEXT_PUBLIC_ADSENSE_SLOT_ANCHOR` kosong.
  2. Script Google AdSense Auto Ads di `layout.tsx` dan `public/ads.txt` tetap aktif tanpa perubahan.
- **Masalah yang Ditemukan:** `npx tsc --noEmit` lulus; `npm run build` di sandbox tetap terkendala jaringan untuk Google Fonts (`ENOTFOUND fonts.googleapis.com`).
- **Penyelesaian:** Memverifikasi TypeScript dengan `npx tsc --noEmit` dan melakukan commit sesuai workflow.
- **File Terdampak:** `src/components/ads/GoogleAdSlot.tsx`, `src/components/ads/AdBottomAnchor.tsx`, `UPDATE.md`, `laporan.md`

### [2026-11-24 07:56] - [Frontend] - Implementasi Lazy Loading Selektif untuk Optimasi Performa
- **Kondisi Sebelum:**
  1. Lazy loading baru diterapkan pada `<img loading="lazy">` di `GameCard.tsx`; komponen iklan di luar viewport awal masih di-bundle secara eager.
  2. `<iframe>` di `GameFrame.tsx` belum memiliki `loading="lazy"`, gambar hero belum memakai `fetchPriority="high"`, dan `GameCard.tsx` masih memuat `.png` lebih dulu sebelum `.webp`.
- **Perubahan Sesudah:**
  1. Menerapkan `next/dynamic` pada `AdBottomAnchor`, `AdSkyscraper`, `AdCompanion`, `AdNativeTile`, dan `GoogleAdSlot` tanpa mengubah struktur slot iklan.
  2. Menambahkan `loading="lazy"` pada `<iframe>` di `GameFrame.tsx`, `fetchPriority="high"` + `decoding="async"` pada gambar hero di `GameHero.tsx`, serta memprioritaskan format `.webp` di `GameCard.tsx`.
- **Masalah yang Ditemukan:** `npx tsc --noEmit` lulus tanpa error; `npm run build` di lingkungan sandbox tanpa internet gagal saat mengunduh Google Fonts (`ENOTFOUND fonts.googleapis.com`).
- **Penyelesaian:** Memverifikasi tipe TypeScript dengan `npx tsc --noEmit` dan menyertakan catatan agar `npm run build` dijalankan di lingkungan dengan akses jaringan untuk menghasilkan `out/`.
- **File Terdampak:** `src/components/layout/ClientLayout.tsx`, `src/components/layout/LayoutWrapper.tsx`, `src/app/page.tsx`, `src/components/game/PlayPageView.tsx`, `src/components/game/CategoryView.tsx`, `src/components/game/GameGrid.tsx`, `src/components/game/GameFrame.tsx`, `src/components/game/GameHero.tsx`, `src/components/game/GameCard.tsx`, `UPDATE.md`, `laporan.md`

### [2026-11-24 07:45] - [Games & Frontend] - Sinkronisasi Bahasa (ID/EN) pada 13 Game HTML5 & Pembersihan Badge Genre di Preview Gambar
- **Kondisi Sebelum:**
  1. Tombol pergantian bahasa (ID/EN) di Navbar hanya mengubah tampilan antarmuka portal Next.js, sedangkan 13 game HTML5 di dalam `<iframe>` tetap berbahasa Indonesia.
  2. Gambar preview (`preview.png` / `.webp`) hasil generator masih memiliki badge genre bawaan (`ARKADE`, `STRATEGI`, `PETUALANGAN`, dll.) di pojok kiri atas sehingga menumpuk dengan badge genre dinamis di kartu beranda.
- **Perubahan Sesudah:**
  1. Menambahkan sinkronisasi `postMessage` (`{ type: "LANG_CHANGE", lang }`) di `src/components/game/GameFrame.tsx` saat bahasa berubah maupun saat `iframe` selesai dimuat (`onLoad`).
  2. Menambahkan dukungan dwibahasa ID/EN (`localStorage` `teknogame-lang`, listener `message` dan `storage`, kamus `I18N`, serta fungsi `applyLanguage`) di seluruh 13 game (`becak-drift`, `candi-stacker`, `circuit-flow`, `cyber-bird`, `kapal-feri`, `kopi-klotok`, `layangan-sanur`, `lembah-bromo`, `nusantara-runner`, `packing-master`, `pasar-terapung`, `tekno-memory`, dan `werewolf` beserta skrip modularnya).
  3. Menghapus badge kategori bawaan dari `scripts/generate-all-previews.js` dan meng-generate ulang seluruh preview gambar game agar tampil bersih, sambil tetap mempertahankan badge genre dinamis ID/EN di `src/components/game/GameCard.tsx`.
- **Masalah yang Ditemukan:** Validasi `npx tsc --noEmit` dan sintaks JS seluruh 13 game lulus; `npm run build` di sandbox gagal hanya karena keterbatasan jaringan (`ENOTFOUND fonts.googleapis.com` untuk Google Fonts).
- **File Terdampak:** `src/components/game/GameFrame.tsx`, `src/components/game/GameCard.tsx`, `scripts/generate-all-previews.js`, `public/games/*`, `public/*/preview.png`, `public/images/games/*`, `game-log.md`, `laporan.md`

### [2026-11-23 23:52] - [Frontend] - Multi-language (ID/EN), Perbaikan Kontras & Responsivitas UI, serta Posisi Tombol Tutup Iklan
- **Kondisi Sebelum:**
1. Antarmuka portal belum memiliki dukungan peralihan Bahasa Indonesia dan Bahasa Inggris.
2. Sejumlah teks masih sulit terlihat pada mode terang maupun gelap, dan warna ikon pada menu hamburger mobile serta ikon kartu belum selaras.
3. Warna notifikasi perolehan skor/poin saat kondisi menang atau kalah permainan kurang kontras sehingga sulit dibaca.
4. Posisi tombol tutup (X) pada banner Google AdSense belum berada di sisi kanan di dalam area banner iklan.
- **Perubahan Sesudah:**
1. Menambahkan dukungan dwibahasa Bahasa Indonesia (ID) dan Bahasa Inggris (EN) di antarmuka portal.
2. Memperbaiki kontras visualisasi pada sebagian teks yang kurang terlihat di mode terang maupun gelap, menyesuaikan warna ikon saat menu hamburger terbuka di layar ponsel serta pada ikon kartu.
3. Menyesuaikan warna notifikasi skor/poin ketika menang atau kalah permainan agar lebih jelas dan mudah terlihat.
4. Memindahkan posisi tombol X pada banner Google AdSense ke sisi kanan di dalam banner iklan.
- **Masalah yang Ditemukan:** Tidak ada masalah fungsional yang dilaporkan; pembaruan berfokus pada lokalisasi bahasa, keterbacaan visual, dan tata letak UI.
- **File Terdampak:** 'src/app/globals.css', 'src/components/layout/Navbar.tsx', 'src/components/game/GameCard.tsx', 'src/components/ads/AdBottomAnchor.tsx'

### [2026-11-21 14:17] - [Frontend] - Penyempurnaan Keterbacaan & Responsivitas UI
- **Kondisi Sebelum:**
  1. Sejumlah teks dan tombol kurang kontras pada mode terang maupun gelap.
  2. Padding beberapa bagian masih terasa lebar pada layar ponsel, dan warna latar Tentang Portal berbeda dari kartu peringkat Papan Skor Saya.
- **Perubahan Sesudah:**
  1. Meningkatkan kontras teks dan tombol layanan mitra agar lebih mudah dibaca pada kedua mode.
  2. Mempersempit padding mobile pada beberapa area tanpa mengubah ukuran desktop.
  3. Menyesuaikan tampilan ikon skor agar lebih mudah terlihat, tanpa mengubah warna ikon kategorinya.
  4. Menyamakan latar Tentang Portal dengan kartu peringkat Papan Skor Saya (`#292a31`).
- **Masalah yang Ditemukan:** Tidak ada masalah fungsional yang dilaporkan; perubahan berfokus pada tampilan.
- **File Terdampak:** `src/app/globals.css`, `src/app/page.tsx`, `src/components/ads/AdBottomAnchor.tsx`, `src/components/game/GameCard.tsx`, `src/components/game/GameFrame.tsx`, `src/components/game/GameGrid.tsx`, `src/components/game/GameHero.tsx`, `src/components/layout/Footer.tsx`, `src/components/layout/LayoutWrapper.tsx`, `src/components/layout/Navbar.tsx`

### [2026-11-21 11:00] - [Frontend & CMS] - Implementasi CMS Indexing & Ranking Game (/manage-games)
- **Kondisi Sebelum:**
  1. Urutan game di Beranda bersifat statis berdasarkan susunan hardcode di `INITIAL_GAMES`.
  2. Untuk mengganti game yang tampil sebagai Hero Pilihan Utama (Top 1) atau mengatur urutan katalog, admin harus mengedit file kode dan melakukan build ulang/deploy.
- **Perubahan Sesudah:**
  1. Dibuat rute CMS khusus di `/manage-games` dengan perlindungan kata sandi rahasia yang terhubung langsung ke tabel `cms_settings` di Supabase.
  2. Dilengkapi antarmuka Drag-and-Drop native, tombol panah naik/turun, shortcut "Jadikan Top 1", tombol reset default, serta tombol "Terapkan Urutan" untuk menyimpan urutan kurasi admin ke Supabase.
  3. Beranda (`src/app/page.tsx`) langsung terhubung dengan data urutan CMS: game pada urutan #1 otomatis menjadi Kartu Utama di Hero Banner, game #2 menjadi kartu pendamping Hero, dan katalog game di bawahnya tersusun rapi sesuai urutan kurasi admin.
  4. Tersedia fitur ganti kata sandi admin secara mandiri langsung ke database Supabase.
- **Masalah yang Ditemukan:** Tidak ada. Zero-Emoji policy terjaga 100%.
- **File Terdampak:** `src/app/manage-games/page.tsx`, `src/lib/cms-supabase.ts`, `src/app/page.tsx`, `game-log.md`, `UPDATE.md`, `laporan.md`

### [2026-11-20 20:00] - [Games] - Hotfix Tembakan Pemburu & Penanganan Tombol Lewati Diskusi Online
- **Kondisi Sebelum:**
  1. Saat fajar menyingsing dengan hasil malam damai, muncul teks anomali `PEMBURU () GUGUR!` dengan nama kosong dan tombol `Lepaskan Tembakan Terakhir` tampil ke semua pemain. Hal ini terjadi karena class `.hidden` di `styles.css` hanya mencakup selector `.screen.hidden`, sehingga elemen panel pemburu tidak disembunyikan.
  2. Tombol `Lepaskan Tembakan Terakhir` muncul di seluruh layar pemain, bukan eksklusif untuk Hunter yang gugur.
  3. Tombol `Lewati Diskusi` tidak merespons atau tidak bisa dipencet pada mode online karena belum memiliki event handler di `online-supabase.js`, serta timer diskusi 2 menit tidak berjalan mundur.
- **Perubahan Sesudah:**
  1. Menambahkan rule CSS global `.hidden { display: none !important; }` serta inline style protektif pada `#dayHunterRevengePanel` sehingga seluruh elemen tersembunyi tidak akan pernah bocor lagi.
  2. Mengisolasi panel dan tombol `Lepaskan Tembakan Terakhir` secara ketat: hanya pemain yang berstatus Hunter dan terbunuh semalam yang melihat panel aksi tersebut di peralatannya. Pemain lain melihat teks menunggu.
  3. Memasang event listener klik pada tombol `Lewati Diskusi` (`btnSkipDiscussion`) dan `Mulai Sesi Voting` (`btnProceedToVoting`) di mode online: Host dapat langsung mempercepat alur ke voting eksekusi desa.
  4. Menjalankan sinkronisasi countdown timer diskusi 120 detik (`#discussionTimerDigits`) dengan auto-transition ke voting jika waktu habis.
- **Masalah yang Ditemukan:** Tidak ada. Zero-emoji policy terjaga 100%.
- **File Terdampak:** `public/games/werewolf/styles.css`, `public/games/werewolf/index.html`, `public/games/werewolf/online-supabase.js`, `public/games/werewolf/offline-engine.js`, `game-log.md`, `UPDATE.md`, `laporan.md`

### [2026-11-20 19:50] - [Games] - Perbaikan Bug Seer Single-Lock, Timer 30 Detik Malam, dan Sinkronisasi Role Lobi Realtime
- **Kondisi Sebelum:**
  1. Seer bisa mengklik dan mengintip identitas seluruh pemain lain berkali-kali dalam 1 malam sebelum menekan tombol kunci aksi.
  2. Giliran aksi malam tidak memiliki batas waktu (bisa idle tanpa batas), dan layar pemain lain saat menunggu tidak menampilkan peran apa yang sedang memilih aksi.
  3. Saat Room Master menambah atau mengurangi jumlah role di lobi, pemain tamu (guest) tidak melihat pembaruan angka role tersebut secara real-time.
- **Perubahan Sesudah:**
  1. Membatasi klik Seer menjadi tepat 1 kali per malam: begitu 1 pemain dipilih, seluruh kartu target lainnya langsung dinonaktifkan (`disabled` dengan `pointer-events: none` dan pelepasan event click) sehingga Seer hanya bisa melihat 1 orang per malam.
  2. Menambahkan timer pembatasan waktu 30 detik untuk setiap giliran peran malam (Bodyguard, Werewolf, Seer) dengan mekanisme auto-submit target jika waktu habis.
  3. Memperbarui layar tunggu pemain lain di malam hari dengan menampilkan nama dan ikon peran yang sedang aktif beraksi serta hitung mundur sisa waktu gilirannya.
  4. Menerapkan sistem dual-sync (Realtime websocket + polling sinkronisasi 1.2 detik) dan me-render daftar peran dinamis di layar tamu lobi, sehingga setiap perubahan tombol +/- oleh Room Master langsung tercermin seketika di layar pemain lain.
- **Masalah yang Ditemukan:** Tidak ada. Zero-emoji policy tetap dipatuhi 100%.
- **File Terdampak:** `public/games/werewolf/online-supabase.js`, `public/games/werewolf/offline-engine.js`, `public/games/werewolf/index.html`, `public/games/werewolf/styles.css`, `game-log.md`, `UPDATE.md`, `laporan.md`, `out/*`

### [2026-11-20 18:45] - [Games] - Integrasi Fitur Werewolf Online Multiplayer Supabase (Room 6 Digit) & Arsitektur Modular
- **Kondisi Sebelum:** Game Werewolf hanya dapat dimainkan secara offline di 1 HP (*Pass-and-Play*) dengan kode monolitik di dalam satu file `index.html`. Belum ada mode online mabar antar-perangkat, belum ada koneksi ke Supabase Realtime, dan belum ada skema database room temporary.
- **Perubahan Sesudah:**
  1. Menambahkan **Mode Online Multiplayer** berbasis Supabase Realtime:
     - Sistem Lobi dengan **Room Kode 6 Digit Temporary** (`werewolf_rooms`).
     - Alur Host: Input nama, generate kode 6 digit acak & unik, lobi sinkronisasi daftar pemain (5-15 pemain), badge Host, pengaturan peran seimbang otomatis (*Auto-Balance*) atau kustom, dan tombol Mulai Permainan.
     - Alur Pemain: Bergabung dengan memasukkan 6 digit kode room dan nama pemain.
     - Pemilihan Kartu Realtime: Grid kartu tertutup tampil serentak di HP masing-masing pemain, sistem **Single Pick Lock** (1 kartu hanya bisa diambil 1 pemain untuk mencegah race condition), dan tombol **Pilih Acak (Random)**.
     - Siklus Malam Realtime: Tampilan malam serentak, layar tunggu bagi peran tidur, batasan target tunggal (*Single-Target Rule*) untuk Bodyguard (anti proteksi orang sama 2 malam berturut-turut), Werewolf (melihat rekan sesama serigala dan memilih 1 mangsa), dan Seer (terawang instan). Dummy delay otomatis jika role telah gugur.
     - Siklus Siang & Voting Realtime: Pengumuman fajar, trigger tembakan pembalasan Pemburu (Hunter), serta sistem voting rahasia 1 suara per pemain.
     - Pembersihan Otomatis (*Auto-Cleanup*): Room otomatis di-DELETE saat Game Over (`status: finished`) dan garbage collection room kedaluwarsa (> 2 jam) saat pembuatan room baru.
  2. Mempertahankan **Mode Offline Pass-and-Play 1 HP** secara penuh di menu utama.
  3. Memisahkan arsitektur game menjadi **Modular Multi-File**:
     - `index.html`: Entry point tampilan game.
     - `styles.css`: Tema visual Dark Gothic Bloody Color, responsif mobile (360x800) dan desktop.
     - `config.js`: Manajemen konfigurasi Supabase (URL & Anon Key) aman.
     - `svg-icons.js`: Koleksi ikon vektor SVG kustom (100% Zero-Emoji).
     - `audio.js`: Synthesizer Web Audio API murni.
     - `offline-engine.js`: Logika permainan offline Pass-and-Play.
     - `online-supabase.js`: Mesin Realtime multiplayer Supabase.
     - `app.js`: Koordinator navigasi layar, modal konfigurasi, dan UI controller.
  4. Menyediakan skema migrasi SQL `supabase-werewolf-schema.sql` (tabel `werewolf_rooms`, index performa, konfigurasi RLS anonim, dan publikasi Realtime).
  5. Memperbarui `.env.example` dan `.env.local` dengan variabel `NEXT_PUBLIC_SUPABASE_URL` dan `NEXT_PUBLIC_SUPABASE_ANON_KEY`.
- **Masalah yang Ditemukan:** Tidak ada. Zero-emoji policy terjaga 100%.
- **File Terdampak:** `public/games/werewolf/*`, `supabase-werewolf-schema.sql`, `.env.example`, `.env.local`, `game-log.md`, `UPDATE.md`, `laporan.md`

### [2026-11-20 18:02] - [Frontend & Dokumentasi] - Preferensi Tema, Papan Skor, dan Kartu Hero (Merged from main)
- **Ringkasan:** Portal Tekno Game diperbarui dengan preferensi tema terang/gelap yang tersimpan dan sinkron antar-tab. Mode gelap menggunakan latar `#17181c`; tombol tema berupa ikon bulat di sisi tautan Teknotama.
- **Papan Skor:** Beranda menampilkan lima skor tertinggi. Peringkat pertama mendapat kartu utama di kiri, sementara peringkat 2–5 ditumpuk di kanan dengan skor, poin, tombol mainkan ulang, dan artwork game atau fallback SVG.
- **Kartu Hero:** Kartu pilihan kedua dapat diklik untuk naik ke lapisan atas. Hanya kartu teratas yang membuka game; kartu belakang harus dinaikkan terlebih dahulu. Efek hover kartu aktif konsisten, dan kartu kedua kini opak dengan gradasi ungu-violet.
- **Dokumentasi:** [Design.md](Design.md) ditulis ulang agar mencatat tampilan yang benar-benar diterapkan, dan riwayat pembaruan dicatat di [UPDATE.md](UPDATE.md).
- **Validasi:** ESLint dan `npx tsc --noEmit` berhasil untuk komponen hero.

### [2026-11-20 12:55] - [Games] - Penambahan Teks SEO Faktual Halaman Game & Peningkatan Rich Snippet
- **Kondisi Sebelum:** Halaman game (`/play/[slug]`) hanya memiliki deskripsi singkat 1–2 kalimat, skema metadata belum menyertakan rating bintang ulasan u/ SERP Google, dan belum ada FAQ serta spesifikasi teknis untuk mengoptimalkan kata kunci organik.
- **Perubahan Sesudah:**
  1. Menambahkan blok teks terstruktur yang sederhana, lugas, dan non-imajinatif di bawah layar permainan:
     - Fitur Utama Permainan (akses langsung tanpa unduhan, penyimpanan skor otomatis lokal, Web Audio API hemat kuota, dukungan lintas perangkat).
     - Tips Singkat Bermain (timing/ritme, layar penuh, kontrol audio).
     - Tabel Spesifikasi & Detail Teknis (kategori, pengembang, lisensi gratis, platform HTML5, kompatibilitas, ukuran unduh 0 MB).
     - Bagian FAQ (Pertanyaan yang Sering Diajukan) dengan format tanya-jawab faktual.
  2. Meningkatkan Technical SEO & Structured Data (JSON-LD):
     - Menambahkan skema `FAQPage` ke metadata agar pertanyaan & jawaban muncul di cuplikan kaya Google SERP.
     - Memperbarui skema `VideoGame` dengan `aggregateRating` (bintang ulasan) dan `offers: { price: 0 }`.
     - Memperbarui Open Graph & Twitter Card menggunakan thumbnail `preview.png` spesifik tiap game.
  3. Menjalankan `npm run build` dan memverifikasi tidak ada error hidrasi maupun error kompilasi.
- **Masalah yang Ditemukan:** Tidak ada. Teks tetap rapi, zero-emoji, dan responsif di mobile & desktop.
- **File Terdampak:** `src/app/play/[slug]/page.tsx`, `UPDATE.md`, `laporan.md`, `out/*`

### [2026-11-20 11:40] - [Games] - Remake Game Werewolf: Setup 5-15 Pemain, Pemilihan Kartu Interaktif, Siklus Malam & Siang Lengkap
- **Kondisi Sebelum:** Game `werewolf` sebelumnya belum memiliki sistem input dinamis 5-15 pemain, belum ada interaksi pemilihan kartu tertutup (card pick), peran Hunter belum terintegrasi, belum ada perlindungan Seer/Bodyguard dengan aturan anti-spam beruntun, serta transisi giliran belum menggunakan Privacy Screen ("Oper HP").
- **Perubahan Sesudah:**
  1. Merombak total `public/games/werewolf/index.html` menjadi single-file responsif modern berbasis panduan spesifik pengguna:
     - Input dinamis 5 hingga 15 pemain dengan penyimpanan nama di `localStorage` (`teknogames_werewolf_players`).
     - Komposisi peran seimbang otomatis (*Auto-Balance*) dan kustomisasi manual: Werewolf, Villager, Seer, Bodyguard, Hunter.
     - Interaksi pemilihan kartu (*Interactive Card Pick*) dengan animasi 3D flip card, pengungkapan peran rahasia, serta Privacy Screen transisi per giliran.
     - Siklus malam terurut: Bodyguard (proteksi malam dengan validasi anti orang yang sama 2 malam berturut-turut), Werewolf (daftar sesama rekan & target mangsa), Seer (terawang instan: Werewolf atau Warga).
     - Pengumuman fajar & skill tembakan pembalasan Hunter saat tereliminasi.
     - Timer diskusi siang interaktif + sesi voting eksekusi gantung desa.
     - Kondisi kemenangan terverifikasi otomatis (Warga menang jika Werewolf musnah, Werewolf menang jika Werewolf >= Non-Werewolf).
     - Web Audio API synthesizer kustom (lonceng, lolongan serigala, mata seer, tembakan pemburu, palu sidang).
     - Zero-emoji policy 100% menggunakan SVG inline kustom untuk seluruh peran, fajar/malam, dan tombol.
  2. Pengujian dilakukan via browser instance terisolasi Chrome DevTools port 9222 oleh subagent QA (0 console error, interaksi kartu, privacy screen, dan tab ditutup kembali dengan rapi).
  3. Dokumen `game-log.md`, `UPDATE.md`, dan `laporan.md` diperbarui.
- **Masalah yang Ditemukan:** Tidak ada. Seluruh alur berjalan stabil dan lancar.
- **File Terdampak:** `public/games/werewolf/index.html`, `game-log.md`, `UPDATE.md`, `laporan.md`, `out/*`

### [2026-11-20 11:30] - [Games] - Upgrade Jalur PCB Circuit Flow & Logika Bebas Bug (Pou Connect & Backtracking)
- **Kondisi Sebelum:** Garis jalur `circuit-flow` sebelumnya berupa pipa polos biasa, beberapa level sulit/tidak solvable (unsolvable), dan jalur tidak otomatis terpotong saat saling bertabrakan sehingga pemain mudah stuck.
- **Perubahan Sesudah:**
  1. Merombak visual jalur menjadi jejak tembaga PCB autentik (*PCB copper trace* berlapis dengan garis inti neon dan pulsa arus elektron animasi).
  2. Mengimplementasikan algoritma interaksi jalur bebas bug: *smooth backtracking*, pemotongan otomatis jalur tabrakan (*path overwrite resolution*), pencegahan menembus terminal warna lain, dan kalkulasi cakupan papan (*grid coverage*).
  3. Memvalidasi seluruh 9 level menggunakan solver algoritma backtracking sehingga 100% solvable tanpa kebuntuan.
  4. Pengujian langsung dilakukan pada Chrome DevTools remote debugging terisolasi (0 error).
  5. Menjalankan `npm run build` dan mencatat histori pada `game-log.md` serta `UPDATE.md`.
- **Masalah yang Ditemukan:** Tidak ada.
- **File Terdampak:** `public/games/circuit-flow/index.html`, `game-log.md`, `UPDATE.md`, `laporan.md`, `out/*`


### [2026-11-20 11:20] - [Games] - Remake Game Batch 4 (Lembah Bromo, Pasar Terapung, Kamus Kelana, Werewolf) & Pengujian Browser Terisolasi
- **Kondisi Sebelum:** 4 game Batch 4 (`lembah-bromo`, `pasar-terapung`, `kamus-kelana`, `werewolf`) masih menggunakan total lebih dari 70 karakter emoji, belum memiliki Web Audio API synthesizer dengan tombol audio toggle yang seragam, belum memiliki kunci `localStorage` terstandarisasi (`teknogames_<slug>_highscore`), dan belum mengirimkan event `postMessage` saat Game Over.
- **Perubahan Sesudah:**
  1. `lembah-bromo/index.html`: Di-remake dengan fisika slope momentum hang glider (Tiny Wings style), visual fajar kaldera Bromo, pengumpulan kristal embun belerang di udara, badai kabut pasir kawah pengejar dari belakang, Web Audio API synthesizer, High Score `localStorage`, dan `postMessage`.
  2. `pasar-terapung/index.html`: Di-remake dengan arcade river boat fruit catch di Sungai Martapura Banjarmasin, kemudi perahu jukung tradisional (panah kiri/kanan, A/D, touch paddle), buah lokal segar (Pisang, Durian, Rambutan, Belimbing), rintangan kayu hanyut & batu sungai tajam, 3 nyawa hati SVG zero-emoji, kombo multiplier bertingkat, Web Audio API synthesizer, High Score `localStorage`, dan `postMessage`.
  3. `kamus-kelana/index.html`: Di-remake dengan teka-teki kata kompas jelajah 5 destinasi nusantara (Bali, Bromo, Toba, Komodo, Raja Ampat), roda kompas huruf drag neon cyan interaktif, kotak TTS mulus, tombol acak & petunjuk bantuan, Web Audio API synthesizer tone nada bertingkat, High Score `localStorage`, dan `postMessage`.
  4. `werewolf/index.html`: Di-remake dengan game companion deduksi sosial dua mode (Mode Investigasi Solo AI Logic Detective dan Mode Pass & Play 4-6 pemain Pesta Desa dengan voting siang), Web Audio API synthesizer (lonceng tengah malam, lolongan srigala, ketukan palu sidang), High Score `localStorage`, dan `postMessage`.
  5. Pengujian langsung dilakukan via Chrome DevTools remote debugging dengan penutupan tab otomatis; seluruh game lulus verifikasi dengan 0 runtime error di console.
  6. Static export `npm run build` sukses 100% dan histori dicatat di `game-log.md` serta `UPDATE.md`.
- **Masalah yang Ditemukan:** Tidak ada. Seluruh poin checklist kualitas di Bagian 7 dan Bagian 8 `game-guide.md` telah terpenuhi dan terverifikasi.
- **File Terdampak:** `public/games/lembah-bromo/index.html`, `public/games/pasar-terapung/index.html`, `public/games/kamus-kelana/index.html`, `public/games/werewolf/index.html`, `out/*`, `game-log.md`, `UPDATE.md`, `laporan.md`

### [2026-11-20 11:10] - [Games] - Remake Game Batch 3 (Candi Stacker, Batik Flow, Layangan Sanur, Kopi Klotok) & Pengujian Browser Terisolasi
- **Kondisi Sebelum:** 4 game Batch 3 masih menggunakan karakter emoji, belum memiliki Web Audio API synthesizer dengan tombol audio mute, belum memiliki kunci `localStorage` terstandarisasi, dan belum mengirimkan event `postMessage` saat Game Over.
- **Perubahan Sesudah:**
  1. `candi-stacker/index.html`: Di-remake dengan fisika susun batu andesit bertingkat, pemotongan balok berlebih, bonus kombo tumpukan sempurna, sound synthesis, High Score `localStorage`, dan `postMessage`.
  2. `batik-flow/index.html`: Di-remake dengan 16 ubin jalur lilin malam canting ke mahkota batik (3 motif nusantara), validasi aliran BFS, sound synthesis, High Score `localStorage`, dan `postMessage`.
  3. `layangan-sanur/index.html`: Di-remake dengan adu layangan bebean Bali, kontrol tensi benang (tarik dive & ulur slack), pemotongan benang musuh, sound synthesis, High Score `localStorage`, dan `postMessage`.
  4. `kopi-klotok/index.html`: Di-remake dengan 3-lane rhythm game seduhan kopi klotok, feedback ketukan presisi (Perfect, Good, Miss), 3 nyawa, sound synthesis, High Score `localStorage`, dan `postMessage`.
  5. Pengujian langsung dilakukan via Chrome DevTools remote debugging dengan penutupan tab otomatis; seluruh game lulus verifikasi dengan 0 runtime error di console.
  6. Static export `npm run build` sukses 100% dan histori dicatat di `game-log.md` serta `UPDATE.md`.
- **Masalah yang Ditemukan:** Tidak ada. Seluruh poin checklist kualitas di Bagian 7 dan Bagian 8 `game-guide.md` telah terpenuhi dan terverifikasi.
- **File Terdampak:** `public/games/candi-stacker/index.html`, `public/games/batik-flow/index.html`, `public/games/layangan-sanur/index.html`, `public/games/kopi-klotok/index.html`, `out/*`, `game-log.md`, `UPDATE.md`, `laporan.md`

### [2026-11-20 10:55] - [Games] - Remake Game Batch 2 (Nusantara Runner, Kapal Feri, Packing Master, Becak Drift) & Quality Testing
- **Kondisi Sebelum:** 4 game Batch 2 (`nusantara-runner`, `kapal-feri`, `packing-master`, `becak-drift`) masih memuat banyak karakter emoji (melanggar zero-emoji policy), belum memiliki Web Audio API synthesizer dengan tombol mute, belum memiliki kunci `localStorage` konsisten (`teknogames_<slug>_highscore`), dan belum mengirimkan event `postMessage` saat Game Over.
- **Perubahan Sesudah:**
  1. `nusantara-runner/index.html`: Di-remake menggunakan Canvas 2D murni, 3 transisi biome visual dinamis, mekanik lompat & meluncur merunduk (keyboard & touch), koin tiket kapal, sound synthesis, High Score `localStorage`, dan `postMessage`.
  2. `kapal-feri/index.html`: Di-remake dengan navigasi selat top-down inersia air realistis, progress bar pelayaran Merak-Bakauheni, pelampung penyelamatan, sound synthesis klakson feri, High Score `localStorage`, dan `postMessage`.
  3. `packing-master/index.html`: Di-remake dengan 4 level petak grid koper (3x4 s.d 5x5), rotasi item 90°, 7 item traveling berbasis vektor SVG bersih zero-emoji, sound synthesis, High Score `localStorage`, dan `postMessage`.
  4. `becak-drift/index.html`: Di-remake dengan drifting aspal Malioboro, rintangan andong, pengganda drift multiplier (x2-x4), item teh poci, sound synthesis bel becak, High Score `localStorage`, dan `postMessage`.
  5. Seluruh game diuji secara otomatis melalui script quality testing: lolos verifikasi sintaks JS, zero-emoji, dual-input, dan HTTP status 200 OK di semua rute lokal.
  6. Static export `npm run build` sukses 100% dan histori dicatat di `game-log.md` serta `UPDATE.md`.
- **Masalah yang Ditemukan:** Tidak ada. Seluruh poin checklist kualitas di Bagian 7 `game-guide.md` telah terpenuhi dan diverifikasi.
- **File Terdampak:** `public/games/nusantara-runner/index.html`, `public/games/kapal-feri/index.html`, `public/games/packing-master/index.html`, `public/games/becak-drift/index.html`, `out/*`, `game-log.md`, `UPDATE.md`, `laporan.md`

### [2026-11-19 23:55] - [Frontend] - Perbaikan Broken Image Preview & Generasi Cover 600x400 Seluruh 15 Permainan
- **Kondisi Sebelum:** Gambar cover permainan di halaman utama `/games` tampak broken/rusak karena data `thumbnailUrl` di `games-data.ts` mengarah ke folder `/images/games/...webp` yang tidak ada fisiknya, 12 game belum memiliki file `preview.png`, dan kartu Hero bagian atas hanya menampilkan kotak inisial huruf teks murni ("NR").
- **Perubahan Sesudah:**
  1. Menghasilkan gambar `preview.png` (600x400px, aspect ratio 3:2, ukuran < 50 KB, clean modern SVG zero-emoji) untuk SELURUH 15 permainan via `scripts/generate-all-previews.js`.
  2. Mendistribusikan gambar ke folder `public/games/<slug>/preview.png`, `public/<slug>/preview.png`, `public/images/games/<slug>.webp`, dan `public/games/images/games/<slug>.webp` untuk menjamin semua variasi request HTTP 200 OK.
  3. Memperbarui `thumbnailUrl` seluruh game di `src/lib/games-data.ts` menjadi `/games/<slug>/preview.png` sesuai panduan `AGENTS.md`.
  4. Menerapkan mekanisme pemulihan URL berantai (chain fallback) pada `GameCard.tsx` agar browser tidak menampilkan ikon broken image.
  5. Memperbarui kartu Pilihan Utama pada Hero Banner di `GameHero.tsx` sehingga menampilkan cover visual preview game dinamis dengan gradasi gelap estetik, bukan lagi inisial huruf polos.
  6. Melakukan static build `npm run build` sehingga seluruh aset dan halaman di folder `out/` tersinkronisasi 100%.
- **Masalah yang Ditemukan:** Next.js static build dengan konfigurasi `basePath: "/games"` memerlukan ketersediaan aset di rute bersarang maupun rute root subfolder agar tidak 404 pada server Apache.
- **Penyelesaian:** Distribusi multi-path dan chain fallback di sisi klien memastikan gambar selalu berhasil dimuat dari path manapun.
- **File Terdampak:** `scripts/generate-all-previews.js`, `public/*`, `out/*`, `src/lib/games-data.ts`, `src/components/game/GameCard.tsx`, `src/components/game/GameHero.tsx`, `UPDATE.md`, `laporan.md`

### [2026-11-19 23:38] - [Frontend] - Remake Batch 1 Game (Cyber Bird, Tekno Memory, Circuit Flow) & Integrasi Preview Card
- **Kondisi Sebelum:** `cyber-bird` dan `tekno-memory` belum memiliki fitur High Score `localStorage`, tombol mute audio, dan `tekno-memory` masih menggunakan emoji; belum ada `preview.png`; `circuit-flow` belum dibuat; kartu katalog `GameCard.tsx` masih menampilkan inisial huruf, belum menampilkan cover gambar.
- **Perubahan Sesudah:**
  1. Melakukan remake `cyber-bird/index.html` dengan akselerasi bertahap, zero-emoji, audio toggle, dan High Score `localStorage`.
  2. Melakukan remake `tekno-memory/index.html` dengan 12 ikon SVG teknologi (zero-emoji), timer, level scaling (2x2 s.d 4x4), dan High Score `localStorage`.
  3. Membuat game baru `circuit-flow/index.html` (9 level connect puzzle tanpa emoji) dan mendaftarkannya ke `games-data.ts`.
  4. Menghasilkan gambar `preview.png` resolusi 600x400 untuk ketiga game tersebut.
  5. Memperbarui `GameCard.tsx` untuk menampilkan gambar `preview.png` penuh (`object-fit: cover`).
  6. Memperbarui `game-log.md` di bagian paling atas.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Seluruh checklist kualitas di `game-guide.md` telah dipenuhi dan lolos kompilasi.
- **File Terdampak:** `public/games/cyber-bird/*`, `public/games/tekno-memory/*`, `public/games/circuit-flow/*`, `src/components/game/GameCard.tsx`, `src/lib/games-data.ts`, `game-log.md`, `UPDATE.md`, `laporan.md`


### [2026-11-19 22:52] - [Fullstack] - Integrasi Resmi Google AdSense, Skrip Loader Head, dan File ads.txt
- **Kondisi Sebelum:** Komponen iklan Google AdSense hanya beroperasi dengan placeholder lokal dan mock client ID tanpa skrip loader resmi di header serta belum memiliki file verifikasi `ads.txt`.
- **Perubahan Sesudah:** 
  1. Menambahkan skrip resmi loader Google AdSense dengan publisher client ID `ca-pub-3146007647541379` ke dalam tag `<head>` di `src/app/layout.tsx`.
  2. Membuat file verifikasi `public/ads.txt` dengan isi: `google.com, pub-3146007647541379, DIRECT, f08c47fec0942fa0`.
  3. Memperbarui variabel lingkungan `.env.local` dan `.env.example` dengan `NEXT_PUBLIC_ADSENSE_CLIENT_ID` dan slot key.
  4. Seluruh placeholder (`GoogleAdSlot.tsx`, `AdSkyscraper.tsx`, `AdBottomAnchor.tsx`) kini siap merender unit iklan otomatis begitu Slot ID diisikan.
- **Masalah yang Ditemukan:** Tidak ada.
- **Penyelesaian:** Build statis `npm run build` berjalan sukses dan `ads.txt` serta skrip header otomatis terdistribusi ke folder `out/`.
- **File Terdampak:** `src/app/layout.tsx`, `public/ads.txt`, `.env.local`, `.env.example`, `UPDATE.md`, `laporan.md`, `out/*`





















