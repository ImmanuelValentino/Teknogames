# Spesifikasi Produk — Tekno Chess

## 1. Tujuan & Nilai Pengguna
Tekno Chess menghadirkan permainan catur klasik bergaya taktis modern langsung di peramban tanpa instalasi dan tanpa kewajiban login. Pemain dapat berlatih melawan komputer di 3 tingkat kesulitan, berduel 2 pemain pada 1 perangkat, atau bertanding daring lintas perangkat menggunakan kode ruangan 6 digit sementara.

## 2. Perjalanan Pengguna (User Journey)
1. Pemain membuka halaman permainan Tekno Chess dan melihat menu utama dengan 3 pilihan mode: **Vs AI**, **2 Pemain Lokal**, dan **Main Online**, serta ringkasan statistik menang/kalah/seri terhadap AI.
2. Pemain memilih pengaturan pertandingan (warna bidak, tingkat kesulitan untuk AI, opsi putar papan otomatis untuk 2 pemain lokal, serta pilihan kontrol waktu: Tanpa Timer, Blitz 3 Menit, atau Rapid 10 Menit).
3. Pada mode Online, Host membuat ruangan baru dan menerima kode 6 angka acak untuk dibagikan; lawan memasukkan kode 6 digit tersebut untuk bergabung langsung ke pertandingan.
4. Selama pertandingan, pemain mengetuk bidak untuk melihat sorotan langkah sah dan target tangkapan, lalu mengetuk petak tujuan. Langkah terakhir, status skak pada Raja, bidak yang termakan, notasi langkah, dan jam catur diperbarui secara langsung.
5. Jika pion mencapai baris akhir, muncul panel pilihan promosi (Menteri, Benteng, Gajah, Kuda). Pada mode Online, pemain dapat menawarkan seri, menyerah, atau mengirim pesan singkat melalui ruang obrolan.
6. Saat pertandingan berakhir (skakmat, seri pat, materi tidak cukup, aturan 50 langkah, pengulangan 3 kali, kehabisan waktu, seri disepakati, atau menyerah), layar hasil menampilkan ringkasan dan opsi main ulang atau kembali ke menu.

## 3. Kebutuhan Fungsional
- **Aturan Catur Penuh:** Validasi langkah legal (Raja sendiri tidak boleh terancam), Rokade sisi Raja & sisi Menteri dengan seluruh syarat sah, tangkapan *En Passant*, promosi pion, deteksi Skakmat, Seri Pat (*Stalemate*), Materi Tidak Cukup, aturan 50 langkah, dan Pengulangan 3 Kali.
- **Mode Vs AI:** Pilihan warna (Putih, Hitam, Acak), 3 tingkat kesulitan (*Easy*, *Tactical*, *Master*) dengan indikator saat AI berpikir, kontrol waktu, serta tombol **Undo Langkah** (mundur satu pasang giliran pemain dan AI).
- **Mode 2 Pemain 1 Perangkat:** Bermain bergantian dengan opsi toggle **Auto-Flip Papan** (memutar papan 180 derajat tiap pergantian giliran) dan kontrol waktu.
- **Mode Online 6 Digit:** Pembuatan dan penggabungan ruangan 6 angka, sinkronisasi papan dan jam waktu nyata, penawaran seri, menyerah, ruang obrolan, pemulihan sesi saat halaman dimuat ulang, serta pembersihan ruangan sementara otomatis setelah permainan selesai.
- **Visual & Audio:** Bidak vektor bergaya Staunton yang kontras dan tajam (tanpa emoji atau simbol teks bidak), antarmuka gelap taktis responsif di layar ponsel sempit hingga desktop lebar, efek suara untuk setiap aksi catur dengan tombol bisukan suara, serta dialog konfirmasi internal tanpa popup bawaan peramban.
- **Statistik & Katalog:** Menyimpan rekor menang/kalah/seri Vs AI di peramban, mengirim skor akhir ke portal, dan menyediakan informasi permainan serta panduan dwibahasa (Indonesia & Inggris).

## 4. Kriteria Penerimaan (Acceptance Criteria)
1. Seluruh aturan khusus catur (rokade, *en passant*, promosi, skak, skakmat, dan seluruh kondisi seri) tervalidasi akurat tanpa bisa melakukan langkah ilegal.
2. Ketiga mode permainan berfungsi penuh dari menu utama hingga akhir pertandingan dan dapat diulang bersih tanpa memuat ulang halaman.
3. Antarmuka bebas emoji, bebas *horizontal scroll* pada lebar layar ponsel `360px` maupun desktop `1920px`, dan bebas error konsol.
4. Mode Online menyinkronkan langkah, jam, obrolan, penawaran seri, dan menyerah antar perangkat secara waktu nyata serta aman saat tab dimuat ulang.
5. Permainan terdaftar pada katalog portal dengan pratinjau visual bersih, panduan dwibahasa, serta lulus pemeriksaan kompilasi produksi.
