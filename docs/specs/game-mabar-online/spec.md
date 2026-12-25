# Spesifikasi Fitur: Kategori Game Mabar Online & Tab Baru Tautan Header

## 1. Latar Belakang & Tujuan Pengguna
Berdasarkan hasil audit SEO dan data analitik portal Teknogames, minat pengunjung tertinggi berada pada permainan main bareng (party / multiplayer games). Saat ini, permainan main bareng tersebar di beberapa kategori umum sehingga belum memiliki halaman kategori khusus yang mudah ditemukan pengunjung maupun mesin pencari untuk kata kunci seputar game mabar online.

Selain itu, tombol tautan menuju situs utama Teknotama di kanan atas header saat ini membuka halaman di tab yang sama, sehingga menggantikan sesi bermain pengguna di Teknogames.

## 2. Keputusan Cakupan (Tervalidasi)
- **Slug URL Kategori:** `/category/game-mabar-online`
- **Label Kategori:** `Game Mabar Online` (ID) / `Online Multiplayer` (EN)
- **Daftar Game:** `Werewolf: Malam & Desa`, `Undercover: Classified Dossier`, `CAHIK: Cindaku Arena`, `Garuda Penalty: Adu Penalti Nusantara`, dan `Smash Badminton: Istora Clash`.
- **Perilaku Katalog:** Kelima game tersebut tampil di kategori **Game Mabar Online** sekaligus **tetap tampil di kategori asalnya** (Santai, Aksi, Olahraga).
- **Tautan Header Teknotama:** Tetap menggunakan URL rujukan Teknotama yang ada, namun dibuka di tab baru agar halaman Teknogames tidak tertutup.

## 3. Alur Pengguna (User Journey)
1. **Menjelajahi Kategori Game Mabar Online:**
   - Pengguna melihat opsi **Game Mabar Online** pada dropdown kategori header, menu mobile, filter katalog beranda, dan footer.
   - Saat memilih kategori di beranda, katalog langsung memfilter dan menampilkan 5 game mabar tersebut.
   - Saat mengakses halaman kategori `/category/game-mabar-online`, pengguna melihat judul kategori, deskripsi pengantar, 5 kartu game mabar, dan artikel editorial pengantar dwibahasa (ID/EN).
2. **Membuka Situs Utama Teknotama dari Header:**
   - Pengguna mengklik tombol `teknotama.com` di kanan atas header (desktop) atau tombol kunjungan Teknotama di menu mobile.
   - Situs Teknotama terbuka di tab browser baru sementara tab Teknogames tetap terbuka.

## 4. Kebutuhan Fungsional
- Kategori **Game Mabar Online** hadir di seluruh navigasi kategori dan filter katalog beranda.
- Halaman `/category/game-mabar-online` memiliki metadata SEO unik (title tanpa kata ganda, description <= 158 karakter, canonical, Open Graph, Twitter Card) serta structured data `CollectionPage` dan `BreadcrumbList`.
- URL `/category/game-mabar-online` otomatis masuk ke peta situs (sitemap).
- Ikon kategori memakai ikon vektor SVG (tanpa emoji) yang mendukung tema terang dan gelap.
- Tautan Teknotama di header (desktop dan mobile) terbuka di tab baru dengan atribut keamanan tautan standar.

## 5. Kriteria Penerimaan (Acceptance Criteria)
- [ ] Kategori **Game Mabar Online** tampil di dropdown header, menu mobile, filter katalog beranda, dan footer.
- [ ] Filter katalog beranda dan halaman `/category/game-mabar-online` menampilkan tepat 5 game: Werewolf, Undercover, CAHIK, Garuda Penalty, dan Smash Badminton.
- [ ] Kelima game tersebut tetap muncul di kategori asalnya masing-masing (`Santai`, `Aksi`, `Olahraga`).
- [ ] Metadata SEO, JSON-LD, dan sitemap hasil build memuat `/category/game-mabar-online` secara valid tanpa duplikasi kata pada judul.
- [ ] Tombol `teknotama.com` di header (desktop dan mobile) memakai `target="_blank"` dan `rel="noopener noreferrer"`.
- [ ] Bebas emoji, proteksi AdSense/GA4 utuh, dan `npm run build` lulus tanpa error.
