# Tekno Game Portal UI Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Redesign the public Tekno Game portal UI around its existing game content, with accessible interactions, factual copy, and a black, white, and red system.

**Architecture:** Keep Next.js routes and existing component boundaries. Apply shared visual tokens to the public shell, then update catalog/home and category/detail components without touching game iframe contents or ad-slot structures. Keep CMS ordering optional and expose its real loading/error state while local game data remains available.

**Tech Stack:** Next.js App Router, React, TypeScript, Tailwind CSS 4, existing browser automation, existing i18n dictionaries.

**Spec:** `docs/superpowers/specs/2026-12-07-teknogame-portal-design.md`

## Global Constraints

- Base colors: `--color-black: #101010`, `--color-white: #fffafa`; sole accent: `#D9141D`.
- The CMS order is optional; a failure must not hide the local catalog.
- Do not alter the game content inside any iframe or the structure, position, or configuration of any ad slot.
- Keep Indonesian and English copy in sync; do not write em dashes, unverifiable claims, or statistics without a source.
- Use existing preview assets only; use 600x400 dimensions and a 3:2 reserved ratio.
- Controls remain keyboard operable, visibly focused, named for assistive technology, and at least 44px for touch.
- Preserve the working light/dark toggle and support `prefers-reduced-motion`.
- Add no dependencies and do not write source through patch/replace scripts.
- Record the portal redesign in both `UPDATE.md` files and at the top of `laporan.md`.

## Review Focus

1. **Empty or invalid catalog inputs:** an empty search/filter result must explain how to recover; cover with the catalog browser check.
2. **CMS order unavailable or rejected:** show a useful error and retain the local catalog; cover by intercepting the ordering request.
3. **Storage unavailable or malformed:** distinguish failure from empty scores/favorites; cover by denying storage and seeding invalid JSON.
4. **Missing preview sources:** preserve the image box and show an honest text fallback; cover by failing each image source.
5. **Long titles and keyboard-only use on narrow screens:** wrap without overflow and keep menus operable; cover with 360px viewport, tab navigation, Enter, and Escape.

---

### Task 1: Shared Visual System and Navigation

**Files:**
- Modify: `src/app/globals.css`
- Modify: `src/components/layout/Navbar.tsx`
- Modify: `src/components/layout/Footer.tsx`
- Modify: `src/components/layout/ClientLayout.tsx`
- Modify: `src/lib/i18n/dictionaries.ts`

**Interfaces:**
- Consumes: current `data-theme`, `useTranslation`, and existing route structure.
- Produces: shared design tokens, consistent light/dark surfaces, and keyboard-operable public navigation.

- [ ] **Step 1: Run the baseline browser contract**

  Assert current pages expose the existing theme/language controls and menu; record current failures for palette, focus, mobile overflow, and Escape behavior.

- [ ] **Step 2: Implement shared tokens and shell styling**

  Define the required black/white/red values, remove decorative gradients and secondary accents from public shell styles, retain both themes, add base pointer/focus/reduced-motion rules, and preserve the existing font family.

- [ ] **Step 3: Make navigation behavior complete**

  Add accessible `aria-expanded`/`aria-controls` state, Escape closing and focus restoration for the mobile menu and category dropdown, retain only real destinations, and remove redundant footer navigation groups while keeping the company link.

- [ ] **Step 4: Verify the shell**

  Run browser checks in both themes at narrow and wide viewports. Assert menu opens/closes by keyboard, focus is visible, theme/language controls respond, links resolve, and document width does not exceed the viewport.

### Task 2: Home, Catalog, and Local Data States

**Files:**
- Modify: `src/components/game/HomeView.tsx`
- Modify: `src/components/game/GameHero.tsx`
- Modify: `src/components/game/GameGrid.tsx`
- Modify: `src/components/game/GameCard.tsx`
- Modify: `src/components/game/CategoryChips.tsx`
- Modify: `src/lib/local-storage.ts`
- Modify: `src/lib/cms-supabase.ts`
- Modify: `src/lib/i18n/dictionaries.ts`

**Interfaces:**
- Consumes: `INITIAL_GAMES`, `featured` metadata, `fetchGameOrder`, and local score/favorite storage.
- Produces: a single featured-game action, a factual catalog, stable media boxes, and explicit local-data/CMS failure states.

