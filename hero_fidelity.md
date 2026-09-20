# Task: Regenerate the lifestyle hero — scrubber fidelity pass (Nadil: "the scrubber is different")

## Problem
Current hero `/Users/nadilperera/Taurra/Website/shrine-work/hero-polish-lifestyle.png`
(1536x864) has the right composition (woman gliding scrubber on shoulder with
lather, right-half subject, clean left half) but THE SCRUBBER ITSELF doesn't match
the real product. Nadil noticed immediately.

## The real product (fidelity anchor — MUST match)
https://cdn.shopify.com/s/files/1/0996/9267/5442/files/final-01-hero_8e42ea77-bb7e-4957-acc0-f348fb158749.png
Key traits that must be preserved:
- OVAL/paddle shape, wider than tall, softly rounded corners
- Soft blush PINK, consistent shade
- One face: chevron V-pattern of raised diagonal lines
- Edges: small soft bristle nubs
- Center: raised oval grip pad (may face away from camera to avoid text misspells)
- Small hanging hole at the top edge
Common drift to eliminate: paddle-too-rectangular, wrong pink (magenta/salmon),
missing chevron center, missing bristle edge, triangle-shaped head.

## Approach
Use the gpt-image-1 edits endpoint (the route that worked) with:
1. The product render as the STRONG anchor (higher resolution input: request the
   anchor at width=2048 from the CDN so product detail is crisper).
2. The current hero as the second reference (keep composition/lighting that Nadil
   approved: woman gliding on shoulder with lather, right-half subject, clean
   blurred left half, warm tile shower, bright light).
3. Prompt emphasizing: "Replace the generic scrubber in the second image with the
   EXACT scrubber from the first image — identical proportions, identical blush
   pink, identical chevron face, identical bristle edges, identical hanging hole.
   The scrubber should be clearly recognizable as the same product, just larger
   in frame and in active use on her shoulder with white lather. Grip pad turned
   away so no wordmark is visible. Keep everything else in image 2 unchanged."
4. Generate 2-3 candidates, vision-QC each against the anchor trait list above,
   pick the best. If all drift, try: render the product image OVERLAY approach —
   generate the scene, then composite the real product render (rotated/scaled,
   lather-matched) onto her hand with PIL. That guarantees 100% product fidelity.

## Output
- Final 1536x864 PNG at
  `/Users/nadilperera/Taurra/Website/shrine-work/hero-polish-lifestyle-v2.png`
- Vision-QC report: scrubber traits matched (list each trait pass/fail), left
  half clean, no text, no artifacts, anatomy clean.
- Do NOT edit templates/index.json or push.

## Rules
- Never render any visible wordmark (model misspells it).
- Keep: woman gliding on shoulder with lather, right-half subject, clean left
  half, warm tile, bright premium light.
