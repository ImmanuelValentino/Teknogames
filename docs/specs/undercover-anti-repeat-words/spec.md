# Spesifikasi Fitur — Anti-Repeat Word History pada Undercover

## 1. Tujuan & Latar Belakang
Pada game **Undercover**, pemilihan kata sebelumnya bersifat acak murni tanpa mengingat kata yang sudah dimainkan. Akibatnya, saat bermain beberapa ronde berturut-turut di mode Offline maupun Online, pasangan kata yang sama dapat muncul berulang dan mengurangi keseruan permainan deduksi. Fitur ini melacak riwayat pasangan kata yang sudah terpakai sehingga kata yang sama tidak muncul kembali sampai seluruh daftar kata pada kategori tersebut selesai dimainkan.

## 2. Alur Pengguna
1. Host atau pemain membuka pengaturan Lobi (Online maupun Offline), memilih kategori kata, dan langsung melihat indikator jumlah kata baru yang masih tersisa (misal: `Sisa Kata: 48/64`).
2. Setiap kali permainan dimulai, sistem hanya memilih pasangan kata yang belum pernah dipakai sebelumnya dan mencatatnya ke riwayat kata terpakai.
3. Pada ronde berikutnya (baik rematch di room yang sama, membuat room baru, maupun bermain beruntun di 1 perangkat pada mode Offline), pasangan kata yang sudah dipakai tidak akan muncul lagi.
4. Ketika seluruh pasangan kata pada kategori yang dipilih sudah habis dimainkan (100% terpakai), sistem otomatis mengatur ulang riwayat kata khusus untuk kategori tersebut, menampilkan notifikasi singkat bebas emoji, lalu mengacak kata baru.
5. Pemain/Host juga dapat menekan tombol sekunder **Reset Riwayat Kata** di Lobi kapan saja untuk menyegarkan kembali daftar kata kategori aktif.

## 3. Kebutuhan Fungsional
- **Pelacakan Riwayat Kata:** Setiap pasangan kata memiliki identitas unik stabil dan tercatat pada riwayat terpakai baik untuk mode Offline maupun mode Online (tersimpan pada state room dan perangkat Host).
- **Reset Otomatis Saat Habis:** Penyaringan kata membuang seluruh kata yang sudah terpakai; saat kategori habis, riwayat kategori tersebut otomatis direset dengan notifikasi toast dwibahasa (`ID`/`EN`) tanpa emoji.
- **Indikator & Reset Manual di Lobi:** Menampilkan jumlah kata tersisa (`Sisa Kata: X/Y`) dan tombol kecil sekunder **Reset Riwayat Kata** pada pengaturan Lobi Offline dan Online (Host).
- **Kepatuhan Portal:** Nol emoji, tidak mengganggu sinkronisasi multipemain, dan mempertahankan konfigurasi AdSense serta komunikasi portal.

## 4. Kriteria Penerimaan
- [ ] Simulasi 5+ ronde berturut-turut pada mode Offline dan Online tidak menghasilkan pasangan kata duplikat.
- [ ] Saat seluruh 16 kata pada satu kategori habis terpakai, sistem otomatis mereset kategori tersebut, memunculkan toast notifikasi tanpa emoji, dan kembali menghasilkan kata acak valid tanpa memengaruhi riwayat kategori lain.
- [ ] Indikator `Sisa Kata` dan tombol `Reset Riwayat Kata` tampil di Lobi dan memperbarui hitungan dengan akurat.
- [ ] Build statis `npm run build` lulus 100% tanpa error.
