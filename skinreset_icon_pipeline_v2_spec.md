Task: design + run a BETTER icon-generation pipeline for 4 benefit icons, orchestrated with subagents.

CONTEXT
Nadil's exact words: "the ones you made look so bad the ones we made in the past was better looking get claude code with fable to orchestrate a high quality super good quality one like the other ones in our page make them really good more complete and more colors we have space as well so make the high quality and get claude code with fable to be the designer and have subagents being controlled these need to be really good make them now" and separately "maybe get fable to make a even better pipeline so we can get even better icons as well" and "make them high quality and go all out on a good design."

The current 4 icons on the live PDP skin-reset section (Silicone / Bristles / Grip / Touch) are hand-coded inline SVG line-art — thin ink outlines, no fill color, animated per-sub-part (bristles flex individually, fingers curl). Nadil says these look bad compared to an EARLIER icon set already live elsewhere on the site: the "taurra-dr2-*" set (droplet, stopwatch, scrubber, hook, infinity, etc), which is a MATTE FLAT ILLUSTRATION raster PNG style:
  "One single icon, centered, on a plain cream #FBF1E5 background. MATTE flat illustration
  for a premium bath brand: soft warm sandstone #EAD9C4 fill, thick rounded ink #1F1410
  outline, one subtle dusty-rose #D97B5A accent detail. No gold, no gloss, no gradients,
  no 3D, no text, no other objects, generous empty margin around the icon. Square composition."
This existing style paragraph and the full generation/crop/upload pipeline are documented in the
skill at ~/.hermes/profiles/taurra-shop/skills/shopify/taurra-icons-matte/SKILL.md — READ THIS
FIRST, it is the known-working baseline. Nadil wants something BETTER than that baseline, not a
return to the thin-line SVG style.

Nadil ALSO said "we have space as well so make the high quality... more colors" — he is
explicitly inviting MORE color than the current single-accent-only rule normally allows for this
one generated-icon set. He also wants an improved, more automated PIPELINE (not just 4 one-off
images) that could generate icon sets like this reliably in future, and wants Fable to act as the
creative director / orchestrator, spawning and controlling subagents for the actual generation
work (prompt engineering, generation, QC, crop/trim, upload) rather than doing it all itself
serially.

BRAND GUARDRAILS (read DESIGN.md and COMPONENTS.md in this repo in full before deciding anything)
- Core brand accent is Desert Rose #D97B5A / #C86848, ink #1F1410, sandstone #F5E6D8/#EAD9C4,
  Libre Caslon Display + Inter. DESIGN.md's normal rule is single-accent-color discipline and
  "no gradients" for the SITE AS A WHOLE.
- Nadil has now twice this session said the component rules are not fixed in stone while the
  site is still being designed, and has now explicitly asked for "more colors" on THIS icon set
  specifically, with reasoning "we have space as well." Your job: propose a richer, more colorful
  treatment for just these 4 icons that still reads as premium/cohesive with the rest of the site
  (same palette family — sandstone/rose/ink — just used more generously / with more tonal range,
  maybe 1-2 new supporting tones drawn from the SAME warm earthy family) rather than introducing
  unrelated hues (no blue, green, purple, neon, etc). If you want to introduce any genuinely new
  hue, flag it clearly as an open question rather than just doing it.
- Existing available generation credits: Higgsfield CLI, account estystore25@gmail.com, "plus
  plan, 4.61 credits" as of this spec being written — NOT unlimited. Design the pipeline to get
  it right in as few generation calls as reasonably possible (strong prompt engineering up front,
  one QC pass, targeted re-generation only for icons that fail QC — not blanket mass regeneration
  "to see options"). Flag clearly if your planned pipeline would need materially more than ~12-16
  total generation calls for 4 final icons, so Nadil can approve the cost before you run it.