- [ ] **Step 1: Run failing catalog browser checks**

  Assert the hero CTA opens the first `featured` game, there are no decorative gradients or unsupported game metrics, preview images have dimensions, search/filter expose empty results, and image failure keeps a 3:2 box.

- [ ] **Step 2: Remove decorative/fabricated catalog treatments**

  Use the selected featured game from the existing order, show one primary play action, use actual previews with a labeled text fallback, remove gradients/fake illustration fallbacks/decorative badges, and keep category text and active filter state meaningful.

- [ ] **Step 3: Expose truthful data states**

  Add `readLocalGameData(): { favorites: string[]; scores: Record<string, number>; error: boolean }` in `src/lib/local-storage.ts`. Preserve existing getter APIs for current callers. Change `fetchGameOrder()` to return `Promise<{ order: string[]; status: "ready" | "error" }>`; `HomeView` tracks `"loading" | "ready" | "error"`, keeps the local catalog on error, and provides a retry action.

- [ ] **Step 4: Simplify catalog structure and copy**

  Keep the game catalog as the main content, retain real local scores/favorites and their empty/error states, remove duplicate partner cards and unsupported static statistics, and update both language dictionaries.

- [ ] **Step 5: Verify home and catalog**

  With the browser contract, test valid and empty searches, active category filters, failed CMS request/retry, malformed/blocked local storage, missing preview files, 360px and tablet layouts, and real card/CTA destinations.

### Task 3: Category and Game Detail Surfaces

**Files:**
- Modify: `src/components/game/CategoryView.tsx`
- Modify: `src/components/game/PlayPageView.tsx`
- Modify: `src/components/game/GameFrame.tsx` (outer toolbar and container only; never the iframe document/content)
- Modify: `src/lib/i18n/dictionaries.ts`

**Interfaces:**
- Consumes: existing category routes, localized game descriptions and controls, related game list, and current frame actions.
- Produces: focused category/detail hierarchy, accurate game-specific information, and accessible frame controls outside the game itself.

- [ ] **Step 1: Run failing category/detail browser checks**

  Assert breadcrumbs navigate to real routes, each page has one clear heading, detail copy contains the actual game description/controls rather than generic feature/spec/FAQ claims, recommendations have an empty state, and the iframe source remains unchanged.

- [ ] **Step 2: Simplify category pages**

  Use the category name as the hierarchy, remove decorative category icon colors and extra banner wrappers, retain the ad slot exactly where it is, and keep the existing empty and game-list routes functional.

- [ ] **Step 3: Rebuild detail-page information hierarchy**

  Make the current game and play area primary, keep specific description and controls, remove repeated or unverifiable generic features/specifications/FAQ, show related games only when present, and keep one clear company action.

- [ ] **Step 4: Refine outer game controls only**

  Preserve the iframe URL, sandbox, dimensions, and internal content; retain favorite/share/reload/fullscreen actions and accessible labels while aligning their surrounding controls to the shared palette and touch targets.

- [ ] **Step 5: Verify category and game detail**

  Test breadcrumbs, category cards, related-game links, all outer toolbar controls, keyboard focus/order, reduced motion, missing/empty related data, and no horizontal overflow at 360px, tablet, and desktop sizes.

### Task 4: Integrated Verification and Project Records

**Files:**
- Modify: `UPDATE.md`
- Modify: `game/UPDATE.md`
- Modify: `laporan.md`
- Verify: affected public routes and preserved ad/game boundaries

- [ ] **Step 1: Run lint and production build**

  Run `npm run lint` and `npm run build`; report any pre-existing lint failure by rule/file and do not modify unrelated issues.

- [ ] **Step 2: Run the full isolated-browser pass**

  Exercise each visible interactive control, both themes, both languages, mobile/tablet/desktop widths, keyboard navigation, empty/error states, and console output. Confirm ad-slot structure and iframe document are unchanged.

- [ ] **Step 3: Verify contrast and media constraints**

  Compute text contrast for each actual foreground/background pair, confirm 4.5:1 normal and 3:1 large text, verify focus/non-text boundaries, preview dimensions, 3:2 reservation, and high-priority non-lazy hero image.

- [ ] **Step 4: Update project records**

  Record this portal-wide redesign as SemVer `4.0.0` in both update logs and prepend the required dated report entry in `laporan.md`.

- [ ] **Step 5: Commit only this task's changes**

  Do not stage pre-existing edits or generated `out/` changes. Stage only reviewed source, documentation, and project-log changes, then commit with the required co-author trailer.
