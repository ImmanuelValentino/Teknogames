# SEO REVISION & TECHNICAL OPTIMIZATION GUIDE — TEKNOGAMES

> **INSTRUKSI WAJIB BAGI AI AGENT (ANTIGRAVITY):**
> Dokumen ini adalah spesifikasi standar untuk merevisi, memperbaiki, dan menjaga kualitas SEO seluruh halaman pada portal **Teknogames** (`basePath: "/games"`).
> Sebelum mengubah kode, WAJIB baca dan patuhi `AGENTS.md`:
> - Patuhi **Zero-Emoji Policy** pada seluruh metadata, teks UI, konten halaman, dan laporan.
> - **DILARANG** menghapus atau merusak `public/ads.txt`, `.env*`, maupun tag/skrip Google AdSense (`ca-pub-2185327779136938`).
> - Setiap selesai eksekusi, wajib perbarui `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, jalankan `npm run build`, dan lakukan `git commit`.

---

## 1. Prinsip Dasar Tag `<head>` & Metadata
Fokus revisi SEO adalah **kelengkapan, keunikan, dan akurasi metadata esensial** di setiap rute—bukan menumpuk tag meta usang.
- **Wajib Unik per Halaman:** `<title>`, `<meta name="description">`, `<link rel="canonical">`, Open Graph (`og:title`, `og:description`, `og:url`, `og:image`, `og:type`), dan Twitter Card (`twitter:card`, `twitter:title`, `twitter:description`, `twitter:image`).
- **Dilarang / Hindari:** Jangan menumpuk tag yang diabaikan mesin pencari modern seperti `<meta name="keywords">` berlebihan, `revisit-after`, atau `distribution`.
- **Konsistensi Canonical URL:** Seluruh `canonical` harus menggunakan URL absolut yang bersih (tanpa trailing slash ganda dan tanpa query parameter tracker seperti `?ref=...`, `?room=...`, atau `?pid=...`).

---

## 2. Spesifikasi Revisi SEO per Halaman / Rute

### A. Root Layout (`src/app/layout.tsx`)
- Definisikan `metadataBase: new URL('https://teknotama.com')` (sesuaikan dengan domain produksi aktif) agar seluruh path relatif gambar OG dan canonical ter-resolve menjadi URL absolut yang valid.
- Terapkan pola `title` berbasis template:
  - `default`: `Teknogames - Main Game Browser HTML5 Gratis Tanpa Download`
  - `template`: `%s | Teknogames`
- Pasang metadata global yang konsisten:
  - `applicationName: 'Teknogames'`
  - `robots: { index: true, follow: true, googleBot: { index: true, follow: true, 'max-image-preview': 'large', 'max-snippet': -1 } }`
  - `openGraph.siteName: 'Teknogames'` dan `openGraph.locale: 'id_ID'`
  - `twitter.card: 'summary_large_image'`
- Pastikan `<html lang="id">` terpasang dengan benar.
- Pertahankan skrip normalisasi trailing slash (`window.history.replaceState`) serta meta/skrip Google AdSense (`ca-pub-2185327779136938`) tanpa menimbulkan *React hydration mismatch*.

### B. Halaman Beranda (`src/app/page.tsx`)
- **Title:** `Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan` (50–60 karakter).
- **Description:** Deskripsi padat yang memuat kata kunci utama: main game browser gratis tanpa instalasi, ringan di HP & desktop, mencakup game arcade, puzzle, casual, dan multiplayer (140–160 karakter).
- **Canonical:** `https://teknotama.com/games`
- **Structured Data (JSON-LD):** Pasang skema `WebSite` dan `CollectionPage` (atau `ItemList`) yang merujuk pada daftar game aktif di `src/lib/games-data.ts`.
- **Semantik HTML:** Pastikan hanya ada **1 tag `<h1>`** utama yang deskriptif di halaman beranda, diikuti hierarki `<h2>` untuk setiap blok kategori/seksi.

