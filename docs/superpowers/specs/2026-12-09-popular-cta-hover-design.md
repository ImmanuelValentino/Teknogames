# Popular CTA Hover Contrast

## Intent

Keep the "Lihat yang Populer" CTA readable when hovered in dark mode while restoring its existing white-background, red-border hover treatment.

## Goals and non-goals

- On dark-mode hover, use dark text on the existing near-white background.
- Keep the normal dark-mode appearance and all light-mode states unchanged.
- Do not change the CTA label, destination, size, or layout.

## Approaches

1. Add a dark-mode hover text color that matches the existing light hover state. Selected because it fixes the specificity conflict with one focused CSS rule.
2. Change the dark-mode hover background to a dark or red surface and retain light text. Not selected because it would replace, rather than restore, the existing hover treatment.

## Constraints

The CTA must remain readable at WCAG AA contrast, keep its existing `#d9141d` hover border, and retain its `#katalog` destination.
