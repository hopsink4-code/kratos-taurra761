# RESEARCH TASK: How to professionally produce "infographic-style" product gallery images for a Shopify PDP using AI-generated base photos + design overlays (no studio, no photographer)

READ-ONLY RESEARCH. Use web search/fetch extensively. Do not modify any theme files.
Write your findings to `infographic_pipeline_research.md` in this directory.

## Context
We run taurra.store (Shopify, Shrine Pro theme). Competitor blissal.com sells a silicone
body scrubber with professional-looking "infographic" gallery images: real studio photography
of models using the product, cut out and composited on flat brand-color backgrounds with
graphic overlays (benefit chips with X/check icons, numbered step circles, callout labels with
connector lines, mascots, star ratings). Forensic analysis confirmed: REAL studio photos
(softbox, daylight balance, seamless background) + Photoshop/Illustrator design layer.
We have NO studio, NO photographer, NO designer. We DO have: Higgsfield (image gen with
avatar/product reference slots, presets UGC/Editorial/Closeup/Faceless/Full body/Studio white),
a consistent AI avatar we use as reference, the product's real photos, Claude Code, and a
Shopify theme we control (custom Liquid sections possible).

## Research questions (answer each concretely, with sources)
1. **The professional pipeline for this exact style** — how do DTC brands (and agencies) produce
   "photo + overlay infographic" gallery images today? Document the standard stages: base image
   generation/shoot → cutout/masking → background compositing → overlay design → export specs.
2. **AI base-image generation for studio-look model+product shots in 2025/2026**: best current
   tools and techniques for (a) consistent character across a whole image set (avatar/character
   reference, IP-Adapter, seed locking, face consistency), (b) product fidelity (getting the EXACT
   product into the model's hand — image-reference / product-placement techniques, e.g.
   Nano Banana (Gemini image), Flux Kontext, ChatGPT/GPT-image, Higgsfield product-reference
   slots), (c) lighting/background control (seamless studio look, brand-color backdrops).
   What works, what fails, what the current best practice is.
3. **The overlay layer**: best tool for a non-designer to add chips/badges/callouts consistently —
   Figma, Canva, Photoshop templates, or... building overlays as CSS/Liquid overlays directly in
   the Shopify theme (text as HTML on top of the image, fully editable, always crisp). Compare:
   baked-in text vs theme-rendered overlays. Include how Shopify stores handle chips/badges on
   gallery images (any apps/native patterns), and the tradeoffs.
4. **Consistency across a 9-12 image set**: techniques to make all images look like one
   photoshoot (same model, same lighting/background family, same grade). Practical recipe.
5. **Recommended concrete workflow for OUR exact stack** (Higgsfield + Shopify theme we control):
   step-by-step, from generating the first base image to shipping the finished gallery section.
   Include what to do in Higgsfield (which settings/presets), what to do in an editor (if needed),
   whether the overlay layer should be baked into the image or rendered by the theme (give a
   firm recommendation with reasoning), file specs (dimensions, format, weight), and how to
   structure the Shopify section so Nadil can later swap images/text without code.
6. **Costs & effort**: rough per-image time/cost for the recommended pipeline vs alternatives.
7. **Pitfalls**: common failure modes (product drift, character drift, text artifacts, uncanny
   hands) and how practitioners avoid them.

## Output format
`infographic_pipeline_research.md` with: TL;DR recommended pipeline (numbered steps),
detailed answers per question, a tools table, the final workflow for our stack, and a
"what to do first tomorrow" checklist. Cite sources (URLs) for key claims.
