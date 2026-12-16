# Rencana Teknis — Tekno Chess (`tekno-chess`)

## 1. Arsitektur & Struktur File
Mengikuti pengecualian modular multi-file seperti `werewolf` dan `undercover` di `public/games/tekno-chess/` dengan path relatif (`./`):
- `public/games/tekno-chess/index.html` — Markup menu 3 mode, papan 8x8, panel jam catur, riwayat notasi SAN, panel chat online, modal promosi SVG, modal konfirmasi internal, `<meta name="robots" content="noindex, follow">`, `<link rel="canonical" href="https://teknotama.com/games/play/tekno-chess">`, `<meta name="google-adsense-account" content="ca-pub-2185327779136938">`, dan loader AdSense + Supabase JS v2.
- `public/games/tekno-chess/styles.css` — Tema *Modern Tactical Chess* gelap responsif (`360x800` tanpa overflow horizontal, `1920x1080` layout 2 kolom papan + panel taktis).
- `public/games/tekno-chess/config.js` — Kredensial publik Supabase (`window.TeknoChessConfig`) mengikuti pola `public/games/werewolf/config.js`.
- `public/games/tekno-chess/svg-pieces.js` — 12 bidak vektor SVG Staunton (`wK..bP`) + ikon UI SVG (`clock`, `flag`, `undo`, `chat`, `soundOn`, `soundOff`, `flip`, `draw`, `copy`, `exit`, `crown`, `cpu`, `users`, `globe`). Nol emoji, nol Unicode bidak (`♔..♟`).
- `public/games/tekno-chess/audio.js` — Web Audio API synth lokal (`move`, `capture`, `check`, `castle`, `promote`, `win`, `lose`, `draw`, `click`) + mute toggle (`localStorage`).
- `public/games/tekno-chess/chess-engine.js` — Mesin catur lengkap (`window.ChessEngine`): state 8x8, parser/serializer FEN, generator langkah pseudo-legal & filter legal (anti-self-check), rokade `O-O`/`O-O-O`, *en passant*, promosi, generator notasi SAN, deteksi *checkmate*, *stalemate*, *insufficient material*, *50-move rule*, dan *threefold repetition* berbasis kunci posisi FEN.
- `public/games/tekno-chess/ai-engine.js` — `window.ChessAI`: Minimax + Alpha-Beta Pruning + MVV-LVA move ordering + Piece-Square Tables (middlegame/endgame). Level: `easy` (depth 1 + noise acak ringan), `medium` (depth 2–3), `hard` (depth 3–4 + quiescence captures terbatas) dijalankan via `setTimeout` agar UI responsif.
- `public/games/tekno-chess/online-supabase.js` — `window.ChessOnline`: manajemen room 6 digit (`100000`–`999999`) pada tabel `chess_rooms`, CAS berbasis `updated_at` dengan retry + jitter, Supabase Realtime `postgres_changes` + `broadcast` (Room Chat), `sessionStorage` + sync URL (`?room=...&pid=...`), penanganan `popstate` & `pagehide` (`keepalive: true`), auto-cleanup 30 detik pasca *Game Over* & pembersihan room > 2 jam.
- `public/games/tekno-chess/app.js` — Controller UI, input *Tap-to-Move*, jam catur 100ms, auto-flip 2P lokal, undo 1 pasang giliran Vs AI, simpan statistik `teknogames_tekno_chess_stats`, `postMessage` (`GAME_OVER` & `LANG_CHANGE`), dan modal internal pengganti `window.confirm`/`alert`.
- `public/games/tekno-chess/supabase-chess-schema.sql` — DDL tabel `chess_rooms`, indeks, RLS anonim, dan publikasi `supabase_realtime`.

## 2. Kontrak Data & Supabase (`chess_rooms`)
- Kolom: `room_code text primary key`, `status text check (status in ('lobby','playing','finished'))`, `game_state jsonb`, `updated_at timestamptz default now()`.
- Isi `game_state`: `{ fen, lastMove: { from, to, san } | null, history: string[], positionCounts: Record<string, number>, timeControlSec, whiteTimeMs, blackTimeMs, turnStartedAt, whitePlayer: { id, name } | null, blackPlayer: { id, name } | null, hostId, hostColorPref, drawOfferBy: 'w'|'b'|null, winner: 'w'|'b'|'draw'|null, endReason: string|null }`.

## 3. Integrasi Portal & Kepatuhan SEO/Design
- Thumbnail `600x400`: `public/games/tekno-chess/preview.png`, `public/images/games/tekno-chess.png`, `public/images/games/tekno-chess.webp`, `public/games/images/games/tekno-chess.webp`.
- Katalog & i18n: `src/lib/games-data.ts` (kategori `puzzle`), `src/lib/i18n/dictionaries.ts` (ID/EN), `src/lib/games-editorial.ts` (ID/EN 250+ kata + 3 FAQ), `src/components/game/GameCard.tsx` (gradasi kartu).
- Kepatuhan: 0 emoji, `ca-pub-2185327779136938` & `ads.txt` utuh, `noindex, follow` pada `public/games/tekno-chess/index.html`, verifikasi `npm run build`, pembaruan `game-log.md`, `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, dan `git commit`.
