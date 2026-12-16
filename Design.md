# Panduan Desain Tekno Game

Dokumen ini menggambarkan sistem desain, token warna, tipografi, tata letak, dan pola interaksi yang saat ini diterapkan pada portal **Tekno Game** (`https://teknotama.com/games`), diselaraskan langsung dengan implementasi di `src/app/globals.css` dan komponen `src/components/`.

---

## 1. Identitas Visual, Token Warna & Tema

Portal mendukung mode terang (*light*) dan mode gelap (*dark*) melalui atribut `html[data-theme="dark"]`, disimpan di `localStorage` (`teknogame-theme`) dan disinkronkan antar-tab. Mode terang menjadi bawaan saat belum ada preferensi tersimpan.

| Elemen / Token | Mode Terang (`:root`) | Mode Gelap (`html[data-theme="dark"]`) |
| --- | --- | --- |
| Latar halaman (`--page-bg`) | `#fffafa` | `#17181c` |
| Panel & kartu (`--panel-bg`, `--card-bg`, `--ivory`) | `#fffafa` | `#202127` |
| Permukaan sekunder (`--pearl`) | `#fffafa` | `#292a31` |
| Garis tepi (`--line`) | `#e5d9d5` | `#393b43` |
| Teks utama (`--ink`) | `#101010` | `#fffafa` |
| Teks sekunder (`--muted`) | `#62595a` | `#c2bec0` |
| Aksen sekunder / silver (`--silver`) | `#8a7777` | `#a4a6ae` |
| Aksen brand utama | Merah Tekno `#d9141d` (hover `#800b12` / `#b10f17`) | Merah coral `#ff6b70` (CTA `#d9141d` / `#ff6b70`) |
| Footer | `#fffafa` / transparan terang | `#101010` |

### Prinsip Visual Inti
- **Zero-Emoji Policy:** Seluruh antarmuka portal dan game bebas karakter emoji; ikon menggunakan vektor SVG (`lucide-react` di portal, SVG/Canvas inline di dalam game).
- **Tipografi (`src/app/globals.css`):**
  - Heading (`--font-heading`) & teks isi (`--font-sans`): `"Segoe UI", system-ui, Arial, sans-serif`.
  - Monospace (`--font-mono`): `ui-monospace, "Cascadia Mono", Consolas, monospace`.
  - Heading menggunakan `font-weight: 800` dan `letter-spacing: 0.02em`; tombol dan elemen navigasi menggunakan `letter-spacing: 0.025em`.
- **CTA Mitra (`teknotama.com`):** Menggunakan kelas `.teknotama-cta` / `.btn-sponsor` dengan warna merah brand `#d9141d` (mode terang) dan `#ff6b70` dengan teks `#101010` (mode gelap), serta mengarah ke `https://teknotama.com/?ref=teknogames` pada tab yang sama.
- **Skor Papan Peringkat:** Memakai warna kontras tinggi (kuning `#ffd166` / coral `#ff6b70`) di atas permukaan gelap agar mudah dibaca.
- **Konsistensi Ikon:** Ikon **Semua Permainan**, **Papan Skor**, dan **Favorit** memakai gaya outline `24px` tanpa kotak latar dan mengikuti warna `var(--ink)` (hitam di mode terang, putih di mode gelap).

---

## 2. Susunan Halaman Beranda

Seluruh seksi konten beranda menggunakan jarak luar seragam `16px` (`mb-4`) di luar slot iklan dan margin bawah panel mitra terakhir:

1. **Navbar Tetap (`Navbar.tsx`, `h-[68px]`, `.glass-nav`):**
   - Logo `TeknoGame_logo_red.png` + teks **Tekno Game** (aksen merah `#d9141d`).
   - Menu utama: Beranda, dropdown Kategori (7 kategori termasuk Semua Permainan), Main Acak, Papan Skor, Favorit.
   - Utilitas kanan: tombol **Feedback** (ikon `MessageSquare`), pengalih bahasa `ID` / `EN` (`teknogame-lang`), pengalih tema Terang/Gelap (`Moon` / `Sun`, hover merah `#d9141d`), CTA `teknotama.com`, dan drawer lipat pada layar `< lg`.
2. **Hero Permainan (`GameHero.tsx`, `.home-hero`):**
   - Kontainer gelap `rounded-3xl` bergradasi `#1d0c0f` -> `#261014` -> `#2e1116` dengan cahaya radial ringan tanpa filter blur GPU berat.
   - Kolom kiri (`lg:col-span-7 xl:col-span-8`): headline besar hingga `64px` (`xl:text-[4rem]`) dua baris, deskripsi singkat portal, CTA utama merah `#d9141d` (`rounded-full min-h-14`), dan CTA sekunder menuju katalog.
   - Kolom kanan (`lg:col-span-5 xl:col-span-4`): dua kartu unggulan bertumpuk (`aspect-[4/5]`, `w-56 sm:w-72`) yang menampilkan gambar pratinjau `.webp` (fallback `preview.png`). Mengklik kartu belakang menaikkannya ke atas; klik berikutnya membuka halaman game.
3. **Slot Iklan Horizontal:** Area leaderboard `1080 x 90` (`GoogleAdSlot`).
4. **Katalog Permainan (`GameGrid.tsx`, `GameCard.tsx`):**
   - Filter kategori, pencarian cepat, dan grid kartu responsif.
   - Setiap kartu menampilkan thumbnail rasio `3:2` (`600 x 400`, `object-cover`, `loading="lazy"`) dengan fallback gradasi warna spesifik per game, badge (`HOT`, `BARU`, `POPULAR`), label kategori, deskripsi ringkas, dan overlay tombol main saat hover.
