# Daftar Tugas — Tekno Fruit Split (`fruit-split`)

Referensi: [spec.md](spec.md) | [plan.md](plan.md)

- [x] **T1:** Bangun single-file HTML5 `public/games/fruit-split/index.html` (10 buah asimetris Canvas 2D, Sutherland-Hodgman polygon clipping + Shoelace area, 2 mode Endless & Challenge 10 Ronde, target 50:50 + 40:60/30:70, Web Audio synth, Pointer Events, i18n ID/EN, localStorage, `GAME_OVER` postMessage, `noindex` + AdSense, 0 CDN, 0 emoji).
- [x] **T2:** Hasilkan thumbnail `600x400` (`< 200 KB`, visual buah terbelah + label `50% | 50%`, 0 emoji) ke 4 jalur aset portal (`preview.png`, `public/images/games/fruit-split.{png,webp}`, `public/games/images/games/fruit-split.webp`).
- [x] **T3:** Daftarkan `fruit-split` di `src/lib/games-data.ts` (kategori `casual`), `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, dan `src/components/game/GameCard.tsx`.
- [x] **T4:** Jalankan `npm run build` (`next build --webpack`) dan uji otomatis di Chrome headless terisolasi pada `360x800` & `1920x1080` (simulasi drag-slice, verifikasi persentase, toggle ID/EN, 0 error, 0 overflow, 0 emoji, AdSense utuh).
- [x] **T5:** Perbarui `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, tandai selesai di `tasks.md`, dan `git commit`.

## Definition of Done
Seluruh tugas T1–T5 berstatus `[x]`, uji Chrome headless terisolasi dan `npm run build` lulus 100%, serta commit tercatat di Git.
