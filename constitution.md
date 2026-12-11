# CONSTITUTION — ATURAN MAIN & PRINSIP MUTLAK PROYEK TEKNOGAMES

> **Status:** Aktif — Sumber Kebenaran Mutlak (Non-Negotiable Rules)  
> **Lingkup:** Seluruh kontributor dan AI Coding Assistant di repositori Teknogames (`game/`)

Dokumen ini menetapkan prinsip yang tidak dapat ditawar dan berlaku untuk setiap perubahan kode, game, konten, maupun konfigurasi di repositori ini.

---

## 1. Prinsip Kualitas Kode & Desain
- **Sederhana & Tepat Sasaran:** Tulis solusi minimal yang menyelesaikan masalah sepenuhnya tanpa *over-engineering* atau abstraksi yang tidak dibutuhkan (prinsip `ponytail`).
- **Tanpa Duplikasi (DRY):** Logika yang berulang wajib diekstrak ke helper/konstanta bersama.
- **Fungsi Tunggal & Terbaca:** Jaga fungsi tetap ringkas dengan *early return*; tangani varian data secara seragam melalui pemetaan atau konfigurasi, bukan cabang `if/else` berulang.
- **Integritas Komentar:** Pertahankan komentar dan docstring yang sudah ada selama tidak terkait langsung dengan bagian yang diubah.

---

## 2. Kebijakan Zero-Emoji & Gaya Komunikasi
- **Zero-Emoji Policy (MUTLAK):** Dilarang keras menggunakan karakter emoji pada antarmuka website, katalog game, tombol, judul, konten halaman, metadata SEO, di dalam kode game, log, maupun balasan chat. Gunakan komponen SVG (`lucide-react` di portal web atau ikon vektor inline di dalam game HTML5).
- **Bahasa & Ringkas:** Balasan di chat menggunakan bahasa Indonesia teknis yang lugas, langsung pada inti perubahan, berkas terdampak, dan status build (maksimal 3–5 poin ringkas).

---

## 3. Proteksi Aset Sensitif, Monetisasi & Blacklist Konten
- **File & Konfigurasi Terproteksi:** Dilarang keras menghapus, memindahkan, atau merusak:
  - File variabel lingkungan (`.env`, `.env.local`, `.env.production`, `.env.example`).
  - File `public/ads.txt` dan seluruh identitas penerbit di dalamnya.
  - Seluruh komponen dan skrip iklan Google AdSense (`ca-pub-2185327779136938`, `GoogleAdSlot`, `AdCompanion`, `AdBottomAnchor`, `AdNativeTile`, `AdSkyscraper`) maupun skrip pelacakan analitik resmi portal (`G-BB3GKDLTSQ`).
- **Larangan Game Blacklist (MUTLAK):** Sesuai `game-guide.md` bagian 9, dilarang keras membuat, memodifikasi, menyarankan, atau memulihkan game bertema "batik" maupun konsep serupa (termasuk `batik-flow`, `batik-canting`), serta dilarang memunculkan kembali game yang telah dihapus permanen (seperti `lembah-bromo`).

---

## 4. Kepatuhan Dokumen Referensi Lintas Domain
- **Pembuatan / Modifikasi Game:** Agent **WAJIB** membaca dan mematuhi `game-guide.md` terlebih dahulu sebelum menulis kode game apa pun (arsitektur *single-file HTML5* mandiri tanpa CDN eksternal kecuali pengecualian terstruktur, ukuran thumbnail preview, integrasi katalog, dan self-audit gate).
- **Perubahan Halaman, Rute, & Metadata:** Agent **WAJIB** membaca dan mematuhi `SEO.md` (metadata unik per rute, canonical non-`www`, JSON-LD valid tanpa `aggregateRating` palsu, `noindex` untuk admin/iframe, dan verifikasi `out/`).
- **Konsistensi UI & Tema:** Agent **WAJIB** merujuk `Design.md` untuk token tema terang/gelap, susunan halaman, dan pola responsivitas.

---

## 5. Aturan Pengujian Browser (Isolasi Instance Chrome Baru)
- Setiap pengujian otomatis atau pemeriksaan visual di browser **WAJIB** menggunakan instance browser terisolasi yang terpisah (misalnya mode `headless` atau profil sementara `--user-data-dir=...` dengan port debugging terpisah).
- **Dilarang Mengganggu Browser Pengguna:** Dilarang membuka tab, me-reload, mengontrol, atau menutup jendela browser utama yang sedang dipakai pengguna.

---

## 6. Guardrails Eksekusi Agen AI
1. **Read Before Write:** Wajib membaca dokumen terkait dan bagian file target sebelum mengubah apa pun.
2. **Zero Scope Creep:** Eksekusi hanya perubahan yang disepakati pada `spec.md`, `plan.md`, dan `tasks.md`; jangan menyentuh modul di luar cakupan tanpa konfirmasi pengguna.
3. **No Fake Completion:** Dilarang meninggalkan `TODO`, fungsi kosong, tautan/gambar rusak (`404`), atau mengklaim tes/build berhasil jika belum dijalankan ulang setelah penyuntingan terakhir.
4. **3-Strike Circuit Breaker:** Jika perbaikan terhadap satu bug yang sama gagal hingga 3 kali berturut-turut, hentikan perubahan berulang, tinjau ulang asumsi akar masalah dari awal, atau laporkan hambatan spesifik kepada pengguna.

---

## 7. Kewajiban Pasca-Implementasi (Mandatory Release Gate)
Sebelum menyatakan pekerjaan selesai, seluruh langkah berikut **WAJIB** dijalankan:
1. **Catatan Rilis SemVer:** Perbarui `UPDATE.md` (parent) dan `game/UPDATE.md` (`UPDATE.md` di root repo `game/`) mengikuti format `MAJOR.MINOR.PATCH`.
2. **Laporan Audit Detail:** Tambahkan entri terbaru di bagian paling atas `laporan.md` dengan format standar (`YYYY-MM-DD HH:MM`, Kategori, Kondisi Sebelum, Perubahan Sesudah, Masalah yang Ditemukan, Penyelesaian, File Terdampak).
3. **Log Game:** Jika ada penambahan, pembaruan, atau penghapusan game, perbarui `game-log.md` di bagian paling atas.
4. **Verifikasi Build:** Jalankan `npm run build` (`next build --webpack`) dan pastikan bebas error TypeScript, ESLint, dan static export menghasilkan output di folder `out/`.
5. **Mandatory Git Commit:** Jalankan `git add .` dan `git commit -m "<tipe>: <deskripsi singkat>"` dengan konvensi pesan commit standar (`feat:`, `fix:`, `docs:`, `chore:`).
