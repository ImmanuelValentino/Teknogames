# Popular CTA Hover Contrast Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the "Lihat yang Populer" CTA readable while hovered in dark mode without changing its existing hover treatment.

**Architecture:** Add one dark-mode hover rule in `globals.css` so dark text overrides the dark-mode base color only during hover. Keep the existing near-white background, brand-red border, normal state, and light mode unchanged.

**Tech Stack:** Next.js, CSS, isolated headless Chrome.

**Spec:** `docs/superpowers/specs/2026-12-09-popular-cta-hover-design.md`

## Global Constraints

- Dark-mode hover text uses `#101010` on `#fffafa`, with border `#d9141d`.
- Normal dark mode and all light-mode states remain unchanged.
- The CTA label and `#katalog` destination remain unchanged.
- Update SemVer to `3.24.11` in both changelogs and add a report at the top of `laporan.md`.
- Do not alter ad slots, `ads.txt`, or environment configuration.

## Review Focus

- Dark-mode hover text reaches at least 4.5:1 contrast; verify with computed styles in isolated headless Chrome.
- Dark-mode normal and light-mode hover remain readable and retain their existing colors.
- The CTA still targets the existing catalog section.

---

### Task 1: Restore Popular CTA Hover Text Contrast

**Files:**
- Modify: `src/app/globals.css`
- Modify: `UPDATE.md`
- Modify: `game/UPDATE.md`
- Modify: `laporan.md`
- Regenerate: `out/*`

**Interfaces:**
- Consumes: `.home-hero a[href="#katalog"]` and the existing dark-mode `--ink` rule.
- Produces: a dark-mode hover state with dark text, near-white background, and red border.

- [ ] **Step 1: Run the browser regression assertion before the CSS change**

Use isolated headless Chrome to hover `.home-hero a[href="#katalog"]` in dark mode. Assert that the text/background contrast is at least 4.5:1, and record the label, colors, and `href`.

- [ ] **Step 2: Verify the expected failure**

Expected: the assertion fails at 1:1 because both text and background are `rgb(255, 250, 250)`. Confirm dark normal and light hover remain above 4.5:1.

- [ ] **Step 3: Add the minimal dark-mode hover override**

In `src/app/globals.css`, set `color: #101010` for `html[data-theme="dark"] .home-hero a[href="#katalog"]:hover`. Do not change the existing background, border, markup, or normal-state rules.

- [ ] **Step 4: Verify the browser assertion**

Expected: dark hover uses `rgb(16, 16, 16)` text over `rgb(255, 250, 250)` with at least 4.5:1 contrast; dark normal, light hover, label, and destination remain unchanged.

- [ ] **Step 5: Update release notes**

Add version `3.24.11` to `UPDATE.md` and `game/UPDATE.md`, and add a timestamped report to the top of `laporan.md`.

- [ ] **Step 6: Build and verify**

Run `npm run build`. Verify the built static export still meets the dark-hover, dark-normal, and light-hover assertions.

- [ ] **Step 7: Commit**

Commit the CSS, release notes, report, and regenerated export with a `fix:` message and the required co-author trailer.
