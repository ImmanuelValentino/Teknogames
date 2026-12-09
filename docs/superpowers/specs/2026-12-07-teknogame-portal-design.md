# Rancangan Redesign Portal Tekno Game

Status: Menunggu persetujuan

## Maksud

Menyatukan UI portal publik Tekno Game agar beridentitas, mudah dibaca, responsif, dan jujur terhadap data yang benar-benar tersedia. Pemain harus dapat menemukan game, memulai permainan, membaca kontrol, dan kembali ke kategori tanpa elemen dekoratif atau klaim yang tidak didukung.

## Cakupan

- Mencakup shell publik, beranda, katalog, halaman kategori, halaman detail game, bilah kontrol di luar iframe, footer, dan permukaan data lokal seperti skor serta favorit.
- Isi game di dalam iframe, termasuk Candi Stacker, tidak diubah.
- Posisi, struktur, identitas, dan konfigurasi seluruh slot iklan tidak diubah.
- Halaman pengelolaan internal, konten game lain di dalam iframe, metadata SEO, aset merek, serta konfigurasi `.env` berada di luar cakupan.
- Bahasa Indonesia dan Inggris tetap didukung; perubahan salinan harus tersedia pada kedua kamus.

## Tujuan dan batas

- Gunakan `#101010` dan `#fffafa` sebagai warna dasar, dengan `#D9141D` sebagai satu-satunya aksen UI.
- Hapus gradien dekoratif, warna aksen lain, metrik statis tanpa sumber, badge dekoratif, dan pengulangan konten.
- Pertahankan navigasi, pilihan bahasa dan tema, pencarian, filter, permainan acak, favorit, skor lokal, serta tautan perusahaan yang masih memiliki tujuan nyata.
- Tampilkan gambar preview game yang sudah ada. Jika gambar gagal dimuat, tampilkan fallback teks yang jelas, bukan ilustrasi pengganti.
- Data kosong, sedang dimuat, atau gagal dibaca mendapat status yang informatif tanpa menggeser tata letak. Status hanya ditampilkan untuk operasi data yang benar-benar asinkron atau dapat gagal.
- Jangan menambah dependensi atau membuat aset visual baru.

## Anti-tujuan

- Tidak mengubah mekanika, markup, maupun tampilan internal game Candi Stacker.
- Tidak menghapus, memindahkan, atau mengubah struktur slot iklan, `ads.txt`, atau konfigurasi lingkungan.
- Tidak membuat angka, testimoni, fitur, badge, tautan, atau klaim baru yang seolah-olah merupakan fakta.
- Tidak memaksa perubahan pada halaman admin atau bagian situs di luar portal publik.

## Pendekatan yang dipertimbangkan

1. **Redesign halaman detail saja.** Risiko terendah, tetapi hero, kartu, navigasi, dan footer yang sama tetap memakai bahasa visual berbeda.
2. **Redesign portal publik dengan sistem visual bersama. Dipilih.** Memperbaiki shell dan permukaan publik yang saling terhubung, sementara iklan dan iframe game tetap menjadi batas tetap. Ini cocok dengan pilihan cakupan portal-wide pengguna dan menghindari cabang tampilan khusus per game.
3. **Redesign khusus Candi Stacker.** Tidak dipilih karena menciptakan pengecualian pada template detail bersama dan tidak memenuhi cakupan portal-wide yang dipilih.

## Arah visual

Reading this as: portal game web untuk pemain kasual Indonesia dan Inggris, dengan bahasa visual editorial yang tegas, dial ENERGY 2 / RHYTHM 2 / MOTION 1.

- Mode terang dan gelap yang sudah tersedia tetap berfungsi, menggunakan warna netral sistem dan aksen merah yang sama.
- Komposisi mengikuti alur tugas: temukan game, pilih game, mainkan, lalu akses informasi pendukung.
- Fokus utama tiap tampilan adalah game yang sedang dipilih atau katalog; bagian pendukung tidak bersaing dengan fokus itu.
- Gerak dibatasi pada umpan balik hover, aktif, dan fokus; semua gerak non-esensial berhenti saat `prefers-reduced-motion: reduce`.

## Susunan halaman yang diusulkan

```text
Header: logo | kategori | main acak | bahasa | tema
Beranda: game unggulan nyata dan satu tindakan utama
         katalog: pencarian, filter aktif, daftar preview game
         skor lokal dan favorit dengan state yang jujur
         informasi portal dan satu tautan perusahaan
Kategori: breadcrumb | nama kategori | daftar game atau empty state
Detail: breadcrumb | game dan kontrol | deskripsi serta kontrol spesifik
        rekomendasi terkait atau empty state
Footer: tautan yang masih berguna, tanpa kelompok navigasi duplikat
```

