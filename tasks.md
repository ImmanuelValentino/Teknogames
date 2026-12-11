# ATOMIC TASKS — TEMPLATE & DAFTAR TUGAS TEKNOGAMES

> **Panduan Penggunaan (Stage 5 Workflow SDD):**  
> Setiap fitur baru atau game baru wajib dipecah menjadi tugas-tugas atomik berukuran kecil sebelum tahap implementasi dimulai. Gunakan folder terpisah `docs/specs/<nama-fitur>/tasks.md` untuk inisiatif fitur baru atau gunakan daftar di bawah ini untuk pelacakan tingkat repositori.

---

## Template Tugas Atomik (Salin ke `docs/specs/<nama-fitur>/tasks.md`)

```markdown
# Tasks: <Nama Fitur / Game>
Referensi: [spec.md](./spec.md) | [plan.md](./plan.md) | [constitution.md](../../../constitution.md)

## Fase 1 — Persiapan & Kontrak Data
- [ ] T1.1: <Tugas spesifik 1 file/modul>.
  - Ref: `spec.md` §..., `plan.md` §...
  - Done when: <Kondisi terukur selesai + 0 TS error>.

## Fase 2 — Implementasi Inti
- [ ] T2.1: <Tugas spesifik 1 komponen/fungsi>.
  - Ref: `spec.md` §..., `plan.md` §...
  - Done when: <Perilaku nyata berfungsi pada desktop & mobile 360x800>.

## Fase 3 — Integrasi, Audit & Rilis
- [ ] T3.1: Verifikasi Zero-Emoji, Zero Console Error, dan aturan `SEO.md` / `game-guide.md`.
  - Done when: Teruji di browser Chrome terisolasi dengan 0 error.
- [ ] T3.2: Perbarui `UPDATE.md`, `game/UPDATE.md`, `laporan.md`, (`game-log.md`), jalankan `npm run build`, dan `git commit`.
  - Done when: `npm run build` exit 0 dan seluruh perubahan ter-commit.
```

---

## Backlog & Status Tugas Repositori Teknogames

### Baseline Operasional Portal & Kualitas (Selesai)
- [x] **T0.1 — Deduplikasi Metadata & Infrastruktur SEO Portal:**
  - Ref: `spec.md` §4.4, `plan.md` §4, `SEO.md` §2–4.
  - Done when: `out/index.html`, `out/category/*.html`, dan `out/play/*.html` masing-masing memiliki tepat 1 `<title>`, 1 `<meta name="description">`, 1 `<link rel="canonical">`, JSON-LD valid tanpa `aggregateRating`, `robots.txt` tersedia, dan `/manage-games` + `public/games/*/index.html` berstatus `noindex`.
- [x] **T0.2 — Halaman Kepercayaan Google AdSense & Konten Editorial Unik:**
  - Ref: `spec.md` §3.3, §3.5, `plan.md` §1–2.
  - Done when: Rute `/about`, `/privacy-policy`, `/terms`, dan `/contact` ter-export, tertaut di `Footer.tsx`, dan seluruh 22 game memiliki konten editorial unik di `src/lib/games-editorial.ts`.
- [x] **T0.3 — Stabilitas Multiplayer Undercover (Mr. White & Anti-Skip Voting):**
  - Ref: `spec.md` §3.4, §4.3, `plan.md` §3.2.
  - Done when: Pengujian E2E 5 browser Chrome terisolasi bersamaan (Ronde 1 eliminasi & input tebakan Mr. White -> Ronde 2 clue & voting -> Game Over) lolos dengan 0 console error.
- [x] **T0.4 — Pemasangan GA4 `G-BB3GKDLTSQ` & Referral Link Teknotama:**
  - Ref: `spec.md` §3.1, `plan.md` §1, §4.
  - Done when: `out/index.html` memuat `gtag.js` ID `G-BB3GKDLTSQ` dan seluruh CTA ke Teknotama memakai `https://teknotama.com/?ref=teknogames` tanpa `target="_blank"`.

### Migrasi Spec-Driven Development (Aktif Dikerjakan)
- [x] **T1.1 — Audit Seluruh Dokumen Eksisting:**
  - Ref: `AGENTS.md`, `PRD.md`, `Design.md`, `TEKNOGAME_DEVELOPMENT_GUIDE.md`, `game-guide.md`, `SEO.md`, `UPDATE.md`, `laporan.md`.
  - Done when: Seluruh aturan, visi produk, arsitektur teknis, dan constraint terinventarisasi akurat sesuai kondisi kode terkini.
- [x] **T1.2 — Pemisahan 4 Dokumen Inti SDD:**
  - Ref: `constitution.md`, `spec.md`, `plan.md`, `tasks.md`.
  - Done when: Keempat dokumen dibuat lengkap; `spec.md` bebas istilah teknis implementasi; `plan.md` dan `constitution.md` konsisten dengan `game-guide.md` dan `SEO.md`.
- [x] **T1.3 — Deprekasi `PRD.md` & Pembaruan `AGENTS.md` (7-Stage SDD Workflow):**
  - Ref: `PRD.md`, `AGENTS.md`.
  - Done when: `PRD.md` ditandai *Deprecated* menunjuk ke `spec.md` & `plan.md`, dan `AGENTS.md` mewajibkan alur 7 tahap (`constitution` -> `specify` -> `clarify` -> `plan` -> `tasks` -> `analyze` -> `implement`) plus pengecualian bugfix `<= 2` file.
- [x] **T1.4 — Cross-Artifact Audit, Log Rilis, Build & Commit:**
  - Ref: `constitution.md` §7.
  - Done when: 0 inkonsistensi lintas dokumen, 0 emoji, `UPDATE.md`, `game/UPDATE.md`, dan `laporan.md` terbarui, `npm run build` sukses, dan perubahan ter-commit ke `main`.
