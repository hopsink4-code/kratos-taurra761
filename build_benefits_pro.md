# Task: Build "taurra-benefits-pro.liquid" — interactive hotspot benefits section (Option A)

Build a NEW Shopify OS 2.0 section at `sections/taurra-benefits-pro.liquid`. This is an
interactive hotspot benefits section: a large product image in the center with 4-5
clickable/pulsing hotspot dots. Clicking a dot reveals a circular feature image + title +
description, connected by a thin clay line to the exact spot on the product.

## Reference
MANSCAPED's product page uses this exact pattern: central product image, 4 circular
callout images with golden connecting lines, each with title + subtitle. We use our
own brand (clay/bone/onyx) instead of their gold.

## Design specification

### Layout
- Desktop (>=990px): two-column. LEFT = large product image (pink scrubber render,
  ~500x500px) with hotspot dots positioned at percentage coordinates. RIGHT = the
  ACTIVE feature's detail panel (circular close-up image + title + description).
  Clicking a different hotspot switches the detail panel.
- Tablet (750-989px): same as desktop but the image and panel stack or shrink.
- Mobile (<750px): product image on top with dots; tapping a dot reveals the
  feature panel BELOW the image (slides in). All content centers.

### Hotspot dots
- Positioned via percentage coordinates (left%, top%) on the product image
- Visual: 28px circle, clay #B98B6F background, bone border 2px, with a subtle
  pulsing animation (scale 1 → 1.2 → 1, 2s infinite, only on the active/next hotspots)
- On hover/active: dot expands slightly, background goes darker clay #A67856
- Active dot has a small clay line/tail pointing toward its feature area (optional
  visual polish if easy)

### Feature detail panel
- Circular feature image: 180px desktop / 140px mobile, border-radius 50%,
  2px clay border, object-fit cover
- Title: DM Sans 600 16-18px onyx
- Description: DM Sans 14px onyx 90% opacity, max 3 lines
- The detail panel transitions: fade-in + slight translateY when switching features

### Hotspot features (5 total, schema blocks)
Each block = `feature` with:
- `title` (text)
- `description` (textarea, 1-2 sentences)
- `image` (image_picker — close-up crop showing that feature)
- `hotspot_x` (range 0-100, step 1) — horizontal position % on the product image
- `hotspot_y` (range 0-100, step 1) — vertical position % on the product image

Default preset (wired in the section's preset):
1. "Chevron Texture" — "Raised V-pattern bristles deliver enhanced lather and gentle exfoliation." — hotspot at x:55, y:40
2. "Hanging Hook" — "Built-in hook lets it dry itself after every shower. Never sits in a wet puddle." — hotspot at x:50, y:5
3. "Grip Pad" — "Soft-touch center grip stays secure even with soapy hands." — hotspot at x:50, y:60
4. "Bristle Edges" — "Soft silicone nubs on the edges reach every contour." — hotspot at x:30, y:45
5. "Hanging Hole" — "Hang it anywhere — shower hook, towel ring, or drawer knob." — hotspot at x:50, y:12

The product image itself is a section setting: `main_image` (image_picker).
Leave the preset image blank — @taurra-shop will wire it to:
shopify://shop_images/final-01-hero_8e42ea77-bb7e-4957-acc0-f348fb158749.png

For the feature close-up images, leave the preset blank too — @taurra-shop wires:
1. Chevron texture → shopify://shop_images/polish-review-photo-3.jpg (bristle close-up)
2. Hanging hook → shopify://shop_images/hero-polish-zellige.png (hook scene crop)
3. Grip pad → shopify://shop_images/final-01-hero_8e42ea77-bb7e-4957-acc0-f348fb158749.png (grip visible)
4. Bristle edges → shopify://shop_images/polish-review-photo-1.jpg (bristles in sink)
5. Hanging hole → shopify://shop_images/polish-ritual-3-rinse.png (hanging clean)

### Interaction (JS — inline <script>, ~30 lines)
- Click a hotspot → set it active, populate the detail panel with that feature's
  data, fade in
- Default state: first feature is active on page load
- On mobile: clicking a hotspot shows the panel below the image (slide down)
- No external libraries. Pure vanilla JS. Handles multiple section instances
  (scoped by section.id).

### Header
- Badge pill: "WHY IT'S BETTER" (clay bg, bone text, uppercase, letter-spaced)
- Two-tone heading: "Explore The Polish." (DM Sans bold onyx) + "Feature by feature." (italic DM Serif Display clay)
- Both via section settings

### Schema
- Settings: badge_text, heading_main, heading_accent, main_image (image_picker),
  section_bg (color, default #FAF7F2), padding_top/padding_bottom (step 4)
- Blocks: `feature` (max 5): title, description, image, hotspot_x, hotspot_y
- Preset: 5 features filled with the copy above, blank images

### Technical rules
- Scoped styles: `.tbp--{{ section.id }}` prefix, <style> INSIDE the section file
- Scoped JS: IIFE with the section id as a namespace
- Mobile (<750px): stack everything, center, dots still clickable
- Accessibility: hotspots are <button> elements with aria-labels, detail panel
  has role="region" + aria-live="polite", images have alt from image_picker
- NO horizontal overflow at any width (remember the sr-only containment bug —
  position:relative on relative wrappers)
- Do NOT touch config/settings_data.json or any existing file
- `shopify theme check`: zero new offenses
- Commit locally, do NOT push to Shopify

## Report
Schema/block list, JS approach, theme check result, any Shrine quirks hit.
