# SPECIFICATION (SPEC) — PORTAL PERMAINAN WEB TEKNOGAMES

> **Catatan Ruang Lingkup:** Dokumen ini khusus menjelaskan **Apa** yang dibangun dan **Mengapa** fitur tersebut ada dari perspektif produk, bisnis, dan pengguna. Seluruh detail arsitektur, teknologi, skema data, dan cara implementasi dijelaskan secara terpisah di `plan.md`.

---

## 1. Visi & Tujuan Produk (Why)

**Teknogames** adalah portal permainan web instan yang dirancang untuk menghadirkan hiburan interaktif gratis langsung dari peramban desktop maupun ponsel tanpa proses instalasi atau unduhan aplikasi.

### Tujuan Utama
1. **Akses Instan Tanpa Hambatan:** Pengunjung dapat memilih dan memainkan seluruh katalog permainan secara langsung dengan waktu muat cepat dan tanpa kewajiban membuat akun.
2. **Ramah Mobile & Desktop:** Seluruh tata letak, navigasi, dan kendali permainan dapat diakses dengan nyaman baik menggunakan layar sentuh ponsel berukuran kecil maupun papan ketik dan tetikus desktop.
3. **Privasi Pengguna Terjaga:** Permainan standar berjalan tanpa pengumpulan identitas pribadi; riwayat skor terbaik dan daftar favorit cukup tersimpan secara lokal di perangkat pemain.
4. **Keberlanjutan & Transparansi Penerbit:** Menyediakan ruang penempatan iklan dan informasi mitra teknologi resmi PT Teknotama Prakarsa Mulia yang patuh kebijakan penerbit serta tetap menjaga kenyamanan area bermain.
5. **Dukungan Dwi-Bahasa & Preferensi Visual:** Memberikan pengalaman adaptif dalam bahasa Indonesia dan bahasa Inggris serta pilihan tampilan mode terang atau mode gelap sesuai kenyamanan pengguna.

---

## 2. Target Pengguna & Perjalanan Pengguna (User Journey)

### Profil Pengguna
- **Pemain Kasual & Mobile:** Mencari permainan cepat berdurasi singkat yang langsung bisa dimainkan di waktu senggang tanpa registrasi.
- **Pemain Pesta / Grup (Social Deduction):** Sekelompok teman yang bermain bersama secara tatap muka dalam satu perangkat maupun lintas perangkat melalui kode ruang permainan.
- **Pengelola Katalog (Admin):** Mengatur urutan prioritas tampilan permainan pada halaman utama agar permainan unggulan lebih mudah ditemukan.

### Perjalanan Pengguna Utama
1. **Penemuan:** Pengunjung membuka halaman utama, melihat permainan sorotan utama, memfilter berdasarkan kategori, atau menggunakan pencarian cepat berdasarkan judul/kategori.
2. **Pemilihan & Konteks:** Pengunjung membuka halaman detail permainan untuk melihat gambaran singkat cerita, aturan main, tips strategi, kendali input, serta pertanyaan umum.
3. **Sesi Bermain:** Pengunjung langsung memainkan game di tempat, mengatur audio (bisu/nyala), mengganti mode layar penuh, atau memulai ulang permainan dengan bersih setelah selesai.
4. **Progres & Sosial:** Skor akhir otomatis tercatat pada papan skor pribadi di perangkat pengguna; pemain juga dapat menandai game favorit, membagikan tautan, mencoba fitur Main Acak, atau berpindah ke situs utama Teknotama melalui tautan rujukan resmi pada tab yang sama.

---

## 3. Kebutuhan Fungsional (What)

### 3.1 Identitas, Navigasi & Preferensi Global
- Bilah navigasi atas menampilkan logo portal, akses cepat ke Beranda, daftar Kategori permainan, tombol Main Acak, pintasan ke Papan Skor & Favorit, pencarian, pengalih bahasa (ID/EN), pengalih mode Terang/Gelap, dan tombol menuju situs resmi Teknotama.
- Pada layar ponsel sempit, menu navigasi diringkas ke dalam laci menu lipat agar tidak memicu gulir menyamping.
- Seluruh tautan tombol menuju situs utama Teknotama menyertakan penanda rujukan agar sumber kunjungan tercatat di analitik, dan membuka halaman pada tab yang sama (tidak memaksa membuka tab kosong baru).

