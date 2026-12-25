# SEO REVISION & TECHNICAL OPTIMIZATION GUIDE — TEKNOGAMES

> **INSTRUKSI WAJIB BAGI AI AGENT (ANTIGRAVITY):**
> Dokumen ini adalah spesifikasi standar untuk merevisi, memperbaiki, dan menjaga kualitas SEO seluruh halaman pada portal **Teknogames** (`basePath: "/games"`).
> Sebelum mengubah kode, WAJIB baca dan patuhi `AGENTS.md`:
> - Patuhi **Zero-Emoji Policy** pada seluruh metadata, teks UI, konten halaman, dan laporan.
> - **DILARANG** menghapus atau merusak `public/ads.txt`, `.env*`, tag GA4 (`G-BB3GKDLTSQ`), maupun tag/skrip Google AdSense (`ca-pub-2185327779136938`).
> - Setiap selesai eksekusi, wajib perbarui `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, jalankan `npm run build`, dan lakukan `git commit`.

---

## 1. Prinsip Dasar Tag `<head>` & Metadata
Fokus revisi SEO adalah **kelengkapan, keunikan, dan akurasi metadata esensial** di setiap rute—bukan menumpuk tag meta usang.
- **Wajib Unik per Halaman:** `<title>`, `<meta name="description">`, `<link rel="canonical">`, Open Graph (`og:title`, `og:description`, `og:url`, `og:image`, `og:type`), dan Twitter Card (`twitter:card`, `twitter:title`, `twitter:description`, `twitter:image`).
- **Panjang Meta Description:** Maksimal **155 karakter** dan tidak boleh terpotong di tengah kata.
- **Dilarang / Hindari:** Jangan menumpuk tag yang diabaikan mesin pencari modern seperti `<meta name="keywords">` berlebihan, `revisit-after`, atau `distribution`.
- **Konsistensi Canonical URL:** Seluruh `canonical` harus menggunakan URL absolut yang bersih (root beranda menggunakan `https://teknotama.com/games/`, rute turunan tanpa trailing slash ganda, dan tanpa query parameter tracker seperti `?ref=...`, `?room=...`, atau `?pid=...`).

---

## 2. Spesifikasi Revisi SEO per Halaman / Rute

### A. Root Layout (`src/app/layout.tsx`)
- Definisikan `metadataBase: new URL('https://teknotama.com')` agar seluruh path relatif gambar OG dan canonical ter-resolve menjadi URL absolut yang valid.
- Terapkan pola `title` berbasis template:
  - `default`: `Teknogames - Game Online Gratis Tanpa Download`
  - `template`: `%s | Teknogames`
- Pasang metadata global yang konsisten:
  - `applicationName: 'Teknogames'`
  - `robots: { index: true, follow: true, googleBot: { index: true, follow: true, 'max-image-preview': 'large', 'max-snippet': -1 } }`
  - `openGraph.siteName: 'Teknogames'` dan `openGraph.locale: 'id_ID'`
  - `twitter.card: 'summary_large_image'`
- Pastikan `<html lang="id">` terpasang dengan benar.
- Pertahankan skrip normalisasi URL `/games` -> `/games/` (`window.history.replaceState`) sebelum `gtag('config', 'G-BB3GKDLTSQ')`, serta meta/skrip Google AdSense (`ca-pub-2185327779136938`) tanpa menimbulkan *React hydration mismatch*.

### B. Halaman Beranda (`src/app/page.tsx`)
- **Title:** `Teknogames - Game Online Gratis Tanpa Download` (45–60 karakter).
- **Description:** Deskripsi dinamis mengikuti jumlah game aktif (`INITIAL_GAMES.length`) yang memuat kata kunci utama: main game browser HTML5 gratis tanpa download, mencakup arkade, olahraga, puzzle, dan multiplayer (<= 155 karakter).
- **Canonical:** `https://teknotama.com/games/`
- **Structured Data (JSON-LD):** Pasang skema `WebSite` (di `layout.tsx`) dan `CollectionPage` + `ItemList` yang merujuk pada daftar game aktif di `src/lib/games-data.ts`.
- **Semantik HTML:** Pastikan hanya ada **1 tag `<h1>`** utama yang memuat kata kunci permainan di halaman beranda, diikuti hierarki `<h2>` untuk setiap blok kategori/seksi.

