# Task: Regenerate the homepage hero image — woman using The Polish in the shower

## Problem
The current homepage hero (`/Users/nadilperera/Taurra/Website/shrine-work/hero-polish-zellige.png`, 1536x864) looks bad — a static product-hangs-on-hook scene with staged bottles. Nadil wants a lifestyle hero instead: a woman actually USING the pink scrubber in the shower.

## Requirements for the new image
- Square-ish source then 16:9 final: generate at the widest ratio the model allows, then outpaint/extend or upscale-crop to 1536x864 (16:9). The homepage hero renders full-bleed with `object-fit: cover`, so the product+person must sit in the RIGHT HALF; ENTIRE LEFT HALF must be clean/soft background (warm beige zellige tile, blurred) for the text overlay that sits on the left. This is the critical composition rule.
- A woman using THE EXACT pink scrubber from the fidelity anchor: gliding it over her shoulder/arm with rich white lather (like the approved ritual image at /tmp/ritual_2-glide.png — use that as an additional image anchor if it helps fidelity).
- CRITICAL: the scrubber's grip pad with the debossed wordmark must NOT be visible facing the camera (the model misspells 'taurra' — show the chevron-textured back face, or angle the grip toward her body). Zero visible text anywhere.
- Mood: bright, warm, soft natural light, premium DTC skincare-ad feel; warm beige/cream zellige tile shower; NOT dark or moody.
- No artifacts, no extra text.

## Fidelity anchors (fetch and use as image references)
- Product: https://cdn.shopify.com/s/files/1/0996/9267/5442/files/final-01-hero_8e42ea77-bb7e-4957-acc0-f348fb158749.png (pink scrubber, chevron + grip)
- Approved lifestyle pose reference: /tmp/ritual_2-glide.png (woman gliding scrubber on shoulder with lather — reuse this composition, but zoomed out more and placed in the right half of a 16:9 frame with clean left half)

## Output
- Save the final 1536x864 (or 1536x768 if the model caps — then note it) as
  `/Users/nadilperera/Taurra/Website/shrine-work/hero-polish-lifestyle.png`
- Do NOT edit templates/index.json or push anything — @taurra-shop handles upload + wiring.
- Vision-QC your own output before finishing: woman using pink scrubber with lather, right-half composition, clean left half, no text/wordmark, no artifacts. If the first generation drifts (wrong product color/shape, text visible), regenerate up to 3 times and pick the best.

## Report
Final file path, dimensions, QC notes.
