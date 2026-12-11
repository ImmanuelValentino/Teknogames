# Spec: Fitur Feedback Pengguna & Laporan Bug Portal

> **Ruang Lingkup:** Dokumen ini menjelaskan tujuan, perjalanan pengguna, kebutuhan fungsional, dan kriteria penerimaan fitur **Kirim Feedback / Lapor Bug** pada portal Teknogames tanpa mencantumkan detail implementasi teknis.

---

## 1. Tujuan (Why)
Memberikan saluran cepat dan terstruktur bagi pemain untuk melaporkan bug, mengajukan permintaan game baru, menyampaikan saran fitur, serta menilai kepuasan bermain secara langsung dari halaman mana pun tanpa harus meninggalkan portal atau membuat akun terlebih dahulu.

---

## 2. Perjalanan Pengguna (User Journey)
1. Pemain menemukan bug, ingin merekomendasikan game baru, atau memberi masukan saat menjelajahi beranda, bermain di halaman permainan, atau melihat bagian kaki halaman.
2. Pemain menekan tombol pemicu yang tersedia di bilah navigasi atas, tombol sekunder di bawah area permainan, atau tautan di kaki halaman (tanpa tombol mengambang di sudut bawah layar agar tidak menghalangi area iklan maupun konten).
3. Dialog formulir terbuka dengan kategori, rating kepuasan 1–5 bintang, pilihan game terkait (otomatis memilih game yang sedang dimainkan bila dibuka dari halaman permainan), kotak pesan, serta kontak opsional.
4. Pemain memilih kategori, wajib memberikan rating 1–5 bintang, mengisi pesan, lalu menekan tombol kirim.
5. Formulir memvalidasi masukan, mengunci tombol kirim selama pengiriman berlangsung, lalu menampilkan konfirmasi berhasil atau pesan kesalahan ramah dengan opsi coba lagi.

---

## 3. Kebutuhan Fungsional (What)
1. **Kategori Masukan (Wajib):** 4 pilihan kategori dengan ikon visual bersih:
   - Lapor Bug / Report Bug
   - Request Game / Request Game
   - Saran Fitur / Feature Suggestion
   - Lainnya / Other
2. **Rating Kepuasan (Wajib):** Pemilih interaktif 1 hingga 5 bintang dengan label deskriptif dinamis (`1/5 - Kurang` hingga `5/5 - Sangat Bagus`). Pengiriman ditolak dengan pesan validasi jelas bila bintang belum dipilih.
3. **Game Terkait (Opsional):** Daftar seluruh permainan aktif di portal beserta opsi bawaan "Website / Portal Umum"; otomatis terpilih sesuai permainan yang sedang dibuka saat dipicu dari halaman bermain.
4. **Pesan / Detail (Wajib):** Kolom teks hingga 1000 karakter dilengkapi penghitung karakter berjalan dan teks petunjuk (*placeholder*) yang menyesuaikan kategori terpilih.
5. **Nama atau Email (Opsional):** Satu kolom opsional bagi pengguna yang bersedia dihubungi kembali.
6. **Konteks Otomatis & Perlindungan Spam:** Pengiriman menyertakan subjek terformat rapi (kategori, nama game, dan skor rating), tautan halaman aktif, ukuran layar/tipe perangkat, bahasa aktif, serta perlindungan anti-spam tersembunyi.
7. **Dwibahasa, Tema & Responsivitas:** Seluruh teks mendukung bahasa Indonesia dan Inggris, selaras dengan mode Terang dan Gelap, bebas karakter emoji, serta nyaman digunakan di ponsel (`360x800`) tanpa gulir menyamping.

---

## 4. Kriteria Penerimaan (Acceptance Criteria)
- Formulir tidak dapat dikirim sebelum kategori, rating (minimal 1 bintang), dan pesan terisi.
- Jika kunci layanan pengiriman belum terpasang, pengguna menerima pesan ramah di antarmuka tanpa halaman crash.
- Tombol pemicu tersedia di navigasi atas (desktop & menu lipat mobile), bawah area permainan, dan kaki halaman tanpa tombol mengambang yang bertabrakan dengan iklan bawah.
- Pada viewport `360x800` dan `1920x1080` dalam mode Terang/Gelap serta bahasa ID/EN, dialog tampil utuh, bintang mudah diketuk (`>= 40x40px`), kategori tersusun rapi (`2x2` di mobile), 0 gulir horizontal, 0 error konsol, dan 0 emoji.
