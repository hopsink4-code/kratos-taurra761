# Task: Update the benefits mockup to use the REAL product images

Update `/Users/nadilperera/Taurra/Website/shrine-work/mockups/benefits-manscaped-v1.html`:

1. **Main stage product image**: replace the inline SVG placeholder with the real cutout
   `/tmp/polish_cutout_clean.png` (transparent PNG, 599x775, pink scrubber).
   Embed it as a base64 data URI so the file stays self-contained. Keep the dark
   cinematic stage, warm radial spotlight, floor shadow pool beneath it, film grain.
   Size it so the scrubber reads large and dramatic (approx 420-480px tall at 1440px).

2. **Callout close-up circles**: replace the magnified-inset SVG drawings with real
   crops of the product (embed as base64 data URIs):
   - `/tmp/closeup_texture.png` → CHEVRON TEXTURE tile
   - `/tmp/closeup_hook.png` → HANGING HOOK tile
   - `/tmp/closeup_grip.png` → GRIP PAD tile
   - `/tmp/closeup_edge.png` → BRISTLE EDGES tile
   Keep the circle masks, numbered 01-04, glowing connector endpoint dots, and thin
   clay connector lines aimed at the matching feature points on the main cutout image
   (adjust the endpoint coordinates to the real image proportions).

3. Everything else stays as-is: dark stage, badge, typography, entrance animations,
   412px mobile 2x2 grid variant.

4. Re-render both viewports headless and save:
   - `/tmp/benefits_mock_desktop.png` (1440px)
   - `/tmp/benefits_mock_mobile.png` (412px)

Report concisely: file path + confirmation both renders updated.