### C. Halaman Kategori (`src/app/category/[category]/page.tsx`)
- **Wajib Implementasi `generateMetadata()`:** Setiap kategori (`action`, `arcade`, `casual`, `puzzle`, `adventure`, `sports`) dilarang mewarisi title/description default dari `layout.tsx`.
- **Format Metadata Dinamis:**
  - `title`: `Game [Nama Kategori] Online Gratis - Main di Browser`
  - `description`: `Mainkan koleksi game [Nama Kategori] HTML5 gratis langsung di browser HP dan desktop tanpa download di Teknogames.`
  - `alternates.canonical`: `https://teknotama.com/games/category/[category]`
  - `openGraph` & `twitter`: Gunakan title, description, URL kategori, dan gambar preview game unggulan dari kategori tersebut (atau fallback logo/banner portal).
- **Structured Data (JSON-LD):** Tambahkan `BreadcrumbList` (`Beranda` -> `Kategori [Nama Kategori]`) dan `CollectionPage`.
- **Konten On-Page:** Pastikan halaman kategori memiliki `<h1>` yang menyebut nama kategori serta 1 paragraf pengantar singkat (2–3 kalimat) yang menjelaskan jenis game di kategori tersebut agar tidak dianggap *thin content*.

### D. Halaman Bermain Game (`src/app/play/[slug]/page.tsx`)
- **Wajib Implementasi `generateMetadata()`:** Tarik data spesifik dari `src/lib/games-data.ts` berdasarkan `slug`.
- **Format Metadata Dinamis:**
  - `title`: `Main [Judul Game] Gratis Online`
  - `description`: Deskripsi unik game (140–160 karakter) yang menjelaskan gameplay inti + cara main gratis langsung di browser.
  - `alternates.canonical`: `https://teknotama.com/games/play/[slug]`
  - `openGraph.images` & `twitter.images`: Gunakan URL absolut gambar preview spesifik game tersebut (misal `/games/[slug]/preview.png` atau `.webp`).
- **Perbaikan Structured Data (JSON-LD):**
  - **Skema `VideoGame`:** Wajib memuat `name`, `description`, `genre`, `url`, `image`, `gamePlatform: ["Web Browser", "Mobile", "Desktop"]`, `applicationCategory: "Game"`, dan `offers: { "@type": "Offer", "price": "0", "priceCurrency": "IDR", "availability": "https://schema.org/InStock" }`.
  - **Hapus `aggregateRating` Palsu/Hardcoded:** Jika belum ada sistem ulasan/rating nyata dari pengguna yang tampil di halaman, **HAPUS** properti `aggregateRating` dari JSON-LD agar tidak terkena penalti *spam structured data* Google.
  - **Tambahkan `BreadcrumbList`:** `Beranda` -> `[Kategori Game]` -> `[Judul Game]`.
  - **Catatan `FAQPage`:** Konten FAQ di halaman tetap bermanfaat bagi pembaca, namun jangan mengandalkan JSON-LD `FAQPage` sebagai prioritas utama karena Google telah membatasi tampilan *rich result* FAQ.
- **Konten On-Page & Internal Linking:**
  - Pastikan teks deskripsi, Fitur Utama, Tips Bermain, dan Spesifikasi Teknis dirender langsung di HTML statis (SSR/SSG), bukan hanya muncul setelah *client-side fetch*.
  - Pastikan bagian rekomendasi (*Permainan Lainnya Untuk Anda*) menggunakan tag `<a href>` (Next.js `<Link>`) yang dapat dirayapi bot.

