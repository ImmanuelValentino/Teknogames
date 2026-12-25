# Rencana Teknis: Kategori Game Mabar Online & Tab Baru Tautan Header

## 1. Arsitektur & Pendekatan Minimal (`ponytail`)
- **Multi-Kategori Non-Destruktif:** Tambahkan properti opsional `additionalCategories?: GameCategory[]` pada tipe `Game` di `src/types/game.ts`, dan satu helper bersama `matchesCategory(game: Game, category: string): boolean` di `src/lib/games-data.ts`.
  - `getGamesByCategory()` di `src/lib/games-data.ts` dan filter katalog di `src/components/game/HomeView.tsx` sama-sama memakai `matchesCategory()` (DRY).
  - Dengan cara ini, `werewolf`, `undercover`, `cahik`, `garuda-penalty`, dan `smash-badminton` tetap mempertahankan `category` utamanya (`casual`, `action`, `sports`) sambil menyertakan `additionalCategories: ["game-mabar-online"]`.
- **Halaman Kategori Statis & Sitemap:**
  - Karena `src/app/category/[category]/page.tsx` (`generateStaticParams`) dan `src/app/sitemap.ts` sudah membaca langsung dari `CATEGORIES` dan `getGamesByCategory()`, penambahan entri `"game-mabar-online"` di `CATEGORIES` otomatis menghasilkan rute statis `out/category/game-mabar-online.html` dan mendaftarkannya ke `out/sitemap.xml`.
  - Khusus kategori `"game-mabar-online"`, hindari duplikasi kata pada `title` dan `jsonLdCollection.name` (menggunakan `"Game Mabar Online Gratis Tanpa Download"` alih-alih `"Game Game Mabar Online Online Gratis Tanpa Download"`).
- **Tautan Header Tab Baru:**
  - Tambahkan `target="_blank" rel="noopener noreferrer"` pada kedua elemen `<a href={TEKNOTAMA_REF_URL}>` di `src/components/layout/Navbar.tsx` (desktop kanan atas & drawer mobile).

## 2. Daftar File Terdampak
1. `src/types/game.ts` — Tambah `"game-mabar-online"` ke union `GameCategory` dan properti opsional `additionalCategories?: GameCategory[]` pada interface `Game`.
2. `src/lib/games-data.ts` — Tambah entri `"game-mabar-online"` di `CATEGORIES`, tambah `additionalCategories: ["game-mabar-online"]` pada 5 game (`werewolf`, `undercover`, `cahik`, `garuda-penalty`, `smash-badminton`), serta tambah helper `matchesCategory()` dan pakai di `getGamesByCategory()`.
3. `src/components/game/HomeView.tsx` — Gunakan `matchesCategory()` untuk memfilter `displayGames`.
4. `src/components/game/CategoryIcon.tsx` — Tambah ikon `Users` (Lucide SVG) untuk `"game-mabar-online"`.
5. `src/app/globals.css` — Tambah token warna `.category-icon-game-mabar-online` untuk mode terang & gelap.
6. `src/lib/i18n/dictionaries.ts` — Tambah label `"game-mabar-online"` pada `idDictionary.categories` (`"Game Mabar Online"`) dan `enDictionary.categories` (`"Online Multiplayer"`).
7. `src/lib/games-editorial.ts` — Tambah konten editorial `CATEGORY_EDITORIAL_ID["game-mabar-online"]` dan `CATEGORY_EDITORIAL_EN["game-mabar-online"]` dengan kata kunci natural Gen Z (tanpa emoji).
8. `src/app/category/[category]/page.tsx` — Rapikan format `title`, `description`, dan `jsonLdCollection.name` agar tidak terjadi pengulangan kata `"Game ... Online"` pada kategori `"game-mabar-online"`.
9. `src/components/game/CategoryView.tsx` — Rapikan judul `GameGrid` untuk `"game-mabar-online"` agar tidak berbunyi `"Permainan Game Mabar Online"`.
10. `src/components/layout/Navbar.tsx` — Tambah `target="_blank" rel="noopener noreferrer"` pada tautan `TEKNOTAMA_REF_URL` (desktop & mobile drawer).

## 3. Kepatuhan Aturan
- **SEO.md:** Metadata unik, canonical `https://teknotama.com/games/category/game-mabar-online`, JSON-LD `CollectionPage` + `BreadcrumbList` valid, terdaftar di `sitemap.xml`, 1 `<h1>` per halaman.
- **constitution.md:** Zero-Emoji Policy, tidak menyentuh AdSense (`ca-pub-2185327779136938`), GA4 (`G-BB3GKDLTSQ`), `public/ads.txt`, maupun `.env*`.