### 3.2 Beranda & Katalog Permainan
- **Sorotan Utama (Hero):** Menampilkan dua kartu permainan pilihan bertumpuk yang dapat ditukar posisinya oleh pengguna untuk membuka permainan aktif.
- **Filter Katalog & Grid Permainan:** Menampilkan daftar permainan aktif lintas kategori (Arkade, Petualangan, Teka-teki, Aksi, Santai, Olahraga) dengan sampul pratinjau visual deskriptif.
- **Papan Skor Saya & Favorit Saya:** Menampilkan maksimal 5 rekor skor tertinggi lokal beserta daftar game favorit pribadi pengguna.
- **Informasi Portal & Layanan Mitra:** Menjelaskan profil ringkas portal permainan beserta kartu layanan teknologi mitra resmi.

### 3.3 Halaman Kategori & Halaman Bermain
- **Halaman Kategori:** Menampilkan judul kategori, paragraf pengantar yang menjelaskan karakteristik genre kategori tersebut, dan seluruh daftar game di dalamnya.
- **Halaman Bermain:**
  - Menyajikan area bermain utama yang responsif dengan bilah kendali (layar penuh, muat ulang permainan, simpan favorit, bagikan tautan).
  - Menyajikan konten editorial unik per permainan (ringkasan cerita/latar, panduan mekanik, tips strategi, panduan kendali, dan daftar tanya-jawab khusus game tersebut).
  - Menampilkan rekomendasi permainan terkait di bagian bawah halaman.

### 3.4 Mode Permainan Pesta Multipemain (Werewolf & Undercover)
- Mendukung permainan lokal bergiliran pada 1 perangkat (*Pass-and-Play*) dengan layar transisi anti-intip serta mode daring lintas perangkat dengan kode ruang 6 digit.
- Pengelolaan lobi oleh Host: pembatasan jumlah pemain maksimal, pengaturan peran/kategori kata, tombol mulai permainan, penyalinan kode ruang, dan pengusiran pemain yang mengganggu.
- Alur ronde permainan mencakup pembagian peran/kata rahasia dengan tombol sembunyikan kata, fase petunjuk/aksi berbatas waktu, diskusi & obrolan ruang (terpisah antara pemain hidup dan penonton yang gugur), pemungutan suara rahasia dengan peringatan 10 detik terakhir untuk pemain yang belum memilih, layar hasil suara, serta penentuan pemenang.
- Perlindungan sesi: pencegahan duplikasi ruang/pemain saat tombol diklik berulang, pemulihan sesi saat halaman dimuat ulang, pembersihan pemain keluar agar permainan tidak macet, dan jaminan ketikan pemain aktif (termasuk tebakan akhir Mr. White) tidak terhapus sebelum waktu habis.

### 3.5 Panel Manajemen Katalog & Halaman Kepercayaan Publik
- **Panel Pengelola:** Dilindungi verifikasi sandi pengelola untuk menyusun ulang urutan prioritas permainan pada beranda tanpa masuk ke indeks mesin pencari.
- **Halaman Kepercayaan Publik:** Menyediakan halaman Tentang Kami, Kebijakan Privasi (termasuk pengungkapan penggunaan cookie iklan dan analitik), Syarat & Ketentuan, serta Kontak resmi (`admin@teknotama.com`).

---

## 4. Kriteria Penerimaan Terukur (Acceptance Criteria)

1. **Kenyamanan Tampilan & Bebas Emoji:** Seluruh antarmuka web dan game memiliki 0 karakter emoji, kontras terbaca pada mode terang maupun gelap, serta 0 gulir horizontal pada lebar layar `360px` dan `1920px`.
2. **Integritas Permainan:** Setiap permainan pada katalog memiliki gambar pratinjau yang termuat penuh, kontrol berfungsi di desktop dan layar sentuh, mendukung siklus Mulai -> Bermain -> Berakhir -> Main Ulang secara bersih, dan mencatat skor tertinggi di perangkat.
3. **Stabilitas Multipemain:** Dalam pengujian 5 pemain bersamaan secara daring, seluruh pemain dapat masuk lobi yang sama, menerima peran, mengetik petunjuk dan tebakan akhir (termasuk Mr. White) tanpa terhapus, serta melewati fase voting tanpa ada giliran atau ronde yang terlewati sebelum waktunya atau sebelum pemain aktif selesai memilih.
4. **Kualitas Pencarian & Transparansi:** Setiap halaman publik memiliki judul, deskripsi, tautan kanonik unik dan deskripsi gambar alternatif; halaman pengelola serta halaman game mentah tidak masuk ke indeks mesin pencari; seluruh halaman kepercayaan publik terhubung permanen di kaki halaman; dan pelacakan analitik serta penanda rujukan menuju situs induk terpasang utuh.
