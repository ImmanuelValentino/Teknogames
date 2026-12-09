# Compact home hero design

## Intent
Make the home hero shorter and more focused on its call to action, while leaving featured game cards unchanged.

## Design read
Reading this as a bilingual game-discovery portal for casual players, using TeknoGame's brand red for the primary focal point; ENERGY 2 / RHYTHM 2 / MOTION 1.

The compact spacing gives the headline and play action more focus; `#d9141d` follows the requested brand color and ties the headline emphasis to the primary CTA.

## Scope
- Remove the “Game Online Gratis Tanpa Download – TeknoGame” badge.
- Reduce the hero’s bottom padding, internal vertical spacing, and gap before the catalog.
- Emphasize both “Dimulai Di Sini.” and the “Jelajahi Permainan” button with brand red `#d9141d`.
- Keep the secondary CTA and all featured game card markup and styling unchanged.
- Preserve the existing light/dark hero styling when changing its spacing classes.

## Approaches
- Emphasize only the headline’s final line: minimal change, but leaves the primary CTA less prominent.
- Emphasize only the primary button: clear action, but leaves the headline treatment unchanged.
- Emphasize both the final headline line and primary button: selected by the user; connects the message to its action.

## Constraints
Apply the changes to the existing `GameHero` component and related translations/styles. Do not change catalog cards or featured game cards.
