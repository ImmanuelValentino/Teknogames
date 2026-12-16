# Spesifikasi Fitur — Responsivitas Mobile & Landscape Fullscreen

## 1. Tujuan & Latar Belakang
Banyak permainan di portal Teknogames membutuhkan ruang horizontal luas agar kontrol, arena, dan teks terbaca nyaman di layar ponsel. Pada mode potret standar, bingkai permainan di ponsel terasa sempit, sementara sebagian peramban seluler (seperti iOS Safari) tidak mendukung mode layar penuh standar untuk elemen permainan. Fitur ini menghadirkan pengalaman bermain layar penuh yang stabil di semua perangkat ponsel, dukungan mode mendatar (Landscape Fullscreen), serta penyesuaian tata letak halaman bermain dan seluruh game agar nyaman di orientasi potret maupun mendatar.

## 2. Target Pengguna & Alur Pengguna (User Journey)
1. Pengguna membuka halaman bermain di ponsel pada orientasi potret dan melihat bingkai permainan dengan tinggi proporsional serta bilah tombol kontrol yang rapi tanpa geseran layar ke samping.
2. Pengguna menekan tombol **Landscape Fullscreen** (atau tombol **Layar Penuh** pada game yang disarankan mendatar):
   - Layar permainan langsung memenuhi seluruh layar perangkat tanpa terhalang bilah navigasi atau iklan bawah.
   - Jika perangkat mengizinkan, orientasi layar otomatis berpindah ke posisi mendatar.
   - Jika perangkat menolak kunci orientasi dan layar masih tegak (potret), muncul petunjuk tipis di layar agar pengguna memutar ponsel ke posisi mendatar; petunjuk tersebut hilang otomatis setelah ponsel diputar atau saat tombol tutup ditekan.
3. Di dalam mode layar penuh, pengguna melihat tombol melayang ringkas di pojok kanan atas yang aman dari lekukan kamera ponsel (*notch*) untuk keluar dari layar penuh atau memuat ulang permainan kapan saja.
4. Saat pengguna keluar dari layar penuh (melalui tombol Keluar, tombol Escape, atau gestur sistem), tampilan halaman dan gulir halaman kembali normal secara bersih.
5. Di dalam seluruh game katalog, area permainan otomatis menyesuaikan ukuran saat beralih antara potret dan mendatar, dan layar menu atau jendela dialog di dalam game tetap dapat digulir secara vertikal pada layar mendatar yang pendek sehingga tombol Mulai tidak terpotong.

## 3. Kebutuhan Fungsional
- **Layar Penuh Ganda:** Mendukung layar penuh bawaan peramban sekaligus tampilan layar penuh berbasis viewport sebagai cadangan untuk perangkat yang tidak mendukung layar penuh bawaan.
- **Mode Mendatar (Landscape Fullscreen):** Menandai game yang membutuhkan area horizontal luas, menyediakan tombol khusus Landscape Fullscreen dwibahasa (Indonesia & Inggris), mencoba mengunci orientasi mendatar, dan menampilkan petunjuk rotasi non-invasif jika layar masih potret tanpa memutar paksa area sentuh.
- **Kontrol Melayang Aman Notch:** Menyediakan tombol Keluar Fullscreen dan Muat Ulang di pojok kanan atas saat layar penuh aktif dengan jarak aman dari area notch perangkat.
- **Responsivitas Halaman Bermain Mobile:** Menjaga proporsi tinggi bingkai permainan di layar sempit, mencegah geseran tidak sengaja (seperti tarik-untuk-muat-ulang), serta menyusun tombol kontrol dengan area sentuh minimal 40x40 piksel dan 0 luapan horizontal pada lebar 360 piksel.
- **Kesesuaian Viewport Seluruh Game:** Memastikan seluruh 25 game aktif menyesuaikan ukuran layar secara dinamis saat rotasi orientasi dan menjaga menu/modal tetap dapat digulir pada layar mendatar pendek.
- **Kepatuhan Portal:** Nol karakter emoji pada seluruh antarmuka, mempertahankan slot iklan dan pengiriman skor/bahasa antara portal dan game.

## 4. Kriteria Penerimaan (Acceptance Criteria)
- [ ] Masuk dan keluar mode Fullscreen serta Landscape Fullscreen berfungsi bersih di desktop dan simulasi ponsel (termasuk pemulihan gulir halaman).
- [ ] Petunjuk rotasi muncul saat Landscape Fullscreen aktif di orientasi potret dan otomatis hilang di orientasi mendatar atau saat ditutup.
- [ ] Halaman bermain memiliki 0 luapan horizontal pada lebar 360x800, 800x360, 844x390, dan 1920x1080.
- [ ] Seluruh 25 game memiliki konfigurasi viewport seragam, responsif terhadap perubahan orientasi, dan menu tetap dapat diakses pada tinggi 360 piksel.
- [ ] Nol error konsol, nol emoji, slot iklan utuh, dan seluruh build statis berhasil tanpa error.
