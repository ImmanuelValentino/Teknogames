# Daftar Tugas — Integrasi Game Angkringan Game

Referensi: [spec.md](spec.md) | [plan.md](plan.md)

## Tahap 1 — Build Game & Aset Pratinjau
- [x] **T1:** Jalankan `python Angkringan-Game-main/tools/build_web.py --output public/games/angkringan-game` (mode offline tanpa `--server`) dan pastikan `index.html`, `.apk`, `.tar.gz`, `favicon.png` terbentuk.
- [x] **T2:** Tambahkan `<meta name="robots" content="noindex, follow">`, `<link rel="canonical" href="https://teknotama.com/games/play/angkringan-game">`, dan `<title>` yang sesuai di `public/games/angkringan-game/index.html`.
- [x] **T3:** Hasilkan thumbnail `600x400` (`<= 200 KB`, 0 emoji) ke `public/games/angkringan-game/preview.png`, `public/images/games/angkringan-game.png`, `public/images/games/angkringan-game.webp`, dan `public/games/images/games/angkringan-game.webp`.

## Tahap 2 — Integrasi Katalog Portal
- [x] **T4:** Daftarkan `angkringan-game` di `src/lib/games-data.ts` (kategori `action`).
- [x] **T5:** Tambahkan terjemahan ID dan EN di `src/lib/i18n/dictionaries.ts`.
- [x] **T6:** Tambahkan konten editorial (overview, fitur, tips, FAQ) ID dan EN di `src/lib/games-editorial.ts`.
- [x] **T7:** Tambahkan gradasi fallback `angkringan-game` di `src/components/game/GameCard.tsx`.

## Tahap 3 — Release Gate & Verifikasi
- [x] **T8:** Perbarui `UPDATE.md`, `game/UPDATE.md` (SemVer `3.27.0`), `game-log.md`, dan `laporan.md` (bagian paling atas, 0 emoji).
- [x] **T9:** Jalankan `npm run build` hingga sukses 100% dan verifikasi `out/play/angkringan-game.html`, `out/games/angkringan-game/index.html`, serta `out/sitemap.xml`.
- [x] **T10:** Jalankan `git add .` dan `git commit -m "feat: integrasi game baru Angkringan Game ke katalog Teknogames"`.

## Definition of Done
Seluruh tugas T1–T10 berstatus `[x]`, `npm run build` lulus tanpa error, metadata SEO dan `noindex` terverifikasi di `out/`, serta commit tercatat di Git.
