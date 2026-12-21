# Spesifikasi Fitur — Game Baru Tekno Fruit Split (Split Buah)

## 1. Tujuan & Latar Belakang
Menghadirkan game kasual/arkade baru berjudul **Tekno Fruit Split** di portal Teknogames yang terinspirasi dari tren memotong buah menjadi dua bagian sama berat (50:50). Game ini dirancang ringan, instan dimainkan tanpa login di layar sentuh ponsel maupun desktop, serta menantang intuisi visual pemain melalui bentuk buah asimetris.

## 2. Target Pengguna & Alur Pengguna
1. Pemain membuka halaman bermain **Tekno Fruit Split**, memilih **Endless Mode** (3 nyawa) atau **Challenge 10 Ronde** (uji akurasi 10 buah beruntun).
2. Sebuah buah acak dengan rotasi tertentu muncul di tengah papan potong beserta target rasio berat (bawaan `50% : 50%`, dan variasi `40% : 60%` atau `30% : 70%` pada ronde lanjutan).
3. Pemain menarik garis potong (*drag-and-release*) melewati buah; garis bidik putus-putus tampil secara real-time saat menarik.
4. Saat dilepas, buah terbelah dengan efek tebasan, percikan jus, dan menampilkan persentase berat kedua potongan hingga 1 desimal (misal `49.6%` vs `50.4%`) beserta peringkat akurasi (**PERFECT**, **GREAT**, **GOOD**, atau **MISS**).
5. Saat permainan berakhir, pemain melihat skor akhir, akurasi terbaik (atau Grade `S / A / B / C` pada Challenge Mode), dapat langsung bermain ulang tanpa memuat ulang halaman, dan skor otomatis dikirim ke papan rekor portal.

## 3. Kebutuhan Fungsional
- **10 Variasi Buah Asimetris:** Semangka, Apel, Pir, Alpukat, Mangga, Pisang, Stroberi, Nanas, Pepaya, dan Jeruk dengan detail kulit, daging, dan biji.
- **Perhitungan Berat Akurat:** Menghitung rasio luas potongan kedua sisi garis potong hingga 1 angka di belakang koma.
- **Sistem Penilaian & Target Dinamis:** Target bawaan `50:50` dengan variasi `40:60` / `30:70` di ronde lebih tinggi; kategori akurasi `<= 1.0%` PERFECT (+100 + bonus combo), `<= 3.0%` GREAT (+70), `<= 6.0%` GOOD (+40), `> 6.0%` MISS (-1 nyawa di Endless).
- **2 Mode Permainan:** Endless Mode (3 nyawa) dan Challenge 10 Ronde (rata-rata akurasi & Grade `S / A / B / C`).
- **Audio & Responsivitas:** Efek suara sintetis dengan tombol Mute/Unmute, kontrol sentuh & mouse mulus di ponsel (`360x800` & `800x360`) maupun desktop (`1920x1080`), serta dwibahasa penuh (`ID` / `EN`) mengikuti toggle portal.
- **Kepatuhan Portal:** Nol emoji, tanpa dependensi eksternal, penyimpanan skor tertinggi lokal, gambar pratinjau katalog, dan perlindungan slot iklan serta SEO.

## 4. Kriteria Penerimaan
- [ ] Seluruh 10 buah tampil jelas, dapat dipotong dengan garis bidik real-time, dan menghasilkan persentase 1 desimal yang akurat.
- [ ] Endless Mode (3 nyawa) dan Challenge 10 Ronde (Grade S/A/B/C) berjalan lengkap dari Start -> Gameplay -> Game Over -> Main Lagi.
- [ ] Toggle bahasa `ID`/`EN` portal langsung memperbarui seluruh teks di dalam game.
- [ ] Thumbnail pratinjau `600x400` (`< 200 KB`) tampil penuh di katalog dan halaman bermain.
- [ ] Uji Chrome headless terisolasi lulus di `360x800` dan `1920x1080` dengan 0 error konsol, 0 overflow, 0 emoji, serta `npm run build` sukses 100%.