### C. Halaman Kategori (`src/app/category/[category]/page.tsx`)
- **Wajib Implementasi `generateMetadata()`:** Setiap kategori aktif (`game-mabar-online`, `game-nusantara`, `action`, `arcade`, `casual`, `puzzle`, `adventure`, `sports`) dilarang mewarisi title/description default dari `layout.tsx`.
- **Format Metadata Dinamis:**
  - `title`: `Game [Nama Kategori] Online Gratis Tanpa Download` (hindari duplikasi kata pada kategori seperti `game-mabar-online` -> `Game Mabar Online Gratis Tanpa Download` dan `game-nusantara` -> `Game Nusantara Online Gratis Tanpa Download`).
  - `description`: Deskripsi dinamis maksimal 155 karakter yang menyebut jumlah game dan beberapa judul unggulan kategori tersebut.
  - `alternates.canonical`: `https://teknotama.com/games/category/[category]`
  - `openGraph` & `twitter`: Gunakan title, description, URL kategori, dan gambar preview game unggulan dari kategori tersebut (atau fallback logo portal).
- **Structured Data (JSON-LD):** Tambahkan `BreadcrumbList` (`Teknogames` -> `[Nama Kategori]`) dan `CollectionPage`.
- **Konten On-Page:** Pastikan halaman kategori memiliki `<h1>` yang menyebut nama kategori serta paragraf pengantar dan blok editorial (ID/EN) agar tidak dianggap *thin content*.

### D. Halaman Bermain Game (`src/app/play/[slug]/page.tsx`)
- **Wajib Implementasi `generateMetadata()`:** Tarik data spesifik dari `src/lib/games-data.ts` berdasarkan `slug`.
- **Format Metadata Dinamis:**
  - `title`: `Main [Judul Game] Gratis`
  - `description`: Deskripsi unik game (maksimal 155 karakter tanpa terpotong di tengah kata) yang menjelaskan gameplay inti + cara main gratis di browser.
  - `alternates.canonical`: `https://teknotama.com/games/play/[slug]`
  - `openGraph.images` & `twitter.images`: Gunakan URL absolut gambar preview spesifik game tersebut (`/games/images/games/[slug].webp` atau fallback `/games/[slug]/preview.png`).
- **Perbaikan Structured Data (JSON-LD):**
  - **Skema `VideoGame`:** Wajib memuat `name`, `description`, `genre`, `url`, `image`, `playMode` yang akurat (`"MultiPlayer"` untuk game mabar online seperti Werewolf/Undercover/CAHIK, `["SinglePlayer", "MultiPlayer"]` untuk game duel 1P/2P, dan `"SinglePlayer"` untuk solo), `gamePlatform: ["Web Browser", "Mobile", "Desktop"]`, `applicationCategory: "Game"`, dan `offers: { "@type": "Offer", "price": "0", "priceCurrency": "IDR", "availability": "https://schema.org/InStock" }`.
  - **Hapus `aggregateRating` Palsu/Hardcoded:** Jika belum ada sistem ulasan/rating nyata dari pengguna yang tampil di halaman, **HAPUS** properti `aggregateRating` dari JSON-LD agar tidak terkena penalti *spam structured data* Google.
  - **Tambahkan `BreadcrumbList`:** `Teknotama` -> `Tekno Game` -> `[Kategori Game]` -> `[Judul Game]`.
  - **Catatan `FAQPage`:** Konten FAQ di halaman tetap bermanfaat bagi pembaca, namun jangan mengandalkan JSON-LD `FAQPage` sebagai prioritas utama karena Google telah membatasi tampilan *rich result* FAQ.
- **Konten On-Page, Tracking & Internal Linking:**
  - Pastikan teks deskripsi, Fitur Utama, Tips Bermain, dan Spesifikasi Teknis dirender langsung di HTML statis (SSR/SSG), bukan hanya muncul setelah *client-side fetch*.
  - Pastikan bagian rekomendasi (*Permainan Lainnya Untuk Anda*) menggunakan tag `<a href>` (Next.js `<Link>`) yang dapat dirayapi bot.
  - Pastikan event GA4 `game_start` dan `game_complete` terkirim dengan parameter `game_slug` dan `game_category` untuk pengukuran Key Events (26/26 game telah terhubung ke listener `GAME_OVER` / `teknogames_game_over` / `GAME_COMPLETE` / `GAME_SCORE` di `GameFrame.tsx`).

### E. Halaman Admin CMS (`src/app/manage-games/page.tsx`)
- **Wajib `noindex`:** Tambahkan metadata di `src/app/manage-games/layout.tsx`:
  ```ts
  export const metadata = {
    title: 'Manage Games',
    robots: { index: false, follow: false },
  };
  ```
- Pastikan URL `/games/manage-games` tidak pernah masuk ke `sitemap.xml`.

### F. File Game Iframe Mentah (`public/games/*/index.html`)
- **Cegah Kanibalisasi Kata Kunci:** File HTML di dalam `public/games/<slug>/index.html` hanya ditujukan untuk dimuat di dalam `<iframe>` halaman `/play/<slug>`.
- **Solusi Wajib:**
  - Tambahkan tag `<meta name="robots" content="noindex, follow">` di dalam `<head>` seluruh file `public/games/*/index.html` (pertahankan meta dan skrip Google AdSense yang sudah ada).
  - Di `public/.htaccess`: Pertahankan header `X-Robots-Tag: noindex, follow` khusus untuk pola `/games/<slug>/index.html` dan `/games/games/<slug>/index.html` di level server Apache.

