# AGENT WORKFLOW & COMMIT POLICY (SPEC-DRIVEN DEVELOPMENT)

Setiap kali AI Agent / asisten mengerjakan fitur baru, modifikasi, atau perbaikan pada project **Teknogames**, **WAJIB** mematuhi kebijakan alur kerja berbasis spesifikasi (**Spec-Driven Development / SDD**) serta aturan operasional di bawah ini.

---

## 1. Alur Kerja Wajib 7 Tahap (7-Stage Spec-Driven Workflow)

Untuk setiap permintaan fitur baru, game baru, atau perubahan besar, agent **WAJIB** menjalankan 7 tahapan berikut secara berurutan (untuk inisiatif fitur/game terpisah, buat subfolder `docs/specs/<nama-fitur>/` berisi `spec.md`, `plan.md`, dan `tasks.md`):

1. **Stage 1 — `constitution`:**
   - Wajib membaca `constitution.md` terlebih dahulu sebelum mengambil tindakan apa pun.
   - Jika pekerjaan menyentuh pembuatan/modifikasi game HTML5, wajib juga membaca `game-guide.md`.
   - Jika pekerjaan menyentuh halaman web, rute, metadata, schema JSON-LD, `robots.txt`, atau `sitemap.xml`, wajib juga membaca `SEO.md`.

2. **Stage 2 — `specify`:**
   - Tulis atau perbarui `spec.md` (atau `docs/specs/<nama-fitur>/spec.md`) yang menjelaskan **Apa & Mengapa** (*user goals, user journey, kebutuhan fungsional, dan acceptance criteria*).
   - **Larangan Ketat:** Dilarang mencantumkan detail implementasi teknis (nama framework, tabel database, potongan kode, atau nama file `src/`) di dalam `spec.md`.

3. **Stage 3 — `clarify` (Mandatory Stop & Ask Gate):**
   - Audit `spec.md` secara kritis untuk mencari celah logika, asumsi tersembunyi, atau spesifikasi yang ambigu.
   - Jika masih ada hal yang belum jelas, **WAJIB berhenti dan ajukan pertanyaan klarifikasi singkat** kepada user sebelum melanjutkan ke tahap `plan`.

4. **Stage 4 — `plan`:**
   - Setelah `spec.md` jelas dan disetujui, susun rancangan teknis di `plan.md` (atau `docs/specs/<nama-fitur>/plan.md`): tech stack, arsitektur komponen/rute, skema data/caching, kontrak API/iframe, dampak file, serta kepatuhan `Design.md`, `SEO.md`, dan `game-guide.md`.

5. **Stage 5 — `tasks`:**
   - Pecah `plan.md` menjadi daftar tugas atomik berukuran kecil, berurutan, dan terukur di `tasks.md` (atau `docs/specs/<nama-fitur>/tasks.md`) memakai format status `[ ]` / `[x]`, referensi ke `spec.md` & `plan.md`, serta definisi *Done*.

6. **Stage 6 — `analyze` (Cross-Artifact Consistency Check):**
   - Sebelum menulis satu baris kode implementasi pun, lakukan pengecekan silang antara `constitution.md`, `spec.md`, `plan.md`, dan `tasks.md` (serta `game-guide.md` / `SEO.md` bila relevan).
   - Jika ditemukan celah, konflik aturan, atau kebutuhan yang terlewat, perbaiki dokumennya terlebih dahulu sebelum melanjutkan.

