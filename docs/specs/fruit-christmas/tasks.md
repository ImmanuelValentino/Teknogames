# Daftar Tugas — Tekno Fruit Ninja: Christmas Edition (`fruit-christmas`)

Referensi: [spec.md](spec.md) | [plan.md](plan.md)

- [x] **T1:** Bangun single-file HTML5 `public/games/fruit-christmas/index.html` (latar malam Natal bersalju + garland, 10 buah/bonus beraksesoris Natal + bom berduri + Santa's Gift & Ice Crystal, Mode Classic 3 nyawa lonceng SVG & Mode Blitz 60 detik, combo 3+, jejak es biru, Web Audio Natal, Pointer Events `touch-action: none`, i18n ID/EN, `teknogames_fruit_christmas_highscore`, `GAME_OVER` postMessage, `noindex` + AdSense, 0 CDN, 0 emoji).
- [x] **T2:** Hasilkan thumbnail `600x400` (`< 200 KB`, visual buah terpotong bertopi Santa di malam bersalju dengan teks `"Fruit Slice Christmas"`, 0 emoji) ke 4 jalur aset portal.
- [x] **T3:** Daftarkan `fruit-christmas` di `src/lib/games-data.ts` (kategori `arcade`), `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, dan `src/components/game/GameCard.tsx`.
- [x] **T4:** Jalankan `npm run build` dan uji otomatis Chrome headless terisolasi pada `360x800` & `1920x1080` (0 error, 0 overflow, 0 emoji, AdSense utuh, toggle ID/EN sinkron).
- [x] **T5:** Perbarui `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, tandai selesai di `tasks.md`, dan `git commit`.

## Definition of Done
Seluruh tugas T1–T5 berstatus `[x]`, uji Chrome headless terisolasi dan `npm run build` lulus 100%, serta commit tercatat di Git.
