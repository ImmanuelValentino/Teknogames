# Home section spacing design

## Intent
Use a consistent 16px gap between content sections on the home page to make the page feel more compact and even.

## Chosen approach
Set the outer spacing of each adjacent home content section to `mb-4` (16px). The user chose this compact option over 24px balanced spacing and 32px spacious spacing.

## Scope
- Set the hero section bottom margin to `mb-4`.
- Keep catalog, leaderboard, and favorites at `mb-4`.
- Change the about card and partner services section from `mb-6` to `mb-4`.
- Keep the partner panel's bottom margin, since it is the final section and not a gap between sections.

## Constraints and non-goals
- Do not move, remove, or change the ad slot or its reserved spacing; it may add its own spacing when enabled.
- Do not change section-internal spacing, card spacing, card dimensions, or page top padding.
- Do not change section content or styles beyond outer spacing.