Slot iklan tetap di lokasi dan struktur saat ini. Tidak ada blok baru yang menggeser atau menutupi slot tersebut.

## Alasan keputusan desain

- **Warna:** hitam dan putih salju memberi dasar kontras; merah merek dibatasi pada tindakan atau status aktif agar tetap menjadi aksen.
- **Tata letak:** urutan mengikuti tugas pemain, bukan urutan template pemasaran, supaya game dan katalog menjadi fokus.
- **Tipografi:** keluarga sans sistem yang sudah dipakai dipertahankan untuk konsistensi dan keterbacaan; angka skor memakai angka tabular.
- **Spasi:** skala jarak yang konsisten memisahkan bagian utama, sementara jarak dalam kontrol dan metadata tetap ringkas.
- **Kartu/blok:** kartu hanya mengelompokkan preview dan informasi satu game; teks informasi tidak dibungkus kotak dekoratif tambahan.
- **Ikon:** ikon SVG yang relevan dipertahankan hanya untuk aksi atau fungsi; ukuran dan ketebalan diseragamkan.
- **Badge:** badge dekoratif dan label kategori bergaya filter dihapus; kategori tetap berupa teks, dan status filter hanya tampil saat aktif.
- **Animasi:** transisi singkat hanya memberi umpan balik tindakan; tidak ada animasi otomatis atau dekoratif.
- **Gambar:** preview game 600x400 yang sudah ada menjadi bukti produk; ruang rasio 3:2 dicadangkan dan hanya gambar unggulan memakai prioritas pemuatan tinggi.
- **Game unggulan:** gunakan game pertama berstatus `featured` pada urutan katalog saat ini, dengan game pertama sebagai fallback jika metadata unggulan kosong.
- **CTA beranda:** tindakan utama membuka game unggulan; tautan sekunder menuju katalog yang memang tersedia.

## Perilaku dan aksesibilitas

- Semua kontrol memakai elemen semantik, nama aksesibel, target sentuh minimal 44 px, state hover/aktif/disabled, dan indikator fokus yang terlihat.
- Menu dan dialog yang masih dipakai dapat ditutup dengan Escape; urutan fokus mengikuti urutan visual.
- Tautan navigasi hanya menuju rute atau bagian yang tersedia.
- Filter/pencarian memiliki hasil kosong yang menjelaskan cara melanjutkan; skor/favorit membedakan kosong dari kegagalan penyimpanan; urutan CMS mempertahankan katalog lokal jika permintaan gagal.
- Tidak menampilkan loading palsu untuk data lokal yang sudah tersedia pada render. State loading dan error hanya mengikuti proses aktual, dengan ruang konten yang stabil.
- Kontras teks normal diverifikasi minimal 4,5:1 dan teks besar minimal 3:1 pada kedua tema.
- Layout diverifikasi pada viewport sempit, menengah, dan lebar, termasuk pembesaran teks 200 persen, tanpa overflow horizontal.

## Verifikasi

- Jalankan `npm run build` dan lint yang tersedia.
- Uji tautan, filter, pencarian, toggle bahasa/tema, menu keyboard, favorit, skor, dan kontrol halaman game satu per satu.
- Jalankan pengujian browser pada instance headless atau profil Chrome terisolasi, bukan browser aktif pengguna; periksa console dan overflow pada viewport mobile.
- Periksa dimensi seluruh gambar dan prioritas pemuatan gambar unggulan sesuai R-40.
- Catat pembaruan SemVer pada kedua `UPDATE.md` dan tambahkan laporan baru di bagian teratas `laporan.md`.

## Keputusan implementasi yang belum ditetapkan

- Pertahankan komponen dan pola CSS yang ada jika dapat memenuhi sistem visual tanpa menambah lapisan abstraksi.
- Data kurasi CMS bersifat opsional; kegagalan pemuatan tidak boleh menyembunyikan katalog lokal.
- Konten partner Teknotama dipertahankan hanya dalam satu blok yang ringkas dengan satu tautan eksternal nyata.
- Preview di katalog dan halaman lain memakai dimensi intrinsik 600x400 dan lazy loading; preview unggulan tidak lazy dan memakai `fetchpriority="high"`.