WHAT TO ACTUALLY DO (research + design, then build/generate — this is both in one spec since the
build step here IS the deliverable, there's no separate "build later" phase)
1. Read DESIGN.md, COMPONENTS.md, and the taurra-icons-matte skill file in full.
2. Look at the ACTUAL live existing good icon set for calibration: the icons are hosted at
   https://cdn.shopify.com/s/files/1/0996/9267/5442/files/taurra-dr2-droplet.png (and -stopwatch,
   -scrubber, -hook, -infinity — same base URL pattern, swap the filename) plus
   taurra-dr-handwash.png / taurra-dr-soapbar.png. Fetch and look at a couple of these directly
   (WebFetch or a subagent with image-reading capability) to understand exactly what "better
   looking" means in Nadil's eyes before designing anything new — do not guess from the text
   style-paragraph alone.
3. Design an IMPROVED generation pipeline and prompt strategy for exactly 4 new icons:
   Silicone (water droplet / non-porous material), Bristles (the brush/scrub side), Grip (secure
   hand-hold even when soapy), Touch (gentle feel). Each final icon must be unambiguous and
   DISTINCT from the other 3 at a glance, and must clearly connect to its real product meaning
   (do not improvise — ground each icon's subject in the actual PDP copy for that benefit, which
   is in sections/taurra-orbit.liquid and skinreset_sidebenefits_research.md in this repo).
4. Decide and justify: raster (Higgsfield/Recraft/GPT-image, matching the matte style the old
   good set used) vs some other higher-quality method, plus the richer multi-tone color
   treatment Nadil asked for. Decide image size/aspect, background (transparent icon cutout,
   matching the existing crop+transparency procedure in the skill), and exactly how "more colors"
   will be used in each of the 4 icons without breaking brand cohesion.
5. Use Task/subagents to parallelize: e.g. one subagent per icon handling prompt-craft +
   generation + self-QC-via-vision-check against its own brief, reporting back a pass/fail and
   the resulting file path. You (the orchestrating Fable process) review all 4 results together
   for CONSISTENCY across the set (same style, same color depth, same outline weight, same
   composition rules) before accepting — a set where each icon was independently "good" but the
   4 don't look like a family is not a pass.
6. Actually RUN the generation via the `higgsfield` CLI (it is installed and authenticated;
   `higgsfield generate create <model> --prompt "..." ...` — check `higgsfield --help` and
   `higgsfield model get <name> --json` for exact args, do not guess flags). Produce 4 final
   PNG files, each a single complete icon with generous margin, nothing cut off at the edges,
   following the crop+transparency procedure in the taurra-icons-matte skill (global background
   mask, per-icon connected-component crop, edge check, regenerate only the ones that fail).
7. Save final files to /Users/nadilperera/Taurra/Website/shrine-work/icons_v2/ as
   silicone.png, bristles.png, grip.png, touch.png (RGBA, transparent bg, trimmed to content).
8. Write a report to skinreset_icon_pipeline_v2.md in this repo covering: the pipeline/prompt
   strategy you used and why it's better than the old one-shot matte prompt, the exact prompts
   used for each of the 4 final icons, how many total generation calls it took, the color
   treatment decided on and why it stays brand-cohesive, any icon that needed a QC-triggered
   regeneration and why, and a short note on how this pipeline could be reused/improved further
   for future icon sets (this is the "even better pipeline" part of the ask).

CONSTRAINTS
- Do NOT touch any live Shopify theme files, do NOT run `shopify theme check`, do NOT git commit
  — this spec covers design + asset generation only. Final SVG-to-PNG wiring into
  sections/taurra-orbit.liquid happens in a separate build step after Nadil reviews the 4 PNGs.
- Do NOT upload to Shopify Files yet (no stagedUploadsCreate/fileCreate) — produce local files
  first for review.
- Keep going until you have 4 actual accepted PNG files on disk, not just a plan. If you get
  blocked by credits or API errors partway through, stop, report exactly what you got and what's
  left, and do not silently fabricate a result.
- When spawning subagents via Task, make sure your own top-level turn does not end before all
  subagents report back (known failure mode from an earlier run this session — subagents got
  killed by CLI idle-timeout because the parent ended its turn early). Explicitly wait/block on
  all subagent results before concluding.
