# Task: Remove the left-side veil gradient on the homepage hero (CSS fix)

## Diagnosis (from live DOM, verified twice)
`sections/slideshow-hero.liquid` (or `assets/base.css`) has a rule that puts a
horizontal bone-colored gradient on `.hero-slide` via `::after`:

    .hero-slide::after (or equivalent) {
      background: linear-gradient(90deg, rgb(250,247,242) 0%, rgb(250,247,242) 34%,
                  rgba(250,247,242,0.94) 44%, rgba(250,247,242,0.75) 52%, ... transparent);
    }

This paints a whitish veil over the LEFT ~half of the hero photo. The user wants it
GONE: the full photo must be visible edge to edge with NO veil on the left (and none
anywhere else either). The only allowed fade is whatever the header/menu band itself
has (that is separate — do not touch the header).

NOTE: the `.button--primary::after` shine-sweep gradient is UNRELATED (CTA hover
animation) — leave it alone.

## Steps
1. Find the rule: grep the repo for `hero-slide` `::after` rules containing
   `linear-gradient(90deg` / `250, 247, 242` (likely in `assets/base.css` or inline in
   `sections/slideshow-hero.liquid`). Also check for any `mask-image` on hero layers.
2. REMOVE that left-veil rule entirely (do not repurpose it).
3. Run `shopify theme check` in repo root — confirm zero NEW offenses in files touched
   (baseline ~222 pre-existing Shrine offenses is fine).
4. Commit: "Hero: remove left-side veil gradient — full photo edge to edge".
5. Report exactly which file + line the rule lived in.

## Do NOT
- Do NOT touch settings_data.json / animations_type
- Do NOT touch templates (index.json etc.)
- Do NOT touch the CTA shine animation or the header/menu styles
- Do NOT add any replacement overlay

(The store-side push will be done by @taurra-shop after review.)
