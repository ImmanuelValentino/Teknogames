# Rencana Teknis: Koleksi Game Nusantara, Tekno Chess Mabar, & 100% GA4 Completion

## 1. Arsitektur & Pendekatan Minimal (`ponytail`)
- **Multi-Kategori Non-Destruktif:** Menggunakan properti opsional `additionalCategories?: GameCategory[]` dan helper `matchesCategory()` yang sudah tersedia di `src/lib/games-data.ts`. Tidak ada game yang dipindahkan dari kategori asalnya.
- **SEO & Sitemap Otomatis:** Penambahan `"game-nusantara"` pada `CATEGORIES` otomatis menghasilkan `out/category/game-nusantara.html` melalui `generateStaticParams` dan mendaftarkannya ke `out/sitemap.xml` (total 39 URL). `src/app/category/[category]/page.tsx` dan `CategoryView.tsx` menambahkan guard `isNusantara` agar bebas pengulangan kata.
- **GA4 `game_complete` Tanpa Rebuild Biner Pygbag:**
  - `src/components/game/GameFrame.tsx` menambahkan `GAME_SCORE` ke listener `handleMessage` (tanpa toast overlay skor untuk event selain `GAME_OVER`).
  - `undercover` (`online-supabase.js`): tambahkan dedupe `lastReportedOverRoom` di `renderGameOver()`.
  - `werewolf` (`app.js`, `offline-engine.js`, `online-supabase.js`): tambahkan `reportGameComplete(score)` di `WerewolfApp` dan panggil 1x per pertandingan di offline & online (guard `lastReportedGameOverKey`).
  - `cahik` (`js/game_bridge.js`): deteksi paket sync `payload.e === 'sync' && payload.phase === 'over'` di host (`cahikSendEvent`) dan klien (`broadcast` `game_event`) dengan dedupe `lastReportedCahikOverKey`.
  - `angkringan-game` (`index.html`): observer ringan pada `Storage.prototype.setItem` untuk menangkap penulisan `'nightmarket_save'` dari `end_level()` di luar jendela login/register (`'nightmarket_session'`), dengan cooldown 2000ms.
  - `ashes-of-oakhaven` (`js/entities.js`, `js/main.js`): kirim `GAME_COMPLETE` 1x saat transisi `is_dead` menjadi `true` dan saat transisi ke `gameState = "ENDING"`.
  - `dervish` (`game-1.js`, `game-2.js`): kirim `GAME_OVER` di wrapper `setOver` Arena (`if (!was && over)`) dan `GAME_COMPLETE` di `bankRun()` mode Roguelite.

## 2. Daftar File Terdampak
1. `src/types/game.ts`
2. `src/lib/games-data.ts`
3. `src/components/game/CategoryIcon.tsx`
4. `src/app/globals.css`
5. `src/lib/i18n/dictionaries.ts`
6. `src/lib/games-editorial.ts`
7. `src/app/category/[category]/page.tsx`
8. `src/components/game/CategoryView.tsx`
9. `src/components/game/GameFrame.tsx`
10. `public/games/undercover/online-supabase.js`
11. `public/games/werewolf/app.js`
12. `public/games/werewolf/offline-engine.js`
13. `public/games/werewolf/online-supabase.js`
14. `public/games/cahik/js/game_bridge.js`
15. `public/games/angkringan-game/index.html`
16. `public/games/ashes-of-oakhaven/js/entities.js`
17. `public/games/ashes-of-oakhaven/js/main.js`
18. `public/games/dervish/game-1.js`
19. `public/games/dervish/game-2.js`

## 3. Kepatuhan Guardrails
- `constitution.md`: Zero-Emoji, tidak menyentuh `public/ads.txt`, `.env*`, AdSense `ca-pub-2185327779136938`, GA4 `G-BB3GKDLTSQ`, maupun game blacklist.
- Pengujian browser wajib memakai instance Chrome headless terisolasi dengan `--user-data-dir` sementara.
- File biner `cabhik-main.apk`, `cabhik-main.tar.gz`, `nightmarketdefender.apk`, dan `nightmarketdefender.tar.gz` tidak disentuh.
