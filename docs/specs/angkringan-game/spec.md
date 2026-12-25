# Spesifikasi Fitur — Integrasi Game Angkringan Game

## 1. Tujuan & Latar Belakang
Pengguna menambahkan proyek game baru pada repositori bernama `Angkringan-Game-main` dan meminta agar game tersebut tersedia sebagai entri game terpisah di halaman katalog Teknogames (berdampingan dengan `Night Market Defender`). Versi ini membawa pembaruan autentikasi akun lokal ber-password pada perangkat pemain serta perbaikan proporsi layar permainan agar tampil proporsional di browser.

## 2. Target Pengguna & Alur Pengguna (User Journey)
1. Pemain mengunjungi Beranda atau halaman kategori Aksi di Teknogames dan melihat kartu game **Angkringan Game: Penjaga Pasar Malam** beserta gambar pratinjau.
2. Pemain mengklik kartu game untuk membuka halaman bermain khusus.
3. Pemain dapat membaca deskripsi, panduan kontrol, informasi editorial, dan FAQ dalam bahasa Indonesia maupun Inggris.
4. Pemain memulai permainan langsung di dalam bingkai permainan, membuat akun lokal atau masuk dengan username dan password (minimal 6 karakter), memilih salah satu dari 4 karakter penjaga, lalu mempertahankan gerobak angkringan dari gelombang makhluk mistis Nusantara sambil membeli peningkatan kuliner lokal.
5. Progres akun dan skor tersimpan otomatis di perangkat pemain tanpa memerlukan server eksternal.

## 3. Kebutuhan Fungsional
- **Entri Katalog Mandiri:** Game tampil di Beranda, kategori Aksi, pencarian, fitur Main Acak, dan halaman bermain sendiri tanpa menimpa game lain.
- **Mode Luring Browser:** Game berjalan penuh di browser tanpa server backend; pendaftaran dan login akun divalidasi secara lokal di perangkat pemain.
- **Tampilan Proporsional:** Area permainan menyesuaikan rasio layar secara otomatis saat dimuat di browser.
- **Dukungan Dwibahasa:** Deskripsi katalog, panduan kontrol, cerita ringkas, tips bermain, dan FAQ tersedia dalam bahasa Indonesia dan Inggris.
- **Kepatuhan Kebijakan Portal:** Nol emoji pada seluruh teks UI, katalog, dan metadata; halaman dapat ditemukan mesin pencari dengan metadata unik sementara file game mentah di dalam bingkai tidak mengkanibalisasi pencarian.

## 4. Kriteria Penerimaan (Acceptance Criteria)
- [ ] Halaman bermain khusus dapat diakses dan memuat permainan tanpa error 404.
- [ ] Gambar pratinjau tampil penuh dan tajam pada kartu katalog serta halaman bermain.
- [ ] Game terdaftar pada kategori Aksi, pencarian katalog, dan sitemap portal.
- [ ] Seluruh halaman statis berhasil dikompilasi tanpa error dan tanpa merusak konfigurasi iklan atau analitik portal.
