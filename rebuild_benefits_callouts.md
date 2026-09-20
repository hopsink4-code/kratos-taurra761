# Task: REBUILD taurra-benefits-pro.liquid — MANSCAPED-style callout layout

The current version is WRONG — it hides features behind click interactions.
Nadil wants the MANSCAPED pattern: ONE product image with feature callouts
ALWAYS VISIBLE around it. Rewrite the section file completely.

## THE EXACT LAYOUT (from the MANSCAPED reference Nadil approved)

### Desktop (>=990px)
A large product image (pink scrubber render) centered in the section.
4 feature callouts arranged AROUND the image:
- 2 on the LEFT side of the image (upper-left, lower-left)
- 2 on the RIGHT side of the image (upper-right, lower-right)

Each callout = a vertical stack:
1. Circular close-up image (120px, clay 2px border, rounded)
2. Title below it (DM Sans 600, onyx, 16px)
3. Short description below the title (DM Sans 400, onyx 90%, 13px, max 2 lines)

A thin clay line (1px, ~60-100px long) connects each callout's inner edge
to a small clay dot (8px) placed at the exact feature point ON the product
image. The line angles from the callout toward the product.

### Mobile (<750px)
The product image on top. The 4 callouts stack BELOW it in a 2x2 grid
(no connecting lines needed on mobile — just the circular images + titles).
Each callout: circular image (80px) centered + title + description centered.

### Section header
- Badge pill "WHY IT'S BETTER" (clay bg, bone text)
- Two-tone heading: "Explore The Polish." (DM Sans bold onyx) + "Feature by feature." (italic DM Serif Display clay)
- Both via section settings

### Product image
- Large: ~420x420px on desktop, fills the column
- object-fit: contain, 1:1 aspect ratio (square render works best for hotspot positioning)
- Section setting: `main_image` (image_picker) — @taurra-shop wires it

### Feature callout positions (desktop)
The 4 callouts are positioned ABSOLUTELY around the product image using CSS:
- Callout 1 (Chevron Texture): left side, upper — image at left:-20px relative to product, title/desc below
- Callout 2 (Hanging Hook): right side, upper — image at right:-20px
- Callout 3 (Grip Pad): left side, lower
- Callout 4 (Bristle Edges): right side, lower

Use a CSS grid or absolute positioning. The product image sits in the center.
Each callout is positioned at a fixed offset (left: -140px, top: 60px, etc.).
The connecting line is a simple CSS ::after on the callout — a 1px clay line
that extends from the callout edge toward the product, with a small dot at
the product end. The dot position on the product is approximate (not pixel-perfect
hotspot targeting — just visually pointing at the right area).

### Connecting lines (visual approach)
Each callout has a ::after pseudo-element:
- width: 60-80px (desktop), 1px height
- background: #B98B6F
- positioned to extend from the callout's inner edge toward the product
- a 8px clay dot at the far end (on the product)
- Rotate/transform the line per callout position to angle it toward the right
  feature point on the product

### Schema (same as current but simpler)
- Settings: badge_text, heading_main, heading_accent, main_image (image_picker),
  section_bg (color, default #FAF7F2), padding_top/padding_bottom (step 4)
- Blocks: `feature` (max 4): title, description, image (image_picker)
- NO hotspot_x/hotspot_y needed — the positions are fixed CSS
- Preset: 4 features with the copy below, blank images (wired by @taurra-shop)

### Preset copy (4 features)
1. "Chevron Texture" — "Raised V-pattern bristles deliver enhanced lather and gentle exfoliation." — line points to the chevron face
2. "Hanging Hook" — "Built-in hook lets it dry itself after every shower. Never sits in a wet puddle." — line points to the hanging hole at the top
3. "Grip Pad" — "Soft-touch center grip stays secure even with soapy hands." — line points to the central grip
4. "Bristle Edges" — "Soft silicone nubs on the edges reach every contour." — line points to the bristle edge

### Feature close-up images (wired by @taurra-shop)
1. shopify://shop_images/polish-review-photo-3.jpg (bristle close-up)
2. shopify://shop_images/hero-polish-zellige.png (hook scene)
3. shopify://shop_images/final-01-hero_8e42ea77-bb7e-4957-acc0-f348fb158749.png (grip visible)
4. shopify://shop_images/polish-review-photo-1.jpg (bristles in sink)

### Mobile (<750px)
- Product image on top (full width, ~300px)
- Below: 2x2 grid of callouts (circular image centered + title + description)
- NO connecting lines on mobile (too cramped — just show the callouts cleanly)
- All centered

### Technical rules
- Scoped styles `.tbp--{{ section.id }}`, <style> inside the section file
- NO JavaScript needed — this is a purely visual/static layout (no interactions)
- NO horizontal overflow at any width (position:relative on containers)
- Do NOT touch config/settings_data.json or any existing file
- `shopify theme check`: zero new offenses
- Commit locally, do NOT push

## Report
The exact CSS approach for the callout positioning + connecting lines,
theme check result.
