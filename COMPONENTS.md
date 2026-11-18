# COMPONENTS.md — Taurra interaction & component spec (pairs with DESIGN.md)
# Motion vocabulary: MICRO = 150-250ms ease-out-quart · ENTRANCE = 400ms rise+fade (12px) ·
# REVEAL = 300-400ms on scroll-enter, stagger 70ms · All transform/opacity only.
# Respect prefers-reduced-motion: disable all non-essential motion.

## 1. BUTTONS
### Primary CTA (Add to Cart / Shop The Polish / Add Duo)
- Desert Rose: bg accent #D97B5A, text #FBF1E5, radius 10px, padding 12-16px 24-28px
- States: default → hover (shine sweep + slight brightness 1.05, 200ms) → active (scale .97,
  150ms, ease-out) → focus-visible (2px ink outline offset 3px) → disabled (40% opacity,
  no pointer) → LOADING (label fades, 16px spinner, min-width locked) → SUCCESS (checkmark
  + "Added" 1.2s then revert; drawer opens instead on PDP ATC)
- Homepage hero CTA keeps idle pulse (5s, 1.025×) — the one exception, it IS the accent
- One primary CTA visible per viewport section (single-accent rule)

### Secondary button (Learn more, secondary offers)
- Surface bg #FBF1E5, 1px border #9E7B6E, ink text; hover: bg → #F5E6D8 (200ms), no lift
### Text links
- Ink text, 1.5px accent underline grows from left on hover (200ms); external: ↗ icon

## 2. STEPPERS & INPUTS
### Quantity stepper (buy box + sticky ATC + drawer)
- 40px hit areas, −/+ 24px icons, value center; press: number rolls (old slides up-out,
  new slides up-in, 180ms); at qty 1 minus REMOVES line in drawer (already built)
- Disabled minus at qty 1 on PDP (no removal there), enabled in drawer
### Form inputs (contact, email capture)
- Borderless: 1px bottom border #9E7B6E → accent on focus (200ms); NO 3px focus ring
  (Nadil rule: no double lines); label floats up 150ms; error: ink text, no red flash

## 3. SWATCHES / VARIANT PICKERS
- Solid circles 32px (PDP: #1A1714 / #9C9C9C / #ECA3B5); selected: 2px ink ring offset 2px,
  ring animates in with scale .8→1 (200ms); hover: ring at 40% opacity
- Duo pair chips: two overlapping 24px circles, selected state same ring logic

## 4. GALLERY / SLIDERS
### PDP gallery
- Main image: crossfade on variant change (250ms); thumbs: 48px, active thumb full
  opacity + 2px ink border, inactive 60%; hover scale 1.05 (150ms)
### Horizontal card sliders (reviews, UGC, related)
- Scroll-snap mandatory; drag with momentum (native touch); desktop: arrows fade in on
  section hover, circle 44px surface bg, hover → accent bg + bone icon (200ms)
- Edge fade masks 48px (surface → transparent, pointer-events none)
- Cards: hover lift -4px + shadow 0 8px 24px rgba(0,0,0,.08) (250ms); no autoplay anywhere
### UGC tiles
- Poster frame with play icon (36px circle, accent bg); click → lightbox modal
  (fade 250ms + video autoplays muted, controls on); ESC/backdrop closes

## 5. CARDS (review, benefit, UGC, reason)
- Surface bg, radius 20px, 24px padding; entrance: REVEAL stagger
- Review cards: avatar 88px circle; verified badge as small check-icon + "| Verified"
- Benefit/hotspot cards: line-art icon 40px ink; hover: icon strokes draw? NO — keep
  static icons (bold thick line-art per Nadil), hover only card lift
  - EXCEPTION (Nadil, 2026-11-17, superseded same day): `taurra_orbit_skinreset` benefit
    icons were briefly an animated ink-SVG set, then replaced with a RASTER matte
    illustration set (icons_v2/, 64px, richer multi-tone Desert Rose palette incl.
    illustration-accent #F2BFA6 — see DESIGN.md) per Nadil's explicit "make them high
    quality... more colors" request. Static (no per-part animation) — the "static icons"
    rule above holds for this section again. Pipeline + prompts: skinreset_icon_pipeline_v2.md.

## 6. HEADER / NAV
- Active page: onyx pill w/ bone text (existing); hover: pill at 8% ink (200ms)
- Header on scroll past hero: gains surface bg + hairline border (250ms ease)
- Cart icon: badge count pops (scale .6→1, 200ms) when count changes
- Mobile menu: slide-down 300ms ease-out-quart, items stagger 40ms

## 7. CART DRAWER
- Opens: slides in from right 300ms cubic-bezier(.32,.72,0,1) + backdrop fade 250ms
- Line item removal: height+opacity collapse 250ms, others reflow smoothly
- Guarantee row + Duo cross-sell (pending build) per stage2_final_spec
- Free-shipping message: text only (no threshold — "Free shipping on all orders")

## 8. ACCORDIONS (FAQ, product info)
- Height animation 300ms ease-out-quart; icon rotates 180° (200ms); only-one-open on PDP
- Material glyph icons unchanged (Nadil rule)

## 9. SECTIONS & SCROLL (GSAP layer)
- Section entrance: fade + 12px rise, ScrollTrigger start 'top 88%', once
- Stagger children 70ms (cards, list items, benefit chips)
- Hero: NO entrance animation on text (instant — LCP); photo static full-bleed
- Ticker: continuous CSS marquee (existing), pause on hover
- Numbers in stats: count-up on first view (600ms, once) — only if statsbar survives restyle

## 10. MODALS / OVERLAYS
- Lightbox + size guide: backdrop blur 4px + fade 250ms; panel scale .96→1
- Toast (add-ons, errors): bottom-center, rise+fade 250ms, auto-dismiss 3s

## 11. STATES RULES (global)
- Every interactive element: focus-visible ring (2px ink, offset 3px) — a11y non-negotiable
- Touch targets ≥44px; hover-only effects have tap equivalents
- Images: explicit width/height (no CLS); lazy below fold; eager on LCP hero
- Buttons never rely on color alone (icon/label always present)

## Prebuilt vs custom
- Buttons/steppers/inputs/accordions: pure CSS + tiny JS (robust, theme-safe)
- Scroll reveals/staggers/count-up: GSAP + ScrollTrigger (CDN asset, registered once,
  init guarded, destroyed cleanly — gsap-performance rules)
- Sliders: native scroll-snap + CSS (no JS carousel library)
- NEVER: settings animations_type (license), app installs, paid libraries
