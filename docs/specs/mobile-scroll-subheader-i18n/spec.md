# Spesifikasi Fitur — Perbaikan Scroll Mobile, Standarisasi Subheader & Konsistensi Bahasa (ID/EN)

## 1. Tujuan & Latar Belakang
Pada pengujian penggunaan seluler dan lintas bahasa di portal Teknogames ditemukan tiga kendala utama pengalaman pengguna:
1. Pada layar ponsel (`360x800`), menu pengaturan game tertentu (khususnya `tekno-chess`) terpotong di bagian bawah dan tidak dapat digulir sehingga tombol Mulai tidak terjangkau.
2. Tampilan subheader dan breadcrumb antar-halaman bermain serta header internal game belum seragam dan sebagian memakan ruang vertikal terlalu besar di layar ponsel.
3. Saat pengguna memilih Bahasa Indonesia (`ID`) atau Bahasa Inggris (`EN`), masih terdapat teks campur aduk pada tombol portal (misalnya `Landscape Fullscreen` di mode `ID`) maupun pada header, subheader, tingkat kesulitan, dan tombol di dalam game.

## 2. Target Pengguna & Alur Pengguna
1. Pengguna ponsel (`360x800`) membuka halaman bermain game apa pun termasuk `Tekno Chess`, dapat menggulir seluruh menu pengaturan dengan lancar, dan langsung menjangkau tombol Mulai tanpa terpotong.
2. Pengguna berpindah antar halaman bermain dan selalu melihat breadcrumb navigasi serta bilah judul dan kategori yang konsisten di bawah bingkai permainan, sementara header internal game tampil ringkas.
3. Pengguna mengganti toggle bahasa portal antara `ID` dan `EN`; seluruh teks UI portal (breadcrumb, bilah kontrol, tombol Layar Penuh Lanskap) dan teks antarmuka di dalam game dwibahasa (`Tekno Chess`, `Undercover`, `Werewolf`, `Tekno Block Blast`, dll.) berubah serentak tanpa bahasa campur aduk.

## 3. Kebutuhan Fungsional
- **Scroll Mobile Tanpa Terpotong:** Menu pengaturan dan lobi di `Tekno Chess` serta layar menu/overlay pada seluruh game katalog dapat digulir vertikal secara mulus pada layar ponsel `360x800` maupun lanskap pendek, dengan tombol Mulai selalu mudah dijangkau.
- **Standarisasi Subheader & Breadcrumb:** Breadcrumb navigasi dan bilah informasi bawah bingkai tampil konsisten di seluruh halaman bermain; header internal game tetap ringkas pada layar ponsel.
- **Konsistensi Bahasa Penuh (ID/EN):** Mode `ID` menampilkan seluruh label dalam Bahasa Indonesia (`Layar Penuh Lanskap`, `Mudah / Taktis / Master`, `Putih / Hitam / Acak`, `Papan Taktis`), dan mode `EN` menampilkan seluruh label dalam Bahasa Inggris secara konsisten mengikuti toggle bahasa portal.
- **Kepatuhan Portal:** Nol emoji, slot iklan dan komunikasi skor/bahasa tetap utuh.

## 4. Kriteria Penerimaan
- [ ] Pada `360x800`, menu `Tekno Chess` dapat digulir penuh hingga tombol Mulai (`Mulai Lawan AI` / `Start Vs AI`) terlihat dan dapat diklik.
- [ ] Tidak ada halaman menu/lobby game lain yang terkunci atau gagal digulir pada `360x800`.
- [ ] Breadcrumb dan bilah subheader portal tampil seragam di semua halaman bermain.
- [ ] Perpindahan toggle `ID` <-> `EN` mengubah tombol `Layar Penuh Lanskap` / `Landscape Fullscreen` serta seluruh label opsi dan header internal `Tekno Chess` & `Undercover` secara konsisten tanpa bahasa campur aduk.
- [ ] Pengujian browser headless terisolasi lulus di `360x800` dan `1920x1080` dengan 0 error konsol dan 0 emoji.
