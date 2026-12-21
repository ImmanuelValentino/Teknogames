# Rencana Teknis — Tekno Fruit Ninja: Christmas Edition (`fruit-christmas`)

## 1. Arsitektur Single-File (`public/games/fruit-christmas/index.html`)
- **Format:** Single-file HTML5 mandiri (HTML, CSS, Canvas 2D, Web Audio API inline, 0 CDN eksternal, 0 emoji, 0 `alert`/`confirm`/`prompt`).
- **Visual & Fisika Canvas:**
  - Latar malam musim dingin bersalju, garland lampu berkedip di tepi atas, salju jatuh, bukit salju bawah.
  - Pelontar parabola dengan gravitasi terukur terhadap tinggi viewport (dikali faktor *timeScale* 0.48 saat *Frost Freeze* aktif).
  - 10 jenis target buah/bonus dengan detail kulit, daging, dan aksesoris Natal mini (topi Santa / pita / syal) + Bom berduri bersumbu menyala + *Santa's Gift* + *Ice Crystal*.
  - Deteksi tabrakan segmen garis vs lingkaran (`distToSegment <= r * 1.08`), jejak tebasan es biru berpendar, partikel frost & jus, 2 belahan buah melayang dengan gravitasi, dan sistem Combo 3+ (*3x Combo!*, *Christmas Combo!*, *Jolly Combo!*).
- **Mode & State:**
  - **Classic Mode:** 3 nyawa (ikon SVG lonceng Natal), jatuh buah non-bonus = -1 nyawa, tebas bom tak beku = Game Over.
  - **Blitz Mode:** Timer 60 detik, jatuh buah tidak mengurangi nyawa, tebas bom tak beku = -10 detik + screen shake.
- **Audio, Penyimpanan & Bridge Portal:**
  - Web Audio API synthesizer: lonceng Natal/sleigh bells, whoosh, frost-crack slice, combo jingle, power-up chime, ledakan bom, jingle Game Over + tombol Mute SVG.
  - `localStorage` key `teknogames_fruit_christmas_highscore` (`{ classicHigh, blitzHigh }`).
  - Sinkronisasi `LANG_CHANGE` & `localStorage.getItem('teknogame-lang')`, serta `window.parent.postMessage({ type: 'GAME_OVER', slug: 'fruit-christmas', score }, '*')`.
  - `<meta name="robots" content="noindex, follow">`, `<link rel="canonical" href="https://teknotama.com/games/play/fruit-christmas">`, `<meta name="google-adsense-account" content="ca-pub-2185327779136938">`, AdSense Auto Ads, `viewport-fit=cover`, `#tg-mobile-viewport-fix`, dan `#tg-orientation-resize`.

## 2. Aset Pratinjau & Integrasi Portal
- **Thumbnail (`600x400`, `< 200 KB`, 0 emoji):** Dibuat via Python Pillow menampilkan buah terpotong bertopi Santa dalam suasana malam bersalju dengan lampu Natal, goresan es biru, dan teks `"Fruit Slice Christmas"` di 4 jalur aset:
  1. `public/games/fruit-christmas/preview.png`
  2. `public/images/games/fruit-christmas.png`
  3. `public/images/games/fruit-christmas.webp`
  4. `public/games/images/games/fruit-christmas.webp`
- **Registrasi Portal:** `src/lib/games-data.ts` (`category: "arcade"`, `preferredOrientation: "any"`), `src/lib/i18n/dictionaries.ts`, `src/lib/games-editorial.ts`, dan `src/components/game/GameCard.tsx`.

## 3. Verifikasi & Release Gate
- Build `npm run build` (`next build --webpack`) dan uji Chrome headless terisolasi pada `360x800` & `1920x1080` (verifikasi start Classic & Blitz, swipe canvas, toggle ID/EN, 0 error, 0 overflow, 0 emoji, AdSense utuh).
- Perbarui `game-log.md`, `UPDATE.md` (`3.32.0`), `game/UPDATE.md`, `laporan.md`, tandai `tasks.md`, dan `git commit`.
