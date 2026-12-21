# Rencana Teknis — Tekno Fruit Split (`fruit-split`)

## 1. Arsitektur Game Single-File (`public/games/fruit-split/index.html`)
- **Format:** Single-file HTML5 mandiri (CSS + JS + Canvas 2D + Web Audio API inline, 0 CDN eksternal, 0 emoji, 0 `alert`/`confirm`/`prompt`).
- **Geometri & Clipping Akurat:**
  - 10 definisi buah berbasis poligon tertutup beresolusi tinggi (36–48 titik) dengan properti visual (`rind`, `flesh`, `inner`, `seeds`, `stem`, `leaf`).
  - Pemotongan garis menggunakan algoritma *Sutherland-Hodgman half-plane polygon clipping* untuk membelah poligon buah menjadi poligon sisi A dan sisi B, lalu menghitung luas eksak tiap sisi dengan rumus *Shoelace*.
  - Kedua potongan dirender menggunakan `ctx.clip()` sesuai poligon hasil potong sehingga tepi potongan presisi 100% mengikuti garis iris, dipisahkan dengan animasi geser + rotasi halus dan partikel jus.
- **Kontrol & Viewport:**
  - Pointer Events (`pointerdown`, `pointermove`, `pointerup`, `pointercancel`) dengan `touch-action: none` pada kanvas.
  - `<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">`, `#tg-mobile-viewport-fix`, dan `orientationchange` -> `resize` dengan scaling DPR dinamis.
- **Audio, Penyimpanan & Bridge Portal:**
  - Web Audio API synth lokal (whoosh, slice/squish, Perfect chime, Great/Good pluck, Miss buzz, Game Over) + tombol Mute SVG.
  - `localStorage` key `teknogames_fruit_split_highscore` menyimpan `{ highScore, bestAccuracy, bestChallengeGrade }`.
  - Sinkronisasi `postMessage` `LANG_CHANGE` & `localStorage.getItem('teknogame-lang')` (`id`/`en`) dan kirim skor via `window.parent.postMessage({ type: 'GAME_OVER', slug: 'fruit-split', score }, '*')`.
- **SEO & AdSense `<head>`:** `<meta name="robots" content="noindex, follow">`, `<link rel="canonical" href="https://teknotama.com/games/play/fruit-split">`, `<meta name="google-adsense-account" content="ca-pub-2185327779136938">`, dan skrip AdSense Auto Ads.

## 2. Aset Pratinjau & Integrasi Portal
- **Thumbnail (`600x400`, `< 200 KB`, 0 emoji):** Dibuat via Python Pillow menampilkan buah semangka terbelah diagonal dengan efek iris, percikan, badge `50% | 50%`, dan judul `TEKNO FRUIT SPLIT` di 4 jalur aset:
  1. `public/games/fruit-split/preview.png`
  2. `public/images/games/fruit-split.png`
  3. `public/images/games/fruit-split.webp`
  4. `public/games/images/games/fruit-split.webp`
- **Registrasi Portal:**
  - `src/lib/games-data.ts`: tambah entri `fruit-split` (`category: "casual"`, `preferredOrientation: "any"`).
  - `src/lib/i18n/dictionaries.ts`: tambah deskripsi & panduan kontrol `id` & `en`.
  - `src/lib/games-editorial.ts`: tambah overview, mekanik, tips strategi, dan FAQ `id` & `en`.
  - `src/components/game/GameCard.tsx`: tambah gradasi fallback `case "fruit-split"`.

## 3. Verifikasi & Release Gate
- Validasi sintaks JS, audit zero-emoji, dan uji otomatis di Chrome headless terisolasi (`360x800` & `1920x1080`) termasuk simulasi klik mulai, drag-slice pada kanvas, cek hasil persentase, dan toggle `ID`/`EN`.
- Jalankan `npm run build` (`next build --webpack`), perbarui `game-log.md`, `UPDATE.md` (`3.31.0`), `game/UPDATE.md`, `laporan.md`, dan `git commit`.
