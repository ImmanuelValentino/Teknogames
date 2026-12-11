# Tasks: Fitur Feedback Pengguna (Web3Forms)

Referensi: [spec.md](./spec.md) | [plan.md](./plan.md) | [constitution.md](../../../constitution.md)

## Fase 1 — Konfigurasi & Lokalisasi
- [x] **T1.1:** Pastikan `.env.example` memiliki `NEXT_PUBLIC_WEB3FORMS_ACCESS_KEY=` tanpa menyentuh `.env.local`.
  - Ref: `plan.md` §1.
  - Done when: `.env.example` memuat baris variabel kosong yang valid dan `.env.local` tidak berubah.
- [x] **T1.2:** Tambahkan kamus terjemahan dwibahasa `feedback` (ID & EN) ke `src/lib/i18n/dictionaries.ts`.
  - Ref: `spec.md` §3, `plan.md` §2.
  - Done when: Seluruh teks tombol, kategori, rating 1–5, placeholder dinamis, validasi, dan status sukses/error tersedia di ID dan EN tanpa emoji.

## Fase 2 — Komponen Modal & Pemicu UI
- [x] **T2.1:** Buat `src/components/FeedbackModal.tsx` beserta `openFeedbackModal(gameSlug?)`.
  - Ref: `spec.md` §3, `plan.md` §1–2.
  - Done when: Kategori 2x2/4-col, rating 1–5 bintang wajib (`>= 40x40px`), dropdown game otomatis, pesan maks 1000 karakter + counter, kontak opsional, honeypot `botcheck`, metadata otomatis, loading/success/error state, serta tema Dark (`#292a31`) & Light berfungsi penuh.
- [x] **T2.2:** Pasang `<FeedbackModal />` di `ClientLayout.tsx` dan tambahkan pemicu di `Navbar.tsx`, `PlayPageView.tsx` (pre-select `game.slug`), dan `Footer.tsx`.
  - Ref: `spec.md` §2–3, `plan.md` §2.
  - Done when: Modal terbuka dari ketiganya tanpa floating button dan tanpa mengganggu `AdBottomAnchor` / slot iklan lainnya.

## Fase 3 — Verifikasi, Dokumentasi & Rilis
- [x] **T3.1:** Jalankan `npx tsc --noEmit` dan `npm run build` (`next build --webpack`), lalu uji di Chrome terisolasi (`360x800` & `1920x1080`, Dark/Light, ID/EN, validasi rating, pre-select `/play/werewolf`, 0 console error, 0 horizontal scroll, 0 emoji).
  - Done when: Seluruh skenario uji lolos dengan 0 error.
- [x] **T3.2:** Perbarui `UPDATE.md`, `../UPDATE.md`, `laporan.md`, dan lakukan `git commit`.
  - Done when: Seluruh perubahan ter-commit bersih.
