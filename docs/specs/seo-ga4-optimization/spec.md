# Spesifikasi Fitur: Perbaikan SEO Teknis & Tracking GA4 (Audit 25 Nov - 22 Des 2026)

## 1. Latar Belakang & Tujuan
Berdasarkan hasil audit SEO dan analitik portal Teknogames periode 25 November - 22 Desember 2026, ditemukan lima celah utama yang memengaruhi relevansi kata kunci di mesin pencari, kualitas cuplikan hasil pencarian (*snippet*), akurasi data terstruktur, dan keakuratan pelacakan kunjungan serta interaksi pemain:
1. Judul utama (H1) halaman beranda masih bersifat generik sehingga belum merepresentasikan kata kunci utama portal game online gratis tanpa download.
2. Meta description halaman beranda masih menyebut jumlah game lama ("17+ game") yang sudah tidak sesuai dengan katalog aktif, dan beberapa meta description halaman game (seperti Werewolf, Undercover, Tetris, dan game lain) terpotong di tengah kata karena melebihi batas panjang optimal.
3. Data terstruktur halaman game Werewolf masih mencantumkan mode bermain pemain tunggal (*SinglePlayer*), padahal Werewolf adalah permainan multipemain (*MultiPlayer*).
4. Kunjungan ke alamat beranda tanpa garis miring akhir dan dengan garis miring akhir terpecah sebagai dua halaman berbeda di analitik maupun mesin pencari.
5. Interaksi inti pemain (memulai permainan dan menyelesaikan sesi permainan) belum terekam sebagai *key events* khusus di analitik.

## 2. Kebutuhan Fungsional
1. **Judul Utama (H1) Beranda Bermuatan Kata Kunci:**
   - Halaman beranda hanya memiliki tepat 1 judul utama (`H1`).
   - Teks judul utama memuat kata kunci utama: jumlah game aktif yang tersedia, frasa game online gratis tanpa download, dan nama brand Teknogames, tetap selaras dengan tata letak visual hero pada tampilan desktop dan mobile (mendukung bahasa Indonesia dan Inggris).
2. **Meta Description Akurat & Utuh:**
   - Meta description beranda mencerminkan jumlah game aktif terkini secara dinamis (bukan angka statis lama) dengan panjang optimal maksimal 155 karakter.
   - Meta description setiap halaman game dan halaman kategori memiliki panjang maksimal 155 karakter dan tidak pernah terpotong di tengah kata.
3. **Akurasi Data Terstruktur Mode Permainan:**
   - Data terstruktur permainan Werewolf (serta game multipemain lain yang relevan) menyatakan mode permainan *MultiPlayer* (atau kombinasi *SinglePlayer* dan *MultiPlayer* untuk game yang mendukung keduanya).
4. **Konsistensi URL Beranda & Sub-Rute:**
   - Alamat kanonik beranda dan normalisasi alamat di peramban konsisten menggunakan satu bentuk standar sehingga kunjungan tanpa maupun dengan garis miring akhir tercatat sebagai satu halaman yang sama di analitik dan mesin pencari.
5. **Pelacakan Event Interaksi Pemain (Key Events):**
   - Saat pemain membuka dan memuat permainan pada halaman bermain, sistem mengirim event `game_start` dengan atribut identitas game (`game_slug`) dan kategori game (`game_category`).
   - Saat permainan selesai pada game yang mengirimkan sinyal penyelesaian sesi, sistem mengirim event `game_complete` dengan atribut `game_slug`, `game_category`, dan skor akhir bila tersedia.

## 3. Batasan & Kriteria Penerimaan (Acceptance Criteria)
- Tidak ada karakter emoji pada seluruh judul, deskripsi, antarmuka, maupun metadata.
- Konfigurasi monetisasi, file kepemilikan iklan, konfigurasi lingkungan, dan tag analitik utama tetap utuh tanpa diubah identitasnya.
- Seluruh halaman hasil kompilasi statis lolos verifikasi metadata unik, panjang deskripsi maksimal 155 karakter tanpa potongan tengah kata, validitas data terstruktur, konsistensi kanonik, dan bebas error kompilasi.
