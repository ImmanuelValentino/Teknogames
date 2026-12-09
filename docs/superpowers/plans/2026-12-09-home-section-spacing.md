# Home section spacing Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Use a consistent 16px gap between adjacent home content sections.

**Architecture:** Keep the existing section components and Tailwind spacing utilities. Change only the outer margins that differ from `mb-4`; leave section internals and the ad slot untouched.

**Tech Stack:** Next.js, React, Tailwind CSS, Playwright browser tooling.

**Spec:** `docs/superpowers/specs/2026-12-09-home-section-spacing-design.md`

## Global Constraints

- Use `mb-4` (16px) for spacing between home content sections.
- Do not move or alter the AdSense slot or its reserved spacing.
- Do not change section-internal spacing, cards, or page top padding.
- Update both SemVer logs to `3.24.8` and regenerate `out/*`.

## Review Focus

- The hero, catalog, leaderboard, favorites, about, and partner-services sections use the 16px outer gap.
- Keep the final partner panel's existing bottom margin because it is not an inter-section gap.
- If enabled, the ad slot retains its own 24px spacing and may make the hero-to-catalog distance larger.
- Confirm mobile layout has no new horizontal overflow.

---

### Task 1: Normalize home section spacing

**Files:**
- Modify: `src/components/game/GameHero.tsx`
- Modify: `src/components/game/HomeView.tsx`
- Modify: `UPDATE.md`
- Modify: `game/UPDATE.md`
- Modify: `laporan.md`
- Regenerate: `out/*`
- Test: Browser assertions at desktop and mobile widths

**Interfaces:**
- Consumes: Existing home section components and Tailwind spacing classes.
- Produces: 16px margins between adjacent content sections, without changing internal section layout.

- [ ] **Step 1: Verify the current margins fail the target**

Read computed `margin-bottom` for the hero, about card, and partner-services section. Expect values other than 16px before implementation.

- [ ] **Step 2: Apply the 16px outer spacing**

Set the `GameHero` section, about card, and partner-services section to `mb-4`. Keep the catalog, leaderboard, and favorites at their existing `mb-4`; do not change the partner panel bottom margin or ad slot.

- [ ] **Step 3: Verify browser spacing**

Check computed outer margins are 16px for each inter-section boundary, the ad slot remains unchanged, and there is no horizontal overflow at 390px.

- [ ] **Step 4: Build, document, and commit**

Run `npm run build` and `git diff --check`; update both changelogs and the top of `laporan.md`, then commit the code and regenerated export.
