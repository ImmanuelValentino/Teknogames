# Rencana Teknis: Perbaikan Mobile UX & Kompatibilitas Safari iOS / In-App Webview

Referensi: `docs/specs/mobile-ux-safari-webview/spec.md`, `constitution.md`, `game-guide.md`.

## 1. Analisis Akar Masalah & Solusi Teknis (Prinsip Ponytail)

### A. `src/components/game/GameFrame.tsx`
- **Masalah:** Tinggi kontainer iframe terkunci `h-[450px]` di mobile (`< 640px`), `h-screen` (`100vh`) terpotong address bar Safari iOS saat fullscreen, dan `requestFullscreen()` pada `<div>` tidak didukung Safari iOS sehingga tombol fullscreen tidak bekerja.
- **Solusi:**
  - Ubah kelas tinggi non-fullscreen menjadi `h-[min(78dvh,660px)] min-h-[540px] sm:h-[580px] md:h-[620px]` agar di viewport `390x844` kontainer memiliki tinggi ~`658px` (cukup lega untuk papan Tetris dan kontrol sentuh, namun tetap menyisakan bilah kontrol & navigasi), sementara desktop tetap `620px`.
  - Tambahkan state `isPseudoFullscreen` sebagai fallback otomatis ketika `requestFullscreen` / `webkitRequestFullscreen` tidak tersedia atau rejected (Safari iOS & Webview): menerapkan `fixed inset-0 z-[100] h-[100dvh] w-screen rounded-none border-0` beserta tombol tutup `Keluar Layar Penuh` mengambang kecil di sudut kanan atas saat mode pseudo-fullscreen aktif dan mengunci `document.body.style.overflow = "hidden"`.
  - Tambahkan `overscroll-contain touch-manipulation` pada kontainer iframe.

### B. `public/games/tetris/index.html`
- **Masalah:**
  1. `.side-col` kanan memuat `<canvas id="nextCanvas" width="76" height="280">` + kotak COMBO/B2B (~410px), sedangkan `.arena` memakai `align-items: center` tanpa `overflow: hidden`. Saat tinggi iframe ~450–538px, `.side-col` meluber ke atas menutupi tombol Audio & Pause dan meluber ke bawah tertimpa tombol `180`, sementara papan menyusut ke `164x324px`.
  2. `#mainOverlay` selalu menampilkan teks `Kontrol Keyboard:` meskipun dibuka di perangkat touch/mobile.
  3. Listener `touchstart`/`touchmove` di `boardCanvas` memakai `{ passive: true }` sehingga swipe ke bawah bisa memicu scroll/pull-to-refresh di Safari iOS & Webview; tombol aksi virtual memakai `onclick` (rentan delay 300ms iOS); `AudioContext` belum di-unlock pada gestur sentuh pertama.
- **Solusi:**
  - Gunakan `height: 100dvh; height: 100%;` + `overscroll-behavior: none; touch-action: none; -webkit-touch-callout: none;` pada `html, body, #app`.
  - Tambahkan `overflow: hidden; min-height: 0;` pada `.arena` dan `max-height: 100%; overflow: hidden;` pada `.side-col`.
  - Pada `@media (max-width: 640px)`:
    - Kompakkan padding `#app` (`6px 6px`), `.side-col` (`width: 60px; gap: 5px;`), `.box-card` (`padding: 4px 3px;`), `.touch-btn` (`height: 38px;`), dan `.touch-controls` (`gap: 4px; padding-top: 2px;`).
    - Di JS (`resizeBoard()` + `drawHoldAndNext()`), sesuaikan ukuran `holdCanvas` dan `nextCanvas` secara dinamis berdasarkan lebar/tinggi arena: di layar mobile/pendek, tampilkan **3 piece NEXT** (`height: 126px`, `width: 52px`, `cs = 10`) dan `holdCanvas` (`width: 52px`, `height: 40px`) sehingga seluruh kolom kiri/kanan tingginya <= tinggi `.arena` (0 overlap dengan `.topbar` maupun `.touch-controls`) dan papan mendapat lebar penuh (`~240x480px` atau `>= 210x420px` di `390x844`).
  - Deteksi perangkat touch/mobile (`isTouchDevice()`) untuk mengganti konten `.controls-hint` di `#mainOverlay` agar menampilkan panduan **Kontrol Sentuh** di mobile/touch dan panduan Keyboard di desktop.
  - Tambahkan `unlockAudio()` pada `touchstart` / `pointerdown` pertama, gunakan `{ passive: false }` + `e.preventDefault()` pada `boardCanvas` `touchstart`/`touchmove` saat `playing`, dan ikat tombol aksi virtual (`tcCW`, `tcCCW`, `tc180`, `tcHold`, `tcHard`) dengan `pointerdown` (tanpa double-fire).

### C. `public/games/tekno-memory/index.html`
- **Masalah:**
  1. `localStorage.getItem` / `setItem` di top-level (baris 365, 416, 424, 532) tanpa `try/catch` melempar `SecurityError` di In-App Webview / Safari strict storage, mematahkan seluruh script sebelum tombol Mulai terikat.
  2. `#hud` berposisi `position: absolute` sementara `#grid-container` memakai `height: 62vh; margin-top: 40px;` -> di layar 390px HUD terlipat 2 baris dan menabrak kartu atas.
  3. Animasi `.card.revealed { transform: rotateY(180deg); }` tanpa `-webkit-transform-style: preserve-3d` & `-webkit-backface-visibility: visible` rawan membuat ikon kartu blank di Safari iOS.
  4. `initAudio()` tanpa `try/catch` dan tanpa `.catch(() => {})` pada `audioCtx.resume()`, serta belum ada `100dvh`, `overscroll-behavior: none`, dan `touch-action: manipulation`.
- **Solusi:**
  - Bungkus seluruh akses `localStorage` dengan helper `safeGetStorage` / `safeSetStorage` (`try/catch`).
  - Bungkus `initAudio()` dengan `try/catch` + `audioCtx.resume().catch(() => {})` dan unlock pada gestur sentuh pertama (`touchstart`/`pointerdown`).
  - Gunakan `height: 100dvh; height: 100%; overscroll-behavior: none; touch-action: manipulation;` pada `html, body`.
  - Ubah `#hud` dari `position: absolute` menjadi flex header normal (`width: 100%; max-width: 520px; flex-shrink: 0;`) dan `#grid-container` menjadi `flex: 1; min-height: 0; width: 100%; max-width: 440px; max-height: 480px; margin-top: 12px;` agar tidak pernah bertabrakan dengan HUD.
  - Ganti efek flip `rotateY(180deg)` pada `.card` menjadi transisi scale/pop 2D bersih (`transform: scale(1.02)`) yang 100% stabil di Safari iOS & Webview tanpa risiko backface blank.

## 2. Daftar File Terdampak
- `src/components/game/GameFrame.tsx`
- `public/games/tetris/index.html`
- `public/games/tekno-memory/index.html`
- `UPDATE.md`, `../UPDATE.md`, `laporan.md`, `game-log.md`
