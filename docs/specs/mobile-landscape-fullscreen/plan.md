# Rencana Teknis — Responsivitas Mobile & Landscape Fullscreen

## 1. Arsitektur Portal (`src/`)
1. **Tipe & Metadata Game (`src/types/game.ts`, `src/lib/games-data.ts`):**
   - Tambah `preferredOrientation?: "landscape" | "portrait" | "any"` pada interface `Game`.
   - Tandai 15 game berorientasi `landscape` di `INITIAL_GAMES`: `angkringan-game`, `smash-badminton`, `garuda-penalty`, `kapal-feri`, `layangan-sanur`, `nightmarket-defender`, `cahik`, `mech-protocol-overdrive`, `ashes-of-oakhaven`, `dervish`, `tekno-chess`, `werewolf`, `undercover`, `becak-drift`, `pasar-terapung`.
2. **Lokalisasi (`src/lib/i18n/dictionaries.ts`):**
   - Tambah teks ID & EN di `play`: `landscapeFullscreen`, `exitShort`, `rotateHint`, `dismiss`.
3. **Dual-Layer Fullscreen & Kontrol (`src/components/game/GameFrame.tsx`):**
   - State `isFullscreen` (sinkron dengan CSS overlay `fixed inset-0 z-[9999] w-screen h-[100dvh] bg-black rounded-none border-0`), `preferLandscapeSession`, `isPortrait`, `rotateHintDismissed`.
   - Kunci scroll `document.body.style.overflow = "hidden"` dan kelas `body.game-fullscreen-active` saat fullscreen aktif; bersihkan di `exitFullscreen` dan cleanup `useEffect`.
   - Native Fullscreen API (`requestFullscreen` / `webkitRequestFullscreen`) dalam `try/catch`, dipadukan dengan CSS viewport fallback agar iOS Safari tetap fullscreen 100%.
   - Sinkronisasi `fullscreenchange`, `webkitfullscreenchange`, tombol `Escape`, serta `resize` & `orientationchange` untuk mendeteksi `window.innerHeight > window.innerWidth`.
   - Tombol **Landscape Fullscreen** (ikon `Smartphone` / `RotateCw` + `Maximize2`) di bilah kontrol: memanggil `screen.orientation.lock("landscape")` dalam `try/catch` (dan `screen.orientation.unlock()` saat keluar). Juga dipicu saat tombol Fullscreen standar ditekan di perangkat mobile untuk game `preferredOrientation === "landscape"`.
   - Banner petunjuk rotasi tipis (tanpa emoji, ikon `RotateCw` SVG, tombol tutup `X`) jika `isFullscreen && preferLandscapeSession && isPortrait && !rotateHintDismissed`. Tidak memutar `<iframe>` dengan CSS transform.
   - Floating controls pojok kanan atas saat `isFullscreen` dengan `style={{ top: "max(12px, env(safe-area-inset-top))", right: "max(12px, env(safe-area-inset-right))" }}` berisi tombol **Keluar** (`Minimize2`) dan **Muat Ulang** (`RotateCcw`).
   - Non-fullscreen mobile (`< 768px`): `min-h-[380px] h-[64dvh] max-h-[560px] md:h-[600px] md:max-h-none`, `touch-action: manipulation`, `overscroll-behavior: contain`, bilah kontrol `flex-wrap` dengan tombol minimal `40x40px` (`min-h-10 min-w-10`) dan 0 horizontal overflow di `360px`.
   - Mempertahankan komunikasi `postMessage` (`GAME_OVER`, `LANG_CHANGE`) dan atribut iframe tanpa perubahan.
4. **Halaman Bermain & CSS Global (`src/components/game/PlayPageView.tsx`, `src/app/globals.css`):**
   - Pastikan kontainer dan breadcrumb/sponsor di `PlayPageView.tsx` tidak memicu overflow horizontal pada `360px` (`w-full max-w-[300px]` pada kartu sponsor, `min-w-0` pada kolom grid).
   - Tambahkan helper CSS di `src/app/globals.css` untuk `.game-frame-container` (`touch-action: manipulation; overscroll-behavior: contain;`) dan penguncian scroll saat fullscreen aktif.

## 2. Audit & Penyesuaian Seluruh Game (`public/games/*/index.html`)
Untuk seluruh 25 game di `public/games/*/index.html`:
- Seragamkan tag viewport tunggal menjadi:
  `<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">` (hapus duplikasi `<meta name="viewport" content="height=device-height...">` pada build Pygbag).
- Sisipkan `<style id="tg-mobile-viewport-fix">` yang aman untuk mode landscape pendek (`@media (max-height: 500px)`): memberi `max-height: 100dvh; overflow-y: auto; -webkit-overflow-scrolling: touch;` pada elemen overlay/modal/menu/screen dan `overscroll-behavior: none` pada `html, body` tanpa merusak kanvas atau slot AdSense.
- Sisipkan `<script id="tg-orientation-resize">` ringan yang mendengarkan `orientationchange` dan `visualViewport.resize` untuk memicu `window.dispatchEvent(new Event("resize"))` pada 0ms, 120ms, dan 320ms agar kanvas/DPR semua game (Canvas 2D, DOM, maupun Pygbag WASM) otomatis terhitung ulang saat masuk/keluar Landscape Fullscreen.

## 3. Proteksi & Verifikasi
- Tidak menyentuh `public/ads.txt`, `.env*`, komponen AdSense (`ca-pub-2185327779136938`), maupun GA4 (`G-BB3GKDLTSQ`).
- Uji otomatis menggunakan Chrome headless terisolasi (`--user-data-dir` sementara di `%TEMP%`) pada 4 viewport (`360x800`, `800x360`, `844x390`, `1920x1080`) untuk `/play/angkringan-game`, `/play/smash-badminton`, `/play/tekno-chess`, `/play/tekno-block-blast`, dan `/play/werewolf`.
- Build statis `npm run build` (`next build --webpack`) dan release gate (`UPDATE.md`, `game/UPDATE.md`, `game-log.md`, `laporan.md`, `git commit`).