---

## 3. Infrastruktur Technical SEO (Robots, Sitemap & Cleanup)

### A. File `public/robots.txt`
Pastikan `public/robots.txt` memiliki format valid tanpa syntax markdown:
```text
User-agent: *
Allow: /games/
Disallow: /games/manage-games

Sitemap: https://teknotama.com/games/sitemap.xml
```
*(Catatan: Jangan memblokir folder `/games/` atau `/_next/static/` di `robots.txt` agar Googlebot tetap dapat me-render halaman, CSS/JS, dan membaca tag `noindex` pada file iframe game).*

### B. Audit & Pembersihan `sitemap.xml`
Pastikan `sitemap.xml` (dari `src/app/sitemap.ts` -> `out/sitemap.xml`) hanya mencantumkan URL kanonik berstatus HTTP 200:
- Halaman Beranda (`https://teknotama.com/games/`)
- Seluruh halaman kategori aktif (`https://teknotama.com/games/category/<kategori>`) termasuk `game-mabar-online` (6 game termasuk `tekno-chess`) dan `game-nusantara` (12 game lokal Indonesia) — total 39 URL kanonik di `out/sitemap.xml`.
- Seluruh halaman `https://teknotama.com/games/play/<slug>` untuk game aktif
- Halaman kepercayaan AdSense (`/about`, `/privacy-policy`, `/terms`, `/contact`)

**Wajib Dihapus dari Sitemap & Aset:**
- Pastikan tidak ada rute `/manage-games` di sitemap.
- Pastikan tidak ada URL maupun sisa folder/file yatim game yang sudah dihapus permanen (seperti `lembah-bromo` atau game blacklist bertema batik) di `public/` maupun `out/`.

### C. Optimasi Aset, Alt Text & Core Web Vitals
- **Atribut `alt` Deskriptif:** Setiap `<img>` thumbnail game pada `GameCard.tsx` dan `GameHero.tsx` wajib memiliki atribut `alt` yang jelas (contoh: `alt="Preview game Werewolf Online di Teknogames"`), bukan teks kosong atau nama file.
- **Dimensi Eksplisit (Anti-CLS):** Pastikan gambar dan kontainer iklan memiliki rasio aspek (`aspect-[3/2]`) atau `width`/`height` eksplisit untuk mencegah pergeseran tata letak (Cumulative Layout Shift).
- **Prioritas LCP:** Pertahankan `fetchPriority="high"` hanya pada gambar utama Hero Banner, dan `loading="lazy"` pada gambar kartu katalog di bawah lipatan layar (*below the fold*) serta `<iframe>` game.

---

## 4. Checklist Audit SEO Wajib (Mandatory Verification Gate)
Agent DILARANG menyatakan revisi SEO selesai sebelum memverifikasi seluruh poin berikut pada hasil kompilasi statis di folder `out/`:

- [ ] **Verifikasi `<head>` HTML Statis:** Cek `out/index.html`, minimal 1 file `out/category/*.html`, dan minimal 2 file `out/play/*.html` untuk memastikan `<title>`, `<meta name="description">` (`<= 155` karakter, tidak terpotong di tengah kata), `<link rel="canonical">`, `og:*`, dan `twitter:*` unik dan tidak duplikat.
- [ ] **Verifikasi `noindex`:** Cek `out/manage-games.html` dan seluruh `out/games/*/index.html` sudah memiliki `<meta name="robots" content="noindex...">`.
- [ ] **Verifikasi `robots.txt` & `sitemap.xml`:** Kedua file tersedia di `out/`, format valid, URL kanonik seragam, dan tidak ada tautan 404 (termasuk tidak ada `lembah-bromo` atau `manage-games`).
- [ ] **Validasi JSON-LD:** Skema `VideoGame` (`playMode` akurat, tanpa `aggregateRating` palsu/hardcoded), `CollectionPage`, dan `BreadcrumbList` valid secara sintaks JSON.
- [ ] **Audit Semantik & Aset:** Hanya 1 `<h1>` per halaman, seluruh thumbnail punya `alt` deskriptif, dan tidak ada folder yatim atau broken image.
- [ ] **Proteksi Inti & Build:** `public/ads.txt`, AdSense `ca-pub-2185327779136938`, dan GA4 `G-BB3GKDLTSQ` utuh, 0 emoji, 0 TypeScript/Lint error, `npm run build` sukses 100%, serta `UPDATE.md`, `game/UPDATE.md`, dan `laporan.md` sudah diperbarui lalu di-`git commit`.