7. **Stage 7 — `implement`:**
   - Eksekusi kode sesuai urutan di `tasks.md` dan tandai progres `[x]` satu per satu.
   - Selesaikan seluruh **Kewajiban Penutup (Release Gate)**:
     1. Catat pembaruan di `UPDATE.md` (parent) dan `game/UPDATE.md` menggunakan standar Semantic Versioning (`MAJOR.MINOR.PATCH`).
     2. Tambahkan laporan detail terbaru di bagian **paling atas** `laporan.md` dengan format wajib berikut:
        ```markdown
        ### [YYYY-MM-DD HH:MM] - [Backend / Frontend / Fullstack / Docs] - <Judul Perubahan Singkat>
        - **Kondisi Sebelum:** <Penjelasan kondisi/kode/tampilan sebelum diubah>
        - **Perubahan Sesudah:** <Penjelasan detail yang ditambahkan atau diubah>
        - **Masalah yang Ditemukan:** <Bug, error, atau kendala selama pengerjaan; tulis "Tidak ada" jika lancar>
        - **Penyelesaian:** <Langkah atau solusi teknis yang diterapkan>
        - **File Terdampak:** `<daftar file yang diubah>`
        ```
     3. Perbarui `game-log.md` di bagian paling atas (wajib jika terkait penambahan, pembaruan, atau penghapusan game).
     4. Jalankan `npm run build` (`next build --webpack`) hingga sukses 100% tanpa error TypeScript atau ESLint.
     5. Jalankan `git add .` dan `git commit -m "<tipe>: <deskripsi singkat perubahan>"` (`feat:`, `fix:`, `docs:`, `chore:`).

### Pengecualian Ringan (Lightweight Bugfix Exception)
Untuk perbaikan bug kecil (*hotfix*) yang **maksimal menyentuh `<= 2` file kode** dan **tidak mengubah spesifikasi produk/perilaku fitur** di `spec.md`, agent diperbolehkan langsung masuk ke **Stage 6 (`analyze`) -> Stage 7 (`implement`)** tanpa membuat dokumen atau folder `docs/specs/<nama-fitur>/` baru, tetapi **tetap wajib** menjalankan seluruh kewajiban penutup Stage 7 (`UPDATE.md`, `game/UPDATE.md`, `laporan.md`, `npm run build`, dan `git commit`).

---

## 2. Kebijakan Tanpa Emoji & Komunikasi Singkat (Zero-Emoji Policy)
- **Website & UI Game:** DILARANG menggunakan emoji pada teks tampilan website, katalog, tombol, judul, metadata SEO, maupun di dalam game. Gunakan ikon SVG (Lucide Icons / SVG inline) untuk kebutuhan visual.
- **Balasan Chat & Gaya Penulisan Kode:** Gunakan skill `ponytail` (solusi paling sederhana tanpa *over-engineering*). Balasan chat wajib menggunakan bahasa Indonesia yang lugas, teknis, ringkas (maksimal 3–5 poin), tanpa emoji dan tanpa basa-basi.

---

## 3. Proteksi Slot Iklan & Konfigurasi Inti
- DILARANG menghapus, memindahkan, atau merusak komponen slot iklan Google AdSense (`ca-pub-2185327779136938`), tag analitik resmi (`G-BB3GKDLTSQ`), file `public/ads.txt`, maupun konfigurasi `.env*` tanpa izin eksplisit dari user.

---

## 4. Aturan Pengujian Browser (Isolasi Instance Chrome Baru)
Saat melakukan pengujian browser atau automated testing menggunakan Chrome / DevTools:
- **Instance Terisolasi:** Agent **WAJIB** membuka atau menggunakan instance Google Chrome **BARU** yang terisolasi (misalnya mode `headless` atau dengan profil sementara `--user-data-dir=...` dan `--remote-debugging-port=...` tersendiri).
- **Dilarang Mengganggu Browser Pengguna:** **DILARANG KERAS** mengontrol, membuka tab baru, me-reload, atau menutup jendela browser Chrome utama yang sedang aktif digunakan oleh pengguna agar aktivitas kerja pengguna tidak terganggu sama sekali.

---

## 5. Larangan Khusus & Konten Terlarang (Blacklist Game)
- **Larangan Game Bertema Batik / Konsep Serupa (MUTLAK):** DILARANG KERAS membuat, memodifikasi, merancang, menyarankan, atau memulihkan kembali game dengan nama mengandung "batik" (contoh: `batik-flow`, `batik-canting`, dll.) maupun konsep serupa (puzzle sambung alur lilin malam/canting batik atau mekanisme serupa bertema batik). Game ini telah dihapus permanen atas instruksi mutlak pengguna dan tidak boleh dibuat kembali dalam bentuk apa pun. Demikian pula game yang sudah dihapus permanen seperti `lembah-bromo` dilarang dimunculkan kembali.
