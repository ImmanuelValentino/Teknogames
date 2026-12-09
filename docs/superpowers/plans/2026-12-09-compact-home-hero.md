# Compact home hero Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Tighten the home hero, remove its badge, and focus visual emphasis on the headline CTA and primary button without changing featured game cards.

**Architecture:** Keep the existing `GameHero` component and translation dictionary. Use the existing `home-hero` class as the stable CSS scope while adjusting spacing, remove badge-only styles, and verify both themes at desktop and mobile widths.

**Tech Stack:** Next.js, React, TypeScript, Tailwind CSS, Playwright browser tooling.

**Spec:** `docs/superpowers/specs/2026-12-09-compact-home-hero-design.md`

## Global Constraints

- Use brand red `#d9141d` for the final headline line and primary CTA.
- Do not change featured game card markup or styling.
- Do not add dependencies.
- Keep Indonesian and English copy behavior valid.

## Review Focus

- Badge copy must be absent in Indonesian and English; remove its translations and unused icon import.
- Headline and primary CTA must remain readable and responsive at desktop and mobile widths.
- Final headline line and primary button must use `#d9141d`; secondary CTA remains unchanged.
- Primary and secondary destinations must remain `/play/${mainHero.slug}` and `#katalog`.
- Featured card dimensions and classes must remain unchanged.

---

### Task 1: Compact and focus the home hero

**Files:**
- Modify: `src/components/game/GameHero.tsx`
- Modify: `src/lib/i18n/dictionaries.ts`
- Modify: `src/app/globals.css`
- Modify: `UPDATE.md`
- Modify: `game/UPDATE.md`
- Modify: `laporan.md`
- Regenerate: `out/*`
- Test: Browser checks on `/games`

**Interfaces:**
- Consumes: Existing `GameHero` props, `t.hero` translations, and brand color `#d9141d`.
- Produces: Same hero links and featured game cards, with a tighter container and CTA-focused styling.

- [ ] **Step 1: Verify the current hero fails the requested visual checks**

At desktop (1440px wide) and mobile (390px wide), verify the badge is present, the headline/primary CTA do not both use brand red, and record the hero-to-catalog gap and card bounds as the baseline.

- [ ] **Step 2: Remove the badge and its unused copy/style**

Remove the badge markup and `Sparkles` import from `GameHero.tsx`, remove `hero.badge` from both locales in `dictionaries.ts`, and delete the now-unused `.home-hero-badge` rules in `globals.css`.

- [ ] **Step 3: Tighten the hero container without changing game cards**

In `GameHero.tsx`, reduce section bottom margin from `mb-12` to `mb-8`, use asymmetric container padding (`px-6 pt-6 pb-4 sm:px-10 sm:pt-8 sm:pb-5 lg:px-12 lg:pt-8 lg:pb-5`), and reduce the left column vertical spacing from `space-y-6` to `space-y-4`. Add the existing `home-hero` class to the box and migrate its theme-specific CSS selectors from the spacing-dependent `.mb-12` scope to `.home-hero`. Remove obsolete badge-only rules. Leave both featured card links and their classes unchanged.

- [ ] **Step 4: Emphasize the headline CTA and primary button**

Set the `title2` span color to `#d9141d` without the gradient, and give the primary CTA a `#d9141d` background with white text and a darker red hover state. Keep the secondary CTA unchanged.

- [ ] **Step 5: Verify the browser states**

At desktop and mobile widths in light and dark themes, confirm the badge is absent, the hero-to-catalog gap is smaller, both CTA targets use brand red, theme contrast is preserved, there is no horizontal overflow, and links remain unchanged. Confirm desktop card dimensions match the baseline and card classes remain unchanged at both widths.

- [ ] **Step 6: Build and check the diff**

Run `npm run build` and `git diff --check`; expect a successful build and no whitespace errors.

- [ ] **Step 7: Update SemVer/report and commit**

Add patch version `3.24.5` to both update logs and a new entry at the top of `laporan.md`; include the regenerated export. Commit with `fix: rapatkan hero dan pertegas CTA`.
