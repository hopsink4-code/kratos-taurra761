# Task: Build "Taurra Hero Pro" — a reverse-engineered premium hero section

Build a NEW Shopify OS 2.0 section at `sections/taurra-hero-pro.liquid` for the Shrine Pro theme. It reverse-engineers the feature set of Section Store's "Hero Pro" (we saw their marketing screenshot; do NOT copy their code — write ours natively, Shrine-styled). This is the store's premium hero: media options, overlay control, rich content stack (badge, rating, feature icons, dual CTA, guarantee), full positioning control.

## Feature requirements (all must be schema-driven settings)

### Background media
- `media_type` select: Image / Video (mp4 URL or Shopify-hosted video) / Solid color / Gradient
- image: image_picker (+ image_picker for mobile variant, optional)
- video: video + optional poster image; autoplay muted loop (playsinline)
- color: color setting
- gradient: two color settings + angle range (0-360)
- **overlay darkness**: range 0-90 (%) with color_picker for overlay color (default onyx #26241F)

### Banner size
- `height_mode` select: Full screen / Fixed pixels / Auto (fits content)
- fixed pixel height: range 300-1000 (both desktop + separate mobile range 250-700)

### Content positioning
- horizontal alignment: left / center / right
- vertical alignment: top / middle / bottom
- content max width: range 400-800px slider
- mobile: content ALWAYS centers (text-align center under 750px) — Nadil's standing rule

### Content stack (top to bottom)
1. **Badge tag** (optional): small pill, setting text (e.g. "NOW ON SALE"), uppercase, letter-spaced, bone bg 12% opacity + bone border 30%
2. **Heading**: text, serif elegance — use `font-family: 'DM Serif Display', serif` via a scoped @import in the section's <style> (Google Fonts import is fine); size h0-scale, bone color
3. **Subheading** (optional): body text
4. **Rating row** (optional): star SVGs (inline, clay #B98B6F fill) + text like "4.8/5 based on 115,130 reviews" (two text settings: rating_value, reviews_text). Render stars from rating_value: round to nearest half, 5 stars max, filled/partial/empty via two overlapped SVG paths or unicode ★ with a clipped overlay.
5. **Feature icons** (optional, up to 4 blocks): each block = material icon name (use Shrine's `material-symbols-outlined` span like other Shrine sections do) + short text. Rendered as a horizontal row of icon+label chips.
6. **Dual CTA buttons**: primary (label + link, solid clay #B98B6F pill, bone text, hover = darker #A67856 + lift translateY(-2px), active = pressed scale(0.98)) + secondary (label + link, dark translucent onyx pill with bone text, hover = lightens). Both optional (hide if label empty).
7. **Guarantee text** (optional): small line under CTAs, e.g. "30-Day Money-Back Guarantee", with a tiny inline check icon.

### Structure/technical rules
- Section file: `sections/taurra-hero-pro.liquid` with full `{% schema %}` (name "Taurra Hero Pro", max_blocks 4 for the feature-icon block type `feature`).
- ALL styles scoped under a section-unique class: `.thp--{{ section.id }}` (use `{% assign thp_id = section.id %}`) so multiple instances can't clash. Put the <style> INSIDE the section file (this is how custom sections ship self-contained).
- Responsive: mobile (<=749px) always centers content, heading uses clamp(30px, 8vw, 44px), feature chips wrap.
- Text color: bone #FAF7F2 for all content over media; if background mode is solid/gradient with a LIGHT color chosen, add a `text_color` select (Bone / Onyx) and flip the palette.
- Accessibility: aria-hidden on decorative star SVGs, alt via image_picker's built-in alt, video `aria-hidden="true"`, buttons are real <a> elements.
- Performance: image via `image_url` with width 2000 + srcset 800/1200/2000; video only when media_type is video; no external JS — pure CSS + inline SVG.
- Do NOT touch `config/settings_data.json` or any existing file. NEW file only.
- Run `shopify theme check` after; ZERO new offenses in the new file (Shrine's ~222 baseline is pre-existing, elsewhere).
- Do NOT push to Shopify — @taurra-shop pushes via Admin API.

## Report back
- The full schema settings list
- Confirmation theme check passes (no new offenses referencing taurra-hero-pro.liquid)
- Any Shrine quirks you hit
