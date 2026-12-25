# Rencana Teknis: Perbaikan SEO Teknis & Tracking GA4

Referensi: `docs/specs/seo-ga4-optimization/spec.md`, `constitution.md`, `SEO.md`, `Design.md`.

## 1. Arsitektur & Pendekatan Solusi (Prinsip Ponytail)
Perubahan dilakukan seminimal dan sebersih mungkin pada modul yang sudah ada tanpa menambah dependensi baru:

1. **H1 Halaman Beranda (`src/lib/i18n/dictionaries.ts`, `src/components/game/GameHero.tsx`):**
   - Memperbarui teks `hero.title1` dan `hero.title2` di kamus ID dan EN secara dinamis memakai `INITIAL_GAMES.length` (saat ini `22+`):
     - ID: `Main {count}+ Game Online Gratis` / `Tanpa Download di Teknogames`
     - EN: `Play {count}+ Free Online Games` / `No Download on Teknogames`
   - Menyesuaikan skala tipografi `<h1>` di `GameHero.tsx` (`text-3xl sm:text-4xl lg:text-5xl xl:text-[3.25rem]`) agar proporsional, tidak meluber, dan tetap menjadi satu-satunya `<h1>` di halaman beranda.

2. **Helper Pemformatan Meta Description & Pembaruan Beranda (`src/lib/site.ts`, `src/app/layout.tsx`, `src/app/page.tsx`, `src/app/play/[slug]/page.tsx`, `src/app/category/[category]/page.tsx`):**
   - Menambahkan helper `formatMetaDescription(text: string, maxLength = 155): string` di `src/lib/site.ts` yang memotong pada batas kata (*word boundary*) terakhir jika melebihi `maxLength`, menghapus tanda baca menggantung, dan tidak pernah memotong di tengah kata.
   - Menggunakan `${INITIAL_GAMES.length}+ game` secara dinamis pada metadata `description`, `openGraph.description`, dan `twitter.description` di `src/app/layout.tsx` dan `src/app/page.tsx` (panjang <= 155 karakter).
   - Di `src/app/play/[slug]/page.tsx`, menyusun `seoDesc` dengan menggabungkan `game.description` + suffix singkat (`Main gratis di browser Teknogames.`) hanya jika gabungan <= 155 karakter; jika lebih panjang, gunakan `formatMetaDescription(game.description, 155)` agar deskripsi game (termasuk `werewolf`, `undercover`, `tetris`, dan game lain) utuh, <= 155 karakter, dan tidak terpotong di tengah kata.
   - Di `src/app/category/[category]/page.tsx`, mengganti `.slice(0, 155)` dengan `formatMetaDescription(rawDescription, 155)`.

3. **Koreksi `playMode` Schema JSON-LD (`src/lib/games-editorial.ts`):**
   - Mengubah `playMode` untuk `"werewolf"` dari `"SinglePlayer"` menjadi `"MultiPlayer"` pada kamus `GAME_EDITORIAL_ID` dan `GAME_EDITORIAL_EN`.
   - Memverifikasi game multipemain lainnya (`undercover`: `MultiPlayer`, `cahik`: `MultiPlayer`, `garuda-penalty` & `smash-badminton`: `["SinglePlayer", "MultiPlayer"]`) sudah konsisten.

4. **Konsistensi URL `/games` vs `/games/` untuk Canonical & GA4 (`src/app/layout.tsx`, `src/lib/site.ts`):**
   - Di `<head>` `src/app/layout.tsx`, menambahkan skrip sinkron ringan **sebelum** `gtag('config', 'G-BB3GKDLTSQ')` yang menormalisasi path di browser menggunakan `window.history.replaceState`:
     - Jika `pathname === "/games"` -> ubah ke `"/games/"` (sesuai canonical beranda `https://teknotama.com/games/`).
     - Jika sub-rute di bawah `/games/` memiliki trailing slash berlebih (selain `/games/` itu sendiri, mis. `/games/play/werewolf/` atau `/games/category/arcade/`) -> hapus trailing slash akhir agar cocok dengan canonical sub-rute (`https://teknotama.com/games/play/werewolf`).
   - Memastikan seluruh `canonical` dan `openGraph.url` di `layout.tsx`, `page.tsx`, `sitemap.ts`, `category`, `play`, dan halaman trust menggunakan `getGamePortalUrl(...)` secara seragam.
   - Tidak menyentuh/mengubah ID AdSense `ca-pub-2185327779136938`, ID GA4 `G-BB3GKDLTSQ`, `public/ads.txt`, maupun `.env*`.

5. **Custom Event GA4 Key Events (`src/components/game/GameFrame.tsx`):**
   - Menambahkan helper kecil `sendGameEvent(eventName, params)` (atau langsung inline yang aman terhadap SSR dan mengecek `typeof window !== "undefined" && typeof window.gtag === "function"`).
   - Mengirim `game_start` dengan `{ game_slug: game.slug, game_category: game.category, game_title: game.title }` saat `iframe` game selesai dimuat (`onLoad`), dijaga dengan `useRef` agar terkirim 1x per sesi muat (di-reset saat `game.slug` berubah atau tombol Reload ditekan).
   - Memperluas listener `message` di `GameFrame.tsx` agar menangkap `GAME_OVER`, `teknogames_game_over`, dan `GAME_COMPLETE` (dengan pengecekan sumber/origin aman), lalu mengirim event GA4 `game_complete` dengan `{ game_slug: game.slug, game_category: game.category, game_title: game.title, score }`.

## 2. Daftar File Terdampak
- `src/lib/site.ts`
- `src/lib/i18n/dictionaries.ts`
- `src/components/game/GameHero.tsx`
- `src/app/layout.tsx`
- `src/app/page.tsx`
- `src/app/play/[slug]/page.tsx`
- `src/app/category/[category]/page.tsx`
- `src/lib/games-editorial.ts`
- `src/components/game/GameFrame.tsx`
- `UPDATE.md`, `../UPDATE.md`, `laporan.md`

## 3. Strategi Verifikasi
- Jalankan `npx tsc --noEmit` dan `npm run build` (`next build --webpack`) hingga 0 error.
- Jalankan skrip verifikasi otomatis terhadap hasil static export di `out/` sesuai checklist `SEO.md`:
  - Cek `out/index.html`: tepat 1 `<h1>` bermuatan kata kunci, meta description dinamis (tanpa "17+"), canonical `https://teknotama.com/games/`, skrip normalisasi URL sebelum `gtag('config', 'G-BB3GKDLTSQ')`, AdSense `ca-pub-2185327779136938` utuh.
  - Cek seluruh `out/play/*.html` (termasuk `werewolf.html`, `undercover.html`, `tetris.html`) dan `out/category/*.html`: panjang `<meta name="description">` <= 155 karakter, tidak terpotong di tengah kata, canonical valid, JSON-LD valid, `werewolf.html` memiliki `"playMode":"MultiPlayer"`, tidak ada `aggregateRating`.
  - Cek `out/manage-games.html` dan sampel `out/games/*/index.html` memiliki `noindex`, serta `out/robots.txt` dan `out/sitemap.xml` valid tanpa `lembah-bromo` / `manage-games`.