### E. Halaman Admin CMS (`src/app/manage-games/page.tsx`)
- **Wajib `noindex`:** Tambahkan metadata:
  ```ts
  export const metadata = {
    title: 'Manage Games',
    robots: { index: false, follow: false },
  };Pastikan URL /games/manage-games tidak pernah masuk ke sitemap.xml.

F. File Game Iframe Mentah (public/games/*/index.html)
Cegah Kanibalisasi Kata Kunci: File HTML di dalam public/games/<slug>/index.html hanya ditujukan untuk dimuat di dalam <iframe> halaman /play/<slug>.

Solusi Wajib:

Tambahkan tag <meta name="robots" content="noindex, follow"> di dalam <head> seluruh file public/games/*/index.html (pertahankan meta dan skrip Google AdSense yang sudah ada).

(Opsional tambahan di public/.htaccess): Tambahkan header X-Robots-Tag: noindex, follow khusus untuk pola /games/<slug>/index.html agar konsisten di level server Apache.

3. Infrastruktur Technical SEO (Robots, Sitemap & Cleanup)
A. Buat File public/robots.txt
Buat file public/robots.txt dengan isi terstruktur berikut (sesuaikan domain jika berbeda):

Plaintext
User-agent: *
Allow: /
Disallow: /games/manage-games
Disallow: /games/manage-games/

Sitemap: [https://teknotama.com/games/sitemap.xml](https://teknotama.com/games/sitemap.xml)
(Catatan: Jangan memblokir folder /games/ atau /_next/static/ di robots.txt agar Googlebot tetap dapat me-render halaman, CSS/JS, dan membaca tag noindex pada file iframe game).

B. Audit & Pembersihan sitemap.xml
Pastikan sitemap.xml (dari src/app/sitemap.ts atau hasil build out/sitemap.xml) hanya mencantumkan URL kanonik berstatus HTTP 200:

Halaman Beranda (/games)

Seluruh halaman kategori aktif (/games/category/<kategori>)

Seluruh halaman /games/play/<slug> untuk game yang benar-benar aktif di src/lib/games-data.ts.

Wajib Dihapus dari Sitemap & Aset:

Pastikan tidak ada rute /manage-games di sitemap.

Pastikan tidak ada URL game yang sudah dihapus (seperti lembah-bromo) di sitemap maupun sisa file yatimnya di public/.

C. Optimasi Aset, Alt Text & Core Web Vitals
Atribut alt Deskriptif: Setiap <img> thumbnail game pada GameCard.tsx dan GameHero.tsx wajib memiliki atribut alt yang jelas (contoh: alt="Preview game Werewolf Online di Teknogames"), bukan teks kosong atau nama file.

Dimensi Eksplisit (Anti-CLS): Pastikan gambar dan kontainer iklan memiliki rasio aspek (aspect-[3/2]) atau width/height eksplisit untuk mencegah pergeseran tata letak (Cumulative Layout Shift).

Prioritas LCP: Pertahankan fetchPriority="high" hanya pada gambar utama Hero Banner, dan loading="lazy" pada gambar kartu katalog di bawah lipatan layar (below the fold) serta <iframe> game.

4. Checklist Audit SEO Wajib (Mandatory Verification Gate)
Agent DILARANG menyatakan revisi SEO selesai sebelum memverifikasi seluruh poin berikut pada hasil kompilasi statis di folder out/:

[ ] Verifikasi <head> HTML Statis: Cek langsung file hasil build out/index.html, minimal 1 file out/category/*.html, dan minimal 2 file out/play/*.html untuk memastikan <title>, <meta name="description">, <link rel="canonical">, og:*, dan twitter:* unik dan tidak duplikat.

[ ] Verifikasi noindex: Cek out/manage-games.html dan sampel out/games/*/index.html sudah memiliki <meta name="robots" content="noindex...">.

[ ] Verifikasi robots.txt & sitemap.xml: Kedua file tersedia di out/, format valid, URL kanonik seragam, dan tidak ada tautan 404 (termasuk tidak ada lembah-bromo atau manage-games).

[ ] Validasi JSON-LD: Skema VideoGame dan BreadcrumbList valid secara sintaks JSON dan tidak memuat aggregateRating palsu/hardcoded.

[ ] Audit Semantik & Aset: Hanya 1 <h1> per halaman, seluruh thumbnail punya alt deskriptif, dan tidak ada broken image (HTTP 200).

[ ] Proteksi Inti & Build: public/ads.txt dan AdSense ca-pub-2185327779136938 utuh, 0 emoji, 0 TypeScript/Lint error, npm run build sukses 100%, serta UPDATE.md, game/UPDATE.md, dan laporan.md sudah diperbarui lalu di-git commit.