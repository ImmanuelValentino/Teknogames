# Plan: Fitur Feedback Pengguna (Web3Forms)

Referensi: [spec.md](./spec.md) | [constitution.md](../../../constitution.md) | [Design.md](../../../Design.md)

---

## 1. Arsitektur & Kontrak Integrasi
- **Layanan Pengiriman:** Client-side `fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload) })`.
- **Konfigurasi Kunci:** Membaca `process.env.NEXT_PUBLIC_WEB3FORMS_ACCESS_KEY`. Menambahkan baris kosong `NEXT_PUBLIC_WEB3FORMS_ACCESS_KEY=` di `.env.example` tanpa menyentuh `.env.local`. Jika kosong saat runtime, menampilkan pesan error ramah di UI.
- **Anti-Spam:** Menyertakan input tersembunyi `botcheck` (`checkbox` hidden / `botcheck: false` di payload, menolak jika tercentang).
- **Payload Web3Forms:**
  - `access_key`, `subject`: `[Teknogames Feedback - <Kategori>] <Game> (Rating: <N>/5)`
  - `from_name`: `"Teknogames Portal"`
  - `category`, `rating`: `"<N>/5 - <Label>"`, `game`, `message`, `contact` (opsional)
  - `page_url`: `window.location.href`
  - `device_info`: `${window.innerWidth}x${window.innerHeight} (${window.innerWidth < 768 ? 'Mobile' : 'Desktop'})`
  - `language`: `lang.toUpperCase()` (`ID` / `EN`)
  - `botcheck`: boolean honeypot

## 2. Komponen & State Global
- **`src/components/FeedbackModal.tsx`:**
  - Mengekspor helper `openFeedbackModal(defaultGameSlug?: string)` berbasis `CustomEvent` (`teknogame-open-feedback`) agar dapat dipanggil dari komponen mana pun (`Navbar`, `Footer`, `PlayPageView`) tanpa *prop drilling* maupun *context boilerplate* berlebih (`ponytail` principle).
  - Dirender sekali secara global di `src/components/layout/ClientLayout.tsx` (z-index `z-50`, tanpa floating button).
  - Mendukung Dark Mode (`bg-[#292a31] border-white/10 text-white`) dan Light Mode (`bg-[#fffafa] border-[#d6c9cb] text-[#161616]`) dengan deteksi `document.documentElement.dataset.theme` (`MutationObserver` + event sinkronisasi tema seperti `Navbar.tsx`).
  - Mendukung `Escape` untuk menutup, backdrop click untuk menutup, `w-[calc(100%-1.5rem)] max-w-lg max-h-[90dvh] overflow-y-auto`, grid kategori `grid-cols-2 sm:grid-cols-4`, bintang minimal `min-w-[40px] min-h-[40px]`, dan penghitung karakter `0/1000`.
- **Pemicu AdSense Safe-Zone:**
  - `src/components/layout/Navbar.tsx`: tombol ikon `MessageSquare` di sisi kanan desktop (`hidden sm:inline-flex` sejajar tema/bahasa agar tidak overflow di 360px) dan item menu di Mobile Drawer.
  - `src/components/game/PlayPageView.tsx`: tombol sekunder kecil `"Beri Feedback / Lapor Bug"` dengan ikon `MessageSquare` di area atas kartu informasi bawah frame game, mengirim `game.slug` agar dropdown otomatis memilih game tersebut.
  - `src/components/layout/Footer.tsx`: tombol tautan `"Kirim Feedback"` di kolom Navigasi.
- **Lokalisasi (`src/lib/i18n/dictionaries.ts`):**
  - Menambahkan kunci `feedback` pada `idDictionary` dan `enDictionary` (termasuk label nav, footer, play, kategori, label rating 1–5, placeholder dinamis per kategori, pesan validasi, status sukses/error).

## 3. Dampak File
- `.env.example`
- `src/lib/i18n/dictionaries.ts`
- `src/components/FeedbackModal.tsx` (baru)
- `src/components/layout/ClientLayout.tsx`
- `src/components/layout/Navbar.tsx`
- `src/components/layout/Footer.tsx`
- `src/components/game/PlayPageView.tsx`
- Dokumentasi rilis: `UPDATE.md`, `../UPDATE.md`, `laporan.md`