5. **Papan Skor Saya:** Maksimal 5 rekor skor lokal (kartu peringkat pertama besar di kiri, peringkat 2–5 di kanan) dengan artwork thumbnail atau fallback SVG.
6. **Permainan Favorit Saya:** Daftar game favorit lokal pengguna atau tampilan kondisi kosong.
7. **Tentang Portal:** Panel `.card-natural` berisi profil ringkas Tekno Game sebagai portal HTML5 gratis (heading mengikuti `var(--ink)` dengan span aksen merah/coral).
8. **Layanan Mitra & Panel Kemitraan:** Kartu layanan teknologi PT Teknotama Prakarsa Mulia yang tertaut ke `teknotama.com/?ref=teknogames`.
9. **Footer (`Footer.tsx`):** Identitas portal, tautan halaman kepercayaan publik (`/about`, `/privacy-policy`, `/terms`, `/contact`), serta tautan pemicu modal Feedback.

---

## 3. Halaman Bermain & Mode Landscape Fullscreen

Halaman `/play/[slug]` (`PlayPageView.tsx` & `GameFrame.tsx`) dirancang agar nyaman di desktop maupun ponsel:

- **Breadcrumb:** Navigasi `flex-wrap` (`Semua Permainan / Kategori / Judul Game`) tanpa luapan horizontal di layar `360px`.
- **Kontainer Permainan (`GameFrame.tsx`):**
  - **Mode Normal Mobile (`< 768px`):** Tinggi proporsional `min-h-[380px] h-[64dvh] max-h-[560px]` (desktop `md:h-[600px]`), dengan `touch-action: manipulation` dan `overscroll-behavior: contain` untuk mencegah *pull-to-refresh* atau scroll halaman tidak sengaja.
  - **Dual-Layer Fullscreen:** Menggabungkan Native Fullscreen API (`requestFullscreen` / `webkitRequestFullscreen`) dan CSS Viewport Overlay (`fixed inset-0 z-[9999] w-screen h-[100dvh] bg-black`) dengan penguncian scroll halaman (`body.game-fullscreen-active`), sehingga perangkat seperti iOS Safari tetap masuk layar penuh 100%.
  - **Landscape Fullscreen:** Tombol khusus **Landscape Fullscreen** dwibahasa (`ID`/`EN`) yang memanggil `screen.orientation.lock("landscape")` (dan `unlock()` saat keluar). Jika orientasi tidak terkunci dan layar masih potret, tampil banner petunjuk rotasi tipis non-emoji tanpa memutar `<iframe>` secara paksa.
  - **Floating Controls Aman Safe-Area:** Saat fullscreen aktif, tombol melayang **Muat Ulang** dan **Keluar** tampil di pojok kanan atas mengikuti `env(safe-area-inset-top)` dan `env(safe-area-inset-right)`.
- **Bilah Kontrol Game:** Tata letak responsif (`flex-col sm:flex-row`, tombol `flex-wrap` dengan area sentuh minimal `40 x 40px`) berisi Favorit, Bagikan, Muat Ulang, Landscape Fullscreen, dan Layar Penuh.
- **Konten Editorial & Sidebar:** Kartu informasi berisi Tentang Permainan + tombol Feedback, Panduan Kendali (Keyboard & Sentuh), Fitur Utama, Tips Strategi, Spesifikasi Teknis, dan FAQ; didampingi sidebar `AdCompanion`, kartu mitra (`w-full max-w-[300px]`), slot iklan horizontal, serta rekomendasi game terkait.

---

## 4. Modal Feedback, Responsivitas & Aksesibilitas

- **Modal Feedback (`FeedbackModal.tsx`):** Mendukung tema terang/gelap (`#292a31` di mode gelap) dan bahasa `ID`/`EN`, terdiri dari 4 kategori pill SVG, rating wajib 1–5 bintang (`>= 40 x 40px`), dropdown game dengan pra-pilih otomatis di `/play/[slug]`, serta pemicu di Navbar, bawah bingkai game, dan Footer tanpa tombol mengambang yang bertabrakan dengan `AdBottomAnchor`.
- **Responsivitas Multi-Viewport:** Seluruh halaman dan 25 game di `public/games/*` distandardisasi dengan `viewport-fit=cover`, handler `orientationchange` -> `resize`, scroll vertikal modal pada layar landscape pendek (`max-height: 500px`), dan target **0 horizontal overflow** pada `360 x 800`, `800 x 360`, `844 x 390`, dan `1920 x 1080`.
- **Aksesibilitas & Data:** Seluruh kontrol dapat dijangkau keyboard dengan indikator fokus jelas; skor tertinggi, riwayat main, dan favorit disimpan lokal di `localStorage` tanpa login wajib; slot Google AdSense (`ca-pub-2185327779136938`) dan `public/ads.txt` terisolasi dari konten inti.

---

## 5. Rute & Lokalisasi

- **Bahasa Antarmuka:** Dwibahasa Indonesia (bawaan) dan Inggris (`teknogame-lang`), disinkronkan ke `<iframe>` game melalui `postMessage` (`LANG_CHANGE`).
- **Base Path:** Menggunakan `NEXT_PUBLIC_BASE_PATH` (bawaan `/games`).
- **Struktur Rute:** `/` (Beranda), `/category/[category]`, `/play/[slug]`, `/about`, `/privacy-policy`, `/terms`, `/contact`, dan `/manage-games` (`noindex`).
