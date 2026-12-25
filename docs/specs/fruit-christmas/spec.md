# Spesifikasi Fitur — Tekno Fruit Ninja: Christmas Edition (`fruit-christmas`)

## 1. Tujuan & Latar Belakang
Menghadirkan game aksi arkade bertema musim dingin Natal berjudul **Tekno Fruit Ninja: Christmas Edition** (*Fruit Slice Christmas*) di portal Teknogames. Pemain menebas buah-buahan bertema Natal yang terlontar ke udara sambil menghindari bom hiasan Natal dan memanfaatkan power-up musiman untuk meraih skor setinggi mungkin.

## 2. Target Pengguna & Alur Pengguna
1. Pemain membuka halaman bermain **Tekno Fruit Ninja: Christmas Edition**, melihat rekor skor Classic dan Blitz, lalu memilih **Mode Classic** (3 nyawa) atau **Mode Blitz** (60 detik).
2. Buah-buahan dengan aksesoris Natal mini (topi Santa, syal, pita kado), bonus musiman (*Candy Cane*, *Gingerbread*), power-up (*Santa's Gift*, *Ice Crystal*), serta bom berduri terlontar dari bawah layar dengan lintasan parabola.
3. Pemain menggeser jari atau mouse dengan cepat untuk menebas buah, menghasilkan jejak tebasan es biru berkilau, serpihan salju, dan potongan buah yang terbelah.
4. Menebas 3 buah atau lebih dalam satu sapuan memicu bonus combo (*3x Combo!*, *Christmas Combo!*, *Jolly Combo!*). Menebas *Santa's Gift* memicu *Frost Freeze* atau *Frenzy Mode*, sedangkan *Ice Crystal* membekukan bom agar aman disentuh sementara.
5. Setelah permainan berakhir, pemain melihat skor akhir, rekor tertinggi, dapat langsung bermain ulang, dan skor otomatis dikirim ke Papan Skor portal.

## 3. Kebutuhan Fungsional
- **Estetika Natal Musim Dingin:** Latar malam bersalju, garland lampu Natal berkedip, tumpukan salju bawah, salju jatuh lembut, buah dengan aksesoris Natal mini, dan jejak tebasan es biru bercahaya.
- **10 Item Buah & Bonus + Bom + 2 Power-Up:** Semangka, Apel, Jeruk, Pisang, Stroberi, Kelapa, Kiwi, Ceri Natal, Candy Cane (bonus), Gingerbread (bonus), Bom Hiasan Natal berduri, Santa's Gift (Frost Freeze / Frenzy), dan Ice Crystal (pembeku bom).
- **2 Mode Permainan:** Classic Mode (3 nyawa lonceng Natal; jatuh buah -1 nyawa, bom memicu Game Over kecuali beku) dan Blitz Mode (timer 60 detik; buah jatuh tidak mengurangi nyawa, bom mengurangi 10 detik kecuali beku).
- **Audio, Kontrol & Dwibahasa:** Efek suara Natal sintetis (lonceng, whoosh, frost crack, ledakan, jingle Game Over) dengan tombol Mute, kontrol sentuh & mouse responsif (`360x800` & `1920x1080`), serta sinkronisasi penuh bahasa `ID`/`EN`.
- **Kepatuhan Portal:** Nol emoji, tanpa dependensi eksternal, penyimpanan skor lokal, thumbnail katalog `600x400`, dan proteksi iklan serta SEO.

## 4. Kriteria Penerimaan
- [ ] Mode Classic (3 nyawa lonceng SVG) dan Mode Blitz (60 detik) berjalan penuh dari Start -> Gameplay -> Game Over -> Main Lagi.
- [ ] Deteksi tebasan, efek combo 3+, power-up *Santa's Gift* & *Ice Crystal*, serta bom berfungsi sesuai aturan.
- [ ] Toggle bahasa `ID`/`EN` portal menyinkronkan seluruh teks di dalam game.
- [ ] Thumbnail `600x400` (`< 200 KB`) tampil penuh di katalog dan halaman bermain.
- [ ] Uji Chrome headless terisolasi lulus pada `360x800` dan `1920x1080` dengan 0 error konsol, 0 overflow, 0 emoji, serta `npm run build` sukses 100%.
