# TECHNICAL PLAN (PLAN) — ARSITEKTUR & STACK TEKNIS TEKNOGAMES

> **Status:** Aktif — Referensi Implementasi Teknis  
> **Menggantikan:** Bagian teknis `PRD.md`, `Design.md` lama, serta rangkuman implementasi `TEKNOGAME_DEVELOPMENT_GUIDE.md`

---

## 1. Tech Stack & Lingkungan Build

- **Framework Web:** Next.js `16.x` (App Router) dengan mode output statis murni:
  - `output: "export"` di `next.config.ts`.
  - `basePath: process.env.NEXT_PUBLIC_BASE_PATH ?? "/games"`.
  - `images: { unoptimized: true }`.
  - Perintah build wajib: `npm run build` (`next build --webpack`) yang menghasilkan artefak statis di direktori `out/`.
- **Bahasa & UI Layer:** TypeScript 5, React 19, Tailwind CSS v4 (`@tailwindcss/postcss`), dan `lucide-react` untuk ikon antarmuka.
- **Styling & Sistem Desain:** Dual-theme Light/Dark mengikuti `Design.md` (`teknogame-theme` di `localStorage`, aksen Rose `#ce7c8a` / `#e09aa6`, latar terang `#e9e4e5`, latar gelap `#17181c`), dipadukan lokalisasi `id`/`en` (`teknogame-lang`).
- **Backend / Layanan Eksternal:**
  - **Tanpa Database Server Tradisional untuk Game Tunggal:** Seluruh logika game kasual, skor, dan favorit diproses client-side di `localStorage`.
  - **Supabase (`@supabase/supabase-js` v2 via CDN resmi pada modul game daring & REST pada portal):**
    - `cms_settings`: menyimpan konfigurasi urutan prioritas game dari `/manage-games`.
    - `werewolf_rooms` & `undercover_rooms`: tabel state multipemain berbasis *Optimistic Concurrency Control* (CAS `updated_at`) dan **Supabase Realtime** (`postgres_changes` + `broadcast`).
- **Analitik & Monetisasi:**
  - **Google Analytics 4:** Measurement ID `G-BB3GKDLTSQ` (Stream ID `16391444160`, Stream `Tekno Game`, URL `https://teknotama.com/games/`) dimuat di `<head>` `src/app/layout.tsx`.
  - **Google AdSense:** Publisher `ca-pub-2185327779136938`, file `public/ads.txt` (memuat dual publisher `pub-3146007647541379` & `pub-2185327779136938`), dan komponen slot (`GoogleAdSlot`, `AdCompanion`, `AdBottomAnchor`, `AdNativeTile`, `AdSkyscraper`).

---

## 2. Struktur Direktori & Pemetaan Modul

```text
game/
├── constitution.md                 # Aturan mutlak & release gates proyek
├── spec.md                         # Spesifikasi produk (Apa & Mengapa)
├── plan.md                         # Rencana & arsitektur teknis (dokumen ini)
├── tasks.md                        # Checklist tugas atomik & template fitur
├── AGENTS.md                       # Kebijakan alur kerja SDD 7 tahap untuk AI Agent
├── game-guide.md                   # Standar wajib pembuatan/integrasi game HTML5
├── SEO.md                          # Standar teknis SEO & checklist verifikasi out/
├── Design.md                       # Panduan token warna & tata letak antarmuka
├── game-log.md                     # Log historis tiap game
├── UPDATE.md                       # Changelog SemVer portal utama
├── laporan.md                      # Laporan audit teknis kronologis (sebelum/sesudah)
├── docs/
│   └── specs/<nama-fitur>/         # Spesifikasi SDD terisolasi untuk fitur/game baru
├── public/
│   ├── ads.txt                     # Terproteksi
│   ├── robots.txt                  # Allow /games/, Disallow /games/manage-games
│   ├── .htaccess                   # Rewrite static export, custom 404, X-Robots-Tag iframe
│   ├── images/games/<slug>.webp    # Thumbnail utama rasio 3:2 (600x400)
│   └── games/<slug>/               # Aset game HTML5 (index.html, preview.png, assets/)
├── out/                            # Hasil build statis Next.js (siap deploy/sync)
└── src/
    ├── app/
    │   ├── layout.tsx              # Metadata default, GA4 G-BB3GKDLTSQ, AdSense, JSON-LD WebSite
    │   ├── page.tsx                # Server Component Beranda (Metadata + CollectionPage JSON-LD)
    │   ├── category/[category]/    # SSG per kategori + CollectionPage & BreadcrumbList
    │   ├── play/[slug]/            # SSG per game + VideoGame & BreadcrumbList JSON-LD
    │   ├── manage-games/           # Client admin CMS + layout.tsx (noindex, nofollow)
    │   ├── about/ privacy-policy/ terms/ contact/
    │   ├── not-found.tsx
    │   └── sitemap.ts              # Generator sitemap statis (hanya rute publik aktif)
    ├── components/
    │   ├── ads/                    # Slot Google AdSense & Tekno Partner
    │   ├── game/                   # HomeView, GameHero, GameGrid, GameCard, GameFrame, CategoryView, PlayPageView
    │   └── layout/                 # Navbar, Footer, ClientLayout, TrustPageView
    ├── lib/
    │   ├── site.ts                 # SITE_URL, GAME_BASE_PATH, TEKNOTAMA_REF_URL
    │   ├── games-data.ts           # Single source of truth daftar 22 game & kategori
    │   ├── games-editorial.ts      # Konten editorial unik (story, mechanics, tips, FAQ) ID/EN
    │   ├── cms-supabase.ts         # Pengurutan katalog & dual-cache localStorage
    │   ├── local-storage.ts        # Skor & favorit pemain
    │   └── i18n/                   # Kamus terjemahan ID/EN
    └── types/                      # Definisi TypeScript (Game, Category, Leaderboard, Ads)
```

