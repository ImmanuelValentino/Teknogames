# Spesifikasi Produk — Tekno Block Blast

## 1. Tujuan & Nilai Pengguna
Tekno Block Blast adalah permainan puzzle balok 8x8 bergaya neon modern tanpa gravitasi yang dapat dimainkan langsung di peramban HP maupun desktop tanpa instalasi dan tanpa login. Pemain menikmati ritme penempatan balok yang adil, kepuasan kombo penghancuran baris dan kolom, dua mode permainan (Classic & Stage), serta keamanan progres melalui penyimpanan otomatis tiap langkah dan kode cadangan luring untuk pindah perangkat.

## 2. Perjalanan Pengguna (User Journey)
1. Pemain membuka Tekno Block Blast dan melihat judul, statistik permanen (Skor Tertinggi, Kombo Terbaik, Stage Tertinggi), pilihan mode (**Classic Mode** dan **Stage Mode**), serta tombol **Lanjutkan Sesi** apabila masih ada sesi aktif tersimpan.
2. Di layar permainan, pemain melihat papan 8x8 di tengah dan 3 balok pilihan di tray bawah. Pemain menyeret balok (atau mengetuk balok lalu mengetuk petak tujuan) ke papan.
3. Saat balok diarahkan di atas papan, bayangan posisi jatuh tampil secara presisi; bila langkah tersebut akan melengkapi satu atau lebih baris/kolom, seluruh baris/kolom tersebut menyala terang sebelum balok dilepas.
4. Setelah balok diletakkan, progres sesi langsung tersimpan otomatis. Baris/kolom penuh hancur menjadi partikel neon, skor bertambah dengan pengganda kombo beruntun, dan teks pujian animasi muncul.
5. Pada Stage Mode, menghancurkan seluruh permata target menaikkan pemain ke Stage berikutnya secara permanen. Bila seluruh balok di tray tidak lagi muat di papan, permainan berakhir dengan ringkasan skor akhir dan opsi main lagi.
6. Kapan saja, pemain dapat membuka panel **Kode Simpan** dari header untuk menyalin kode cadangan progres atau menempelkan kode dari perangkat lain untuk memulihkan statistik dan sesi aktifnya.

## 3. Kebutuhan Fungsional
- **Papan 8x8 & Smart Tray:** 3 balok per ronde dari variasi bentuk standar; minimal 1 balok pada tray baru dijamin memiliki ruang muat apabila papan belum buntu total.
- **Preview & Umpan Balik Visual:** Pratinjau posisi jatuh (*Ghost Snap*), sorotan cahaya baris/kolom yang akan hancur, efek partikel pecahan balok, serta pop-up teks kombo (*GREAT!*, *COMBO x2+*, *UNBELIEVABLE!*, *ALL CLEAR!*).
- **2 Mode Permainan:** Classic Mode (*endless* kejar skor tertinggi) dan Stage Mode (level bertahap dengan target permata khusus yang tersimpan permanen).
- **Kontrol Desktop & Mobile:** Seret-dan-lepas presisi dengan penggeseran visual ke atas saat disentuh jari agar tidak tertutup jempol, ditambah alternatif ketuk-pilih lalu ketuk-letak, tanpa scroll tak sengaja pada layar `360x800` hingga `1920x1080`.
- **Auto-Save & Kode Simpan Luring:** Penyimpanan terpisah antara statistik permanen dan sesi aktif di setiap langkah, pemulihan otomatis saat halaman dimuat ulang, serta modal internal Ekspor/Impor kode simpan dengan validasi ketat dan pesan kesalahan yang ramah.
- **Audio & Kepatuhan Visual:** Efek suara sintetis lokal dengan tombol bisukan, antarmuka bebas emoji, dialog internal tanpa popup bawaan peramban, dan integrasi skor akhir ke portal.

## 4. Kriteria Penerimaan (Acceptance Criteria)
1. Penempatan balok, penghancuran baris/kolom horizontal & vertikal sekaligus, perhitungan kombo, *All Clear*, dan deteksi buntu (*Game Over*) berjalan akurat.
2. Refresh halaman memulihkan papan 8x8, tray, skor, dan progres Stage terakhir tanpa kehilangan langkah.
3. Ekspor kode simpan menghasilkan kode valid yang dapat diimpor ulang untuk memulihkan progres, sedangkan kode rusak/palsu ditolak dengan pesan error ramah tanpa crash.
4. Tampilan pas 1 layar pada `360x800` tanpa *horizontal scroll* dan proporsional pada `1920x1080`, 0 emoji, 0 error konsol, serta lulus kompilasi produksi portal.
