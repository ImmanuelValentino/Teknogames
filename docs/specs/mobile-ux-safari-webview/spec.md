# Spesifikasi Fitur: Perbaikan Mobile UX & Kompatibilitas Safari iOS / In-App Webview

## 1. Latar Belakang & Tujuan
Berdasarkan temuan audit pengalaman mobile dan data analitik GA4 lintas peramban, terdapat dua masalah utama yang menurunkan kenyamanan bermain di perangkat seluler serta tingkat keterlibatan pengguna non-Chrome:
1. Pada perangkat seluler (viewport `390x844` dan layar kecil lainnya), kontainer permainan yang terlalu pendek membuat tata letak Tekno Tetris saling bertumpuk (kotak antrean blok berikutnya menutupi tombol audio dan jeda, kotak kombo tertimpa tombol putar 180 derajat, dan papan permainan menyusut terlalu kecil), sementara layar awal hanya menampilkan panduan papan ketik.
2. Tingkat keterlibatan pada Safari iOS (45,83%) dan In-App Webview (0%) jauh di bawah Chrome, serta sesi rata-rata Tekno Memory sangat singkat (14 detik) akibat benturan tata letak HUD di layar pendek, kegagalan penyimpanan lokal pada Webview yang membatasi akses penyimpanan, perilaku tinggi viewport dinamis, kunci audio peramban, dan ketiadaan mode layar penuh cadangan di Safari iOS.

## 2. Kebutuhan Fungsional
1. **Tata Letak Mobile Responsif untuk Tekno Tetris:**
   - Kontainer permainan pada perangkat seluler menyediakan tinggi vertikal yang memadai tanpa merusak tampilan desktop maupun Chrome mobile.
   - Tidak ada satu pun elemen HUD, kolom samping, tombol aksi atas, papan permainan, maupun tombol kontrol sentuh yang saling menumpuk atau terpotong pada viewport `390x844` maupun layar HP kecil (`360x800`).
   - Papan permainan memiliki ukuran proporsional dan nyaman dimainkan di layar sentuh.
   - Layar awal Tekno Tetris secara otomatis menampilkan panduan kontrol sentuh pada perangkat layar sentuh/mobile, dan panduan papan ketik pada desktop.
2. **Kompatibilitas Safari iOS & In-App Webview:**
   - Mode layar penuh tetap berfungsi pada Safari iOS dan Webview melalui tampilan layar penuh berbasis kontainer halaman apabila API layar penuh bawaan tidak didukung.
   - Seluruh akses penyimpanan lokal dan inisialisasi audio aman dari pengecualian peramban sehingga permainan tidak pernah gagal dimuat atau macet di In-App Webview.
   - Tinggi layar menggunakan satuan viewport dinamis agar tidak terpotong oleh bilah alamat bergerak di Safari iOS, serta mencegah gulir tidak sengaja (*overscroll* / *pull-to-refresh*) saat pemain menggeser jari di papan permainan.
   - Interaksi sentuh pada Tekno Memory dan Tekno Tetris responsif tanpa jeda sentuh, bebas bug tampilan kartu menghilang saat berputar di Safari iOS, dan bebas tabrakan antara HUD dan grid kartu di layar seluler.

## 3. Batasan & Kriteria Penerimaan (Acceptance Criteria)
- Bebas karakter emoji pada seluruh tampilan dan kode.
- Slot iklan AdSense, tag analitik GA4, file kepemilikan iklan, dan konfigurasi lingkungan tetap utuh.
- Teruji secara visual dan DOM pada viewport mobile `390x844` menggunakan instance peramban terisolasi dengan 0 tumpang tindih elemen, 0 horizontal overflow, dan 0 error konsol/halaman.
- Kompilasi produksi lulus tanpa error.