---

## 3. Kontrak Integrasi Game & Arsitektur Multipemain

### 3.1 Kontrak Portal — Iframe (`src/components/game/GameFrame.tsx`)
- **Resolusi Path:** `${NEXT_PUBLIC_BASE_PATH ?? "/games"}${game.gamePath}` mengarah ke `/games/games/<slug>/index.html`.
- **Sandbox Iframe:** `sandbox="allow-scripts allow-same-origin allow-pointer-lock"` dan `allow="autoplay; fullscreen; pointer-lock"`, menggunakan `loading="lazy"`. (Karena tanpa `allow-modals`, game dilarang memakai `window.alert`/`confirm`/`prompt` dan wajib memakai modal HTML internal).
- **Komunikasi `postMessage`:**
  - Game -> Portal: `window.parent.postMessage({ type: "GAME_OVER", score }, "*")` (atau `GAME_SCORE`) dicatat oleh `GameFrame.tsx` ke `localStorage`.
  - Portal -> Game: mengirim `{ type: "LANG_CHANGE", lang }` saat bahasa diganti.
- **Standar File Game (`game-guide.md`):**
  - Default game kasual wajib *single-file* `public/games/<slug>/index.html` dengan **0 CDN eksternal**.
  - Pengecualian modular multi-file berlaku untuk game multipemain daring berbasis Supabase (`public/games/werewolf/` dan `public/games/undercover/`).
  - Setiap `public/games/<slug>/index.html` wajib memuat `<meta name="robots" content="noindex, follow">` dan tag Google AdSense `ca-pub-2185327779136938`.

### 3.2 Arsitektur Multipemain Daring (`werewolf` & `undercover`)
- **Sinkronisasi State Atomik:** Mutasi room menggunakan `updateRoomStateAtomically` (CAS berbasis perbandingan `updated_at` dengan *retry jitter* acak).
- **Realtime + Catch-Up Tunggal:** Mengandalkan WebSocket Supabase Realtime (`postgres_changes` dan `broadcast` untuk chat hidup/penonton), dilengkapi satu kali `SELECT` catch-up saat channel mencapai status `SUBSCRIBED` (tanpa *polling* berkala). Query pembacaan memakai `.maybeSingle()` untuk mencegah error HTTP `406`.
- **Stabilitas Ronde & Anti Clock-Skew:**
  - Render UI per fase dilindungi kunci fase (`lastWordRevealKey`, `lastDiscussionKey`, `lastVotingKey`, `lastVoteResultKey`, `lastMrWhiteKey`, `lastClueKey`) agar pembaruan Realtime tidak me-reset timer, menghapus target voting, atau mengosongkan input pemain (`#inputMrWhiteGuess` / `#inputClueText`).
  - Deadline fase dihitung berbasis `phase_duration_ms` pada klien (`resolveLocalEndsAt`), dan pemicu auto-timeout dibatasi ke Host atau fallback terhubung (`isHostOrDesignatedFallback`) dengan grace period pada fase tebakan Mr. White.
- **Isolasi Sesi Multi-Tab & Anti-Ghost:** Memakai `sessionStorage` + parameter URL (`?room=...&pid=...`) sampai ke parent frame, `popstate` guard dengan modal internal, `pagehide`/`beforeunload` via `fetch(..., { keepalive: true })`, pemulihan status `disconnected` pada `visibilitychange`, serta migrasi Host dan *auto-cleanup* room selesai.

---

## 4. Tautan Rujukan, SEO Teknis & Deployment

- **Tautan ke Situs Induk (`src/lib/site.ts`):** Konstanta `TEKNOTAMA_REF_URL = "https://teknotama.com/?ref=teknogames"` dipakai seragam di `Navbar.tsx`, `Footer.tsx`, `HomeView.tsx`, `PlayPageView.tsx`, dan `TrustPageView.tsx` tanpa `target="_blank"` atau `rel="noreferrer"` agar navigasi berlangsung di tab yang sama dan data rujukan analytics tetap terkirim.
- **SEO Teknis (`SEO.md`):**
  - Metadata tunggal dikelola lewat Next.js Metadata API pada Server Component (`layout.tsx`, `page.tsx`, `category/[category]/page.tsx`, `play/[slug]/page.tsx`, `manage-games/layout.tsx`) tanpa tag duplikat di `<head>`.
  - JSON-LD menggunakan `WebSite`, `CollectionPage`/`ItemList`, `VideoGame`, dan `BreadcrumbList` tanpa `aggregateRating` palsu.
  - Atribut `alt` deskriptif wajib di `GameCard.tsx` dan `GameHero.tsx`; gambar hero utama menggunakan `fetchPriority="high"`, sedangkan kartu grid dan iframe memakai `loading="lazy"`.
- **Deployment:** Hasil kompilasi statis `out/` di-commit ke branch repo `game` (`main`), lalu disinkronkan oleh workflow portal induk (`Farrel4411l/Magang-Teknotama`) atau diunggah ke `/public_html/games/` di server cPanel/LiteSpeed sambil mempertahankan `ads.txt` dan `.htaccess`.
