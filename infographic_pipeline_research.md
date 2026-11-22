# Research: producing blissal-style "photo + overlay" infographic gallery images with an AI-only stack

**Date:** 2026-11-01 · **Author:** Claude Code research pass · **Status:** draft (agent findings pending integration)

Scope: how to produce professional "infographic" PDP gallery images — AI-generated base photos of a model using the product, composited on flat brand-color backgrounds with graphic overlays (benefit chips, numbered step circles, callout labels + connector lines, star ratings) — for taurra.store (Shopify, Shrine Pro), with no studio, no photographer, no designer. Stack in hand: Higgsfield (image gen + avatar/product reference), a consistent AI avatar, real product photos, Claude Code, full theme control.

---

## TL;DR — recommended pipeline (numbered)

1. **Lock identity once**: train a Higgsfield **Soul ID** on 20+ portraits of our AI avatar; create a Marketing Studio **product entry** for The Polish from the real photos; build a **Moodboard + Soul HEX** from Desert Rose references. (~30 min, one-time.)
2. **Generate the hero base with Nano Banana Pro** (product ref + Soul ID + moodboard, 1:1, 2K), QC product fidelity against the real photo, approve — this frame becomes the style/grade anchor for the set.
3. **Mass-produce the 9–12 bases in batches of 4**, changing only the scene clause per slide; iterate cheap at 1K, finals at 2K. Fix locally with HF Inpaint/Relight/Remove Background/Expand instead of rerolling whole images.
4. **Bake the overlay layer in code, never in the model**: compose chips/numbered circles/callout lines/stat blocks with the existing PIL/HTML compositor using Desert Rose tokens; export 2048×2048 + mobile-checked crops. (Text rendered by image models = the #1 quality tell and the #1 consumer trust-killer.)
5. **Hybrid overlay rule**: baked text for anything that must travel with the image (gallery zoom, feeds, email); theme-rendered (Liquid `image_picker` + feature blocks, taurra-hotspot pattern) only for slides whose copy Nadil will iterate often or localize for FR.
6. **Ship via Files CDN + productCreateMedia** with per-slide alt text; gallery order = hero → in-use → scale → features → ritual → social proof; verify at 1440px and 412px.
7. **Cost**: ~$2–$5 in credits + one working session per full set, vs $1.5k–$8k and 2–4 weeks for the studio+designer equivalent.

One-line verdict: the blissal look is a **two-layer pipeline — photoreal AI bases with locked identity/product, plus a deterministic design layer** — and we already own working versions of both halves; the only genuinely new work is the Soul ID and a model-in-frame shot list.

---

## 1. The professional pipeline for this exact style

### 1.1 The genre: "annotated feature image"

What blissal/sudscrub-style galleries do is a established ecommerce genre — usually called an **infographic image** or **annotated feature image**. It is standard practice on Amazon listings (where it is close to mandatory for competitive listings) and increasingly on DTC Shopify PDPs. Baymard Institute documents the pattern and its value: descriptive text or graphics overlaid on product images "fill the gap" between what an image can show and what skimming users read — **52% of sites don't provide such images** for top sellers, and 56% of users investigate product images as their *first* action on a PDP. ([Baymard — Product Page UX: Include Descriptive Text or Graphics for Product Images](https://baymard.com/research-articles/product-images-descriptive-text), Nov 2018)

The observed anatomy (consistent across Amazon-guide literature and blissal's gallery):

- **Base photo**: model or product, lit like a softbox studio shoot, often shot/presented on a seamless backdrop.
- **Cutout/compositing**: subject separated from its original background and placed on a flat brand-color field (or kept on a clean seamless and graded to brand).
- **Overlay layer**: headline; 2–5 short benefit chips (icon + ≤5-word label); numbered step circles for ritual/usage; callout labels with thin connector lines ending in dot anchors on specific product features; occasional stat blocks and star ratings / review counts.
- **Export**: square (1:1) or 4:5, ≥1000px on the long edge (Amazon's zoom threshold), consistent palette/type across the whole set.

### 1.2 The standard agency/DTC production stages

| Stage | Traditional (studio) | What it produces | Where the cost is |
|---|---|---|---|
| 1. Brief / shot list | Art director plans 6–10 frames: hero, in-use, scale, feature close-ups, ritual steps | A per-image spec (subject, angle, benefit to prove) | Planning time |
| 2. Base capture | Studio day: model + softbox/seamless, or packshot rig | RAW photos | $1k–$8k/day; $15–$300 per finished image ([YetOnePro studio pricing](https://yetone.pro/blog/photography-studio-pricing)) |
| 3. Select & retouch | Culling, skin/product retouch, color grade | Consistent grade across set | Retoucher $25–$120/hr (ibid.) |
| 4. Cutout/masking | Pen-tool or channel masking, sometimes keep natural shadow | Subject on transparency | Included or billed per image |
| 5. Background + overlay design | Photoshop/Illustrator: flat brand-color backdrop, chips, lines, numbered circles, type | Final flattened JPG/PNG | Designer per-image or per-set |
| 6. Export & QC | Mobile-legibility pass at ~400px wide, 2x retina export | Web-ready files | Often skipped — see §3 |

Two structural rules survive every guide:

1. **One idea per image** — a single claim per slide (benefit chips support it, don't enumerate everything).
2. **Text only on secondary images** — never on the hero/main image (Amazon enforces this; it's good DTC practice too, since the hero is what marketplaces/feeds crop).

Set size and order: ~6 images for a simple SKU, 8 when the product has fit/material/ritual story; sequence = clean hero → lifestyle/context → scale → detail/texture → ritual steps → social proof ([Prodofoto gallery-sequence guide](https://www.prodofoto.com/blog/shopify-product-gallery-sequence); consistent with [GemPages' Shopify image guide](https://gempages.net/blogs/shopify/shopify-product-images)). Shopify-side convention: square 2048×2048 masters display best; Shopify accepts up to 5000×5000 / 20MB and serves resized variants automatically ([Shopify Help](https://help.shopify.com/en/manual/online-store/images/theme-images), [Pixc size guide](https://pixc.com/blog/shopify-image-sizes-guide)).

**Strategic caveat (AI content trust):** surveys show meaningful consumer pushback on obviously-AI marketing imagery — 49% of US adults view AI-made ads negatively and 73% are less likely to trust a business when they suspect AI ads ([GenImagePro US research](https://genimagepro.com/blog/why-people-hate-ai-ads)); Gartner found half of US consumers would rather avoid brands using GenAI content ([CXM.world, 2025](https://cxm.world/customer-experience/half-of-u-s-consumers-would-rather-avoid-brands-that-use-genai-in-their-content-gartner-finds)). Practical read for us: photoreal bases are fine, but **the product must be real and exact** (drifted product = the actual trust-killer), and overlays should be crisp, typographically clean and on-brand — the "AI slop" signals consumers react against are garbled text, waxy skin, and wrong product details, not the absence of a photographer.

### 1.3 What competitors actually ship (blissal, checked 2026-11-01)

A direct fetch of blissal.com's catalog (their silicone/body-care line; their scrubber-adjacent hero is the "Exfoliating Antibacterial Shower Towel") shows galleries of **8–10 images per product, dominated by composited "…comp" files** (e.g. `hair2comp…hair7comp`, `hero_towelcomp`, `texturecomp`, `valuecomp`), plus a model shot, a texture close-up, a packaging shot, **a review-screenshot image, and AI-generated model images (filenames literally `generated_by_zebra_ai`)**. In other words: the competitor's "studio-quality" set is itself a composite pipeline — real product + AI model imagery + a heavy, templated design layer. (Individual product pages were rate-limited during the fetch; file-level evidence from `blissal.com/collections/all`.) This matters strategically: the target look is reproducible without a studio, because the competitor doesn't use one consistently either.

*(Note: the task spec's forensic finding of real studio photos applies to their core model shots; their newer/secondary products lean on AI composites per the filenames above.)*

---

## 2. AI base-image generation for studio-look model+product shots

> PENDING: agent findings (Nano Banana Pro / Gemini image, GPT-image, Flux Kontext, Seedream, Midjourney omni-reference; dedicated tools; consistency; studio-look control; failure modes). Will be integrated here.

### 2.1 Product fidelity (the EXACT product in the model's hand)

**The engine that defines this category in late 2025/2026: Nano Banana Pro (Gemini 3 Pro Image, announced Nov 20 2025).** Google's positioning: "the best model for creating images with correctly rendered and legible text directly in the image," blending **up to 14 input images** while keeping consistent resemblance of **up to 5 people**; 2K/4K output ([Google blog](https://blog.google/innovation-and-ai/products/nano-banana-pro)). The API docs budget those 14 references as **~6 high-fidelity product references + up to 5 character references + up to 3 style references** ([Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation)) — i.e. exactly the "model holding our product in our grade" shape. Google's official prompting formula for reference work: **[Reference images] + [Relationship instruction] + [New scenario]**, and the practitioner rule that follows from it: *prompt only what's new* — refer to "the same woman" / "the product from the reference" instead of re-describing either ([Google Cloud prompting guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana), [Runware consistency guide](https://runware.ai/docs/models/google-nano-banana-2/guides/character-consistency)).

**Documented weaknesses (why QC stays mandatory):**

- An academic 14-task evaluation found Nano Banana Pro **hallucinates under fidelity pressure** — "identity swaps" on faces, "invented text characters," and even "synthesized a hand" during a shadow-removal task; PSNR/SSIM lags specialist editors by 4+ dB — it optimizes plausible-over-pixel-exact ([arXiv 2512.15110](https://arxiv.org/html/2512.15110v1)).
- Community identity-regression reports vs the older 2.5 model ("cannot just take a character reference"; "fails to maintain 100% consistency") ([r/nanobanana](https://www.reddit.com/r/nanobanana/comments/1p3s9mm/), [Google support thread](https://support.google.com/gemini/thread/395344000/)); multi-reference calls sometimes copy-paste one reference instead of blending ([AI Developers Forum](https://discuss.ai.google.dev/t/nano-banana-2-performance/127096)).
- Small label text "can blur at 1K — 2K is advised" ([fal comparison](https://fal.ai/learn/devs/nano-banana-2-1-vs-gpt-image-2-5)).

**The alternatives:**

- **GPT Image (OpenAI)** — edits endpoint takes **up to 16 reference images** plus a mask, and `input_fidelity="high"` exists specifically "for editing images with faces, logos, or any other details that require high fidelity" ([OpenAI docs](https://developers.openai.com/api/docs/guides/image-generation), [cookbook](https://github.com/openai/openai-cookbook/blob/main/examples/Generate_Images_With_High_Input_Fidelity.ipynb)). OpenAI's own docs admit: text placement still struggles, and "consistency across recurring characters/brands can be inconsistent."
- **FLUX.1 Kontext** — 12B instruction-editing model, multi-turn edits "with minimal visual drift," but BFL's own docs show degradation after **~six chained edits**; the dev weights are non-commercial-licensed, so the pro API is the clean commercial path ([BFL blog](https://bfl.ai/blog/flux-1-kontext), [HF model card](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-Dev)).
- **Seedream 4.x (ByteDance)** — batch multi-reference (10+ inputs), 4K, ranked #1 on the Artificial Analysis Image Arena for T2I and editing (Sep 2025); ~$0.045/image on API listings ([ByteDance](https://seed.bytedance.com/en/seedream4_0), [tech report](https://arxiv.org/html/2509.20427v3), [Atlas Cloud](https://www.atlascloud.ai/models/bytedance/seedream-v4.5)).
- **Midjourney V7 Omni-Reference** (`--oref` + `--ow 0–1000`) extends identity lock to **objects/products**, not just characters; community verdict on products: works but with "occasional distortions, mismatched features, or a half-recognizable look"; weight above ~400 degrades quality ([ImaginePro guide](https://www.imaginepro.ai/blog/2025/7/midjourney-omni-reference-guide), [The Decoder](https://the-decoder.com/midjourney-expands-image-control-with-omni-reference-tool/)).
- **Qwen-Image-Edit-2509** (Apache 2.0, 20B) is explicitly trained for multi-image **"person + product"** editing, with improved face preservation; optimal with 1–3 inputs ([HF card](https://huggingface.co/Qwen/Qwen-Image-Edit-2509)).

**Dedicated AI product-photo tools — the catch for us:** most "AI model" tools are **apparel try-on engines** (Photoroom AI Fashion Models / Virtual Model API, Botika — apparel only, Assembo). The ones that credibly do "your exact *hard* product + a generated person holding it" are **Caspa AI** ("places your product into the new scene and keeps it unchanged unless you choose to edit it"; human models; $39–59/mo entry — [caspa.ai](https://www.caspa.ai/use-cases/lifestyle-product-photography)) and the general models above. **Pebblely** does scenes but **no human models** ($9–$39/mo — [pricing](https://pebblely.com/pricing/)); **Flair.ai** does on-model but its site was unreachable (HTTP 522) to verify pricing; **Claid.ai** offers AI fashion models via API; Booth.ai = premium hero shots, no human models; VModel has pivoted; DoMyShoot/launchn/TopTech unverifiable or dead.

### 2.2 Character consistency across the set

Technique-by-technique (2025/2026 state):

- **Reference-image chaining (Nano Banana / GPT Image) — the current default.** Attach the *identical* reference bundle (sharp well-lit portrait + product pack shots) to every generation; identity lives in face/hair, not wardrobe; provide a reference for every angle you'll show; never re-describe the subject ([Runware guide](https://runware.ai/docs/models/google-nano-banana-2/guides/character-consistency), [Google Cloud guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)). Documented ceiling: NB Pro = 5 people × 14 inputs ([Google](https://blog.google/innovation-and-ai/products/nano-banana-pro)); NB 2.x = "4 characters and 10 objects" ([fal](https://fal.ai/learn/devs/nano-banana-2-1-vs-gpt-image-2-5)). Identity "can soften after many changes" ([Flick](https://flick.art/blog/img2img-consistent-character/nano-banana)).
- **Trained identity (the strong lock).** Higgsfield **Soul ID** (above) is the managed version of this. The self-hosted equivalents: **FLUX LoRA fast-training** — 4+ images, ~1000 steps, subject mode with auto face-masks, commercially usable weights ([fal](https://fal.ai/models/fal-ai/flux-lora-fast-training/api)); **PuLID for FLUX** — training-free ID injection, Apache-2.0 ([GitHub](https://github.com/ToTheBeginning/PuLID)); **InstantID** (SDXL) — research-only license, single face ([GitHub](https://github.com/InstantID/InstantID)).
- **Midjourney**: V6 `--cref --cw` (cw 0 = face-only lock, for outfit changes); V7 `--oref --ow` covers products too ([ImaginePro](https://www.imaginepro.ai/blog/2025/7/midjourney-omni-reference-guide)).
- **Seed locking — largely a myth for identity.** A seed reproduces a noise pattern, not a person: change prompt/resolution/sampler and identity breaks. Use seeds to hold *composition* steady while identity rides on a reference/LoRA ([oksuro seed explainer](https://oksuro.com/blog/can-i-reuse-prompts-to-generate-similar-images), [A1111 issue](https://github.com/AUTOMATIC1111/stable-diffusion-webui/issues/221)).

**Practitioner consensus** for one model across a shoot set: fixed high-quality reference bundle on every generation → upgrade to LoRA/Soul-ID when reference-only drifts → budget **3–4 variations per frame** and pick the best → inpaint outliers rather than rerolling the frame ([Runware](https://runware.ai/docs/models/google-nano-banana-2/guides/character-consistency), [Melius product-in-hand write-up](https://www.melius.com/blog/product-in-hand-photos-ai), [Flick](https://flick.art/blog/img2img-consistent-character/nano-banana)).

### 2.3 Lighting/background control (seamless studio look)

Prompt vocabulary with documented traction:

- **Google's official studio lexicon**: "three-point softbox setup" for even product light; "chiaroscuro lighting, harsh high contrast" for drama; lens language ("shallow depth of field (f/1.8)", macro, low angle); film-stock and camera-brand cues (Fujifilm = authentic color) ([Google Cloud prompting guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)).
- **Working copy-paste patterns** from a practitioner prompt library ([FelloAI](https://felloai.com/ai-product-photography)): white studio — "pure white (RGB 255,255,255) background, product fills ~85% of a square 1:1 frame, soft natural contact shadow, even bright studio lighting with no colour cast"; premium ad — "glossy black acrylic surface with subtle reflection, single soft key light upper-left, thin rim light behind, dark gradient backdrop"; and notably **"warm sand seamless backdrop, even studio light with soft shadow"** — effectively our Desert Rose look verbatim.
- **Fixing the flat "rendered" look**: replace "professional lighting" with a *directional* spec — "key light from upper-left at 45°, cool fill on the shadow side" ([LifehackedAI failure-mode guide](https://lifehackedai.com/articles/ai-image-failure-modes)).
- **Brand-color backdrops**: prompt explicit hex ("seamless backdrop in warm sand, hex #E8DFD3") or pass a background reference image in one of the reference slots ([Google Cloud guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)).
- **Relight tools** if a base is good but the light is wrong: Photoroom Relight API ([photoroom.com/api/relight](https://www.photoroom.com/api/relight)); open-source **IC-Light** (text-described relighting of a cutout; pair with BiRefNet matting for commercial use) ([GitHub](https://github.com/lllyasviel/IC-Light)); Higgsfield's own Relight (§2.4).
- **Generate at 2K+ from the start** — upscaling cannot recover detail that was never drawn ([fal](https://fal.ai/learn/devs/nano-banana-2-1-vs-gpt-image-2-5), [Melius](https://www.melius.com/blog/product-in-hand-photos-ai)).

### 2.4 Higgsfield's own capabilities for this job (verified from official docs, fetched 2026-11-01)

**Product placement.** Marketing Studio has a **product slot**: add the item once from one clean photo (multiple angles + packaging refs improve consistency), and "every generation pulls the same saved item" ([HF blog: AI product photos without a studio](https://higgsfield.ai/blog/how-to-make-ai-product-photos-without-a-studio)). There is also **"Replace product"** in template Recreate, and a **Product Link** tool (paste a product URL → brand imagery/colors fill the template) ([HF blog: new Marketing Studio](https://higgsfield.ai/blog/new-marketing-studio-higgsfield)). At the model level, **Nano Banana Pro / 2 / 2.1 accept up to 14 reference images** (Nano Banana base: 8); Nano Banana 2 holds "up to 5 consistent characters + 14 stable objects" per scene; **GPT Image 2.5 takes up to 16 references** and reference subjects "hold up better when moved into new scenes" ([HF help: Nano Banana](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-nano-banana), [HF blog: GPT Image 2.5](https://higgsfield.ai/blog/gpt-image-2-5-higgsfield)).

**Which model for what** ([HF help: which model](https://higgsfield.ai/creator-hub/help-center/ai-models/which-ai-model-should-i-use), [HF blog: Soul 2.0 vs Nano Banana Pro](https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro)):

| Need | Pick | Why |
|---|---|---|
| Photoreal base with the exact product | **Nano Banana Pro** (up to 4K) | "Photorealistic"; object-level editing; product-mockup support; HF's explicit pick for product shots with packaging |
| Same face across the set | **Soul 2.0 + Soul ID** | "Strong, no drift with Soul ID"; NB Pro "drifts over time" and has "no trained, persistent identity" |
| Text rendered on-image | **GPT Image 2.5** or **Nano Banana Pro** | GPT Image "handles text rendering and precise color better than most"; NB Pro text = "Reliable" (quote the exact strings) |
| Vector-ish icons/graphics | **Recraft V4.1** | Controlled-palette graphic style |

**Character consistency.** **Soul ID**: train once on 20+ photos of one person (up to 80; varied angles, well-lit, one full-height shot), then the same face appears "regardless of style, pose, or lighting"; it locks the face only — body/clothing follow the prompt ([HF help: Soul ID](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-create-and-use-a-soul-id-character)). Any asset can also become an **Element** referenced with `@` across generations. For an AI persona (no real person), the documented path is **AI Influencer → generate a portrait batch → train a Soul ID on 20+ of those portraits** ([HF help: AI Influencer](https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-ai-influencer)).

**Photography presets (exact names).** Marketing Studio "Product shot" formats: **Closeup, Faceless, Full body, Editorial, UGC, Studio white, Color pop, Natural, Usage** — with people in "Closeup, Full body, Editorial, and UGC." HF's recommended set ladder: **Studio white** (hero) → **Closeup** (detail with avatar) → **Usage / Faceless** (product in context, no face) → **Full body** (brand mood) ([HF blog](https://higgsfield.ai/blog/how-to-make-ai-product-photos-without-a-studio)). Soul 2.0 additionally has 20+ named look-presets (e.g. "Y2K Studio", "Editorial Street Style", "Flash Editorial", "Digital Camera") plus **Moodboard** (style from your own images) and **Soul HEX** (palette from a reference via Color Transfer) ([HF help: Soul](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-soul-to-generate-images)).

**In-platform editing suite** ("Edit Image" → Higgsfield Layers, [HF blog: edit photos with AI](https://higgsfield.ai/blog/edit-photos-with-ai-higgsfield)): **Remove Background** (1 credit), **Edit Text** (detect + replace in-image text, 3.5 credits), **Expand & Crop** (outpaint to new ratio), **Upscale** (ByteDance to 4K; Topaz x2–x16), **Color Grading**, **Enhancer** (skin), **Relight** (3D-aware), **Angles** (360°, 12 views), **Inpaint**, and **Layer Decomposition** (split a flat image into editable layers). This covers cutout/background/grade without Photoshop.

**HF's own best practice for a consistent set** ([fashion/on-brand guide](https://higgsfield.ai/blog/ai-fashion-photo-generator)): lock four anchors once per series — **Moodboard (style), Soul HEX (color), Soul ID (identity), one preset (look)**; generate the hero at 2K, approve, then iterate at 1.5K in batches of 4 varying one element per pass; finish with a Color Transfer so the hero's grade covers the whole set; QC pass = "same face, same color grade, same aesthetic register."

### 2.5 What we already proved locally (Taurra, Oct 2026)

Our own hf-square run (kit/gallery_infographics/hf_square/gen.sh) used Higgsfield `nano_banana_2` with `--image-references <real product photo>` at 1:1/1k and produced six usable infographic slides with model-rendered text — ~2 credits each. Confirms: product reference works; text rendering is model-dependent and needs per-slide QC.

Known local constraint (from our image-gen log, 2026-09-19): gpt-image-1's output moderation **rejects shower + bare-skin framings** (two rejects: mid-torso front view; towel-wrap front view). Passing recipe: **back three-quarter view, face out of frame, full-coverage towel wrap, hair in low bun** — classic skincare-ad framing. Plan model-in-shower shots around this, or use Higgsfield/Gemini-image models with different moderation behavior.

---

## 3. The overlay layer: bake into the image vs render in the theme

### 3.1 The tradeoff table (core of this question)

| Dimension | Baked into the JPG (Photoshop/Figma/Canva/model) | Theme-rendered HTML/CSS overlay (Liquid section) |
|---|---|---|
| Text crispness | Fixed at export; can blur when Shopify downscales / on zoom-out | Always vector-crisp at any DPR; real DOM text |
| Mobile legibility | Risk — Baymard: embedded desktop text "will often be illegible when scaled down"; fixes are separate mobile designs or caption-style text | Fully controllable per breakpoint (Shrine is mobile-first) |
| Copy edits | Re-export image; needs the design file + a roundtrip | Edit in theme editor; instant |
| Localization (FR store planned) | Regenerate every image per language | Swap strings via locale files / per-market settings |
| Accessibility/SEO | Invisible to screen readers (alt text only); text not indexable | Readable text nodes, proper contrast enforceable |
| Zoom behavior | Shopify zooms the *original* file — overlay text stays attached and upscales with it | Gallery zoom shows the bare image; overlay only exists outside the gallery context |
| Works in feeds/emails/social | YES — the image travels with its annotations | NO — overlay disappears wherever the raw image is reused |
| Accessibility (WCAG 1.4.5 AA "Images of Text") | Fails the letter of the guideline unless the same info exists as real text elsewhere (logotypes excepted) ([W3C](https://www.w3.org/WAI/WCAG21/Understanding/images-of-text.html)) | Real DOM text: selectable, restyleable, announced to screen readers |
| SEO | In-image text contributes nothing to page content; Google reads alt text/filename/context, not pixels ([Google images docs](https://developers.google.com/search/docs/appearance/google-images)) | Crawlable text on the page |
| Design freedom | Full (arbitrary curves, mascots, connector lines along product contours) | Full for chips/lines/dots via CSS/SVG; anything is possible but costs build time |
| Consistency across 9–12 images | Enforced by one template | Enforced by one Liquid section + settings |

Baymard's mobile caveat is the strongest external argument against naive baking: they recommend either designing mobile-first with "large title-sized text callouts," using different images per breakpoint, or moving the text out of the image ([Baymard, 2018](https://baymard.com/research-articles/product-images-descriptive-text)).

### 3.2 How Shopify merchants do it today

**Apps.** The badge/label app category is built for *marketing states* (sale, low stock, new, trust badges pinned to image corners), not free-form infographic callouts: **TA AI Product Labels & Badges (BSS)** — free tier, rule engine by inventory/tag/discount/metafield, scheduled, device-specific, IP-based label translation ([App Store](https://apps.shopify.com/product-labels-by-bss)); **Sami AI Product Labels** — free for 5 labels, ~$14–21/mo for AI/multi-language/variant-level ([App Store](https://apps.shopify.com/product-labels-badges-samita)); **ModeMagic** (now "Store Conversions" by Mason) has pivoted upmarket — Grow $249/mo, Scale from $799/mo ([App Store](https://apps.shopify.com/store-conversions-modemagic), [Mason pricing](https://getmason.io/pricing)); Lably / Prime Product Badges / TinyICONS fill the same niche ([category listing](https://apps.shopify.com/categories/store-design-design-elements-badges-and-icons/all)). None of these compose blissal-style callout systems — they're positioning engines for corner badges.

**Native patterns.** OS 2.0 theme blocks render as HTML with editor-controlled settings merchants can add/reorder/restyle per template ([shopify.dev blocks](https://shopify.dev/docs/storefronts/themes/architecture/blocks)). Dawn ships the canonical benefit-chip row as a snippet — `icon-with-text.liquid`, a semantic `<ul>` of up to three icon+heading pairs ([Dawn source](https://github.com/Shopify/dawn/blob/main/snippets/icon-with-text.liquid)). Shrine Pro has its own absolute-positioned badge block (a theme quirk we live with daily), and metafields can drive badge content programmatically (TA AI supports metafield conditions). Our taurra-hotspot section is exactly this pattern taken further.

**The Amazon genre rules** (why baked infographics look the way they do): main image must be pure white with no text, so infographics live in secondary slots — 3–5 of 7 slots; **one feature per infographic, max two**; square 2000×2000 with a **1500×1500 safe zone**; product fills 50–70%; **two colors max, one font family**; arrows OR numbered markers, never mixed; no vague claims ("premium," "eco-friendly") — specific facts only ("BPA-free recycled polypropylene"); every claim visually verifiable in the photo ([Sizemarker design rules](https://www.sizemarker.com/blog/amazon-infographic-images-that-convert), [Kraflayer slot roles](https://kraflayer.com/blog/amazon-secondary-images-detail-lifestyle-scale-callouts)). Mobile: text never at the bottom edge (marketplace apps overlay badges there), headline-first because average mobile viewing per image is ~1.2s ([PicCopilot](https://www.piccopilot.com/blog/amazon-product-infographic-ai-design-guide)).

**Do Shopify DTC brands bake or render?** The documented split: *"Amazon prioritizes compliance and clarity (text-heavy infographics), while Shopify/DTC emphasizes branding and lifestyle imagery"* ([cross-platform guide](https://medium.com/@growth.appyhigh/the-ultimate-guide-to-creating-amazon-ready-shopify-ready-product-images-e63b2cbad1a1)). Shopify's own product-page roundups show native-DTC brands rendering benefits as **live HTML** — Kit and Ace "icons highlighting fabric benefits," Master & Dynamic "icon-based summary," Hiya "clear callouts for zero sugar… third-party testing" ([Shopify blog](https://www.shopify.com/ng/blog/product-page)); teardowns of BirdRock Baby, Beardbrand, Rumpl agree ([Cyphon](https://cyphondigital.com/website-development/shopify-product-pages)). Amazon-heritage sellers (supplements, housewares — blissal's category) reuse baked slides on Shopify. **Read: brands with Amazon roots bake; brands born on Shopify render.** Blissal-style PDPs are the Amazon-rooted pattern — which is exactly the look this research targets.

### 3.3 The Taurra-specific answer

We have already built and validated **both** halves:

- **Baked:** kit/gallery_infographics/compose*.py — PIL/HTML→screenshot compositor with our exact Desert Rose tokens (chips, numbered clay circles, callout lines with dot anchors, Caslon/Inter type), producing 1920×1080 + mobile crops, later square 1080s; uploaded via Files CDN + `productCreateMedia` with per-slide alt text (kit/gallery_infographics/attach.py).
- **Theme-rendered:** sections/taurra-hotspot.liquid — `image_picker` base + repeated `feature` blocks with `hotspot_x/hotspot_y` % ranges; Nadil repositions callouts in the theme editor with zero code.

**The CSS/SVG recipe for a live overlay section** (if/when built): `div.stage { position: relative; aspect-ratio: 1/1; container-type: inline-size }` → image fills the stage → chips absolutely positioned at percentage anchors with `font-size` in `cqi` (container-query units, so type scales with the gallery column, not the viewport — [MDN container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries)) → one absolutely-positioned `<svg viewBox="design px">` inset 0 holding connector lines + numbered circles, which stay locked to product points at every width ([Sara Soueidan on SVG coordinate systems](https://www.sarasoueidan.com/blog/svg-coordinate-systems/)). Same geometry model as compose_sq.py, transplanted to the DOM.

Recommendation: see §5.

---

## 4. Consistency across a 9–12 image set — the practical recipe

Synthesized from the sources above plus what we already proved locally (gen.sh's locked BASE skeleton; compose*.py's deterministic overlay):

1. **Lock identity outside the prompt.** Train a Soul ID (or FLUX LoRA) on the avatar — prompts alone drift; seeds do not carry identity (§2.2).
2. **Lock the product mechanically.** Same product reference file(s) in every generation — multiple angles — via the Marketing Studio product entry or repeated `--image-references`. Never describe the product in prose beyond the keep-clause.
3. **Lock the look with four anchors** (HF's own recipe): Moodboard (style) + Soul HEX (palette) + Soul ID (face) + one fixed preset — set once per series, then never touched ([HF fashion guide](https://higgsfield.ai/blog/ai-fashion-photo-generator)).
4. **Vary exactly one thing per slide: the scene clause.** Everything else in the prompt is a fixed template (our gen.sh pattern). This is what makes twelve generations read as one shoot.
5. **Hero-first calibration.** Generate slide 1 at 2K, iterate until product fidelity passes QC, approve — then use it as the visual anchor; finish the set with a Color Transfer/grade pass matched to the hero (HF guide).
6. **Batches of 4, 3–4 takes per frame, pick the best** ([Melius](https://www.melius.com/blog/product-in-hand-photos-ai), [Runware](https://runware.ai/docs/models/google-nano-banana-2/guides/character-consistency)). Iterate at 1K–1.5K; render finals at 2K.
7. **Never chain from generated outputs.** Always restart from the clean reference set — chained edits degrade after ~6 rounds (BFL) and identity softens late in chains (Flick). One change per generation.
8. **Enforce the design layer in code, not in the model.** Same type scale, same chip geometry, same palette from one compositor — this is the strongest "one photoshoot" signal of all, and it's deterministic.

---

## 5. Recommended concrete workflow for OUR stack (Higgsfield + theme control)

**Design decision first — the overlay layer: HYBRID, with a deliberate baked set.** Firm recommendation, with the counter-case stated honestly:

- **Bake** the infographic layer into the gallery images (slides 2+). Reasons: (1) gallery images must travel — Google/Meta feeds, emails, marketplaces, and shoppers who right-click-save get the full annotated image; a theme-rendered overlay vanishes the moment the image leaves the PDP. (2) This task's explicit goal is the blissal look — an Amazon-heritage baked genre; parity requires baking. (3) We already own a pixel-exact compositor (compose*.py) that enforces Desert Rose tokens deterministically — models cannot be trusted with typography.
- **The honest counter-case** (why native-DTC brands like Kit and Ace / Master & Dynamic / Hiya render benefits as live HTML — [Shopify's own roundup](https://www.shopify.com/ng/blog/product-page)): theme text is editor-editable, locale-translatable (matters for the planned FR store — [shopify.dev locales](https://shopify.dev/docs/storefronts/themes/architecture/locales)), crawlable ([Google](https://developers.google.com/search/docs/appearance/google-images)), and satisfies WCAG 1.4.5 where baked text cannot ([W3C](https://www.w3.org/WAI/WCAG21/Understanding/images-of-text.html)). Zoom behavior splits the same way: Dawn's lightbox serves the original file ([Dawn source](https://github.com/Shopify/dawn/blob/main/snippets/product-media.liquid)), so baked annotations magnify with the photo (fine for an infographic slide, chrome-in-the-way on a product-inspection slide).
- **Mitigations that make baking defensible for us:** (a) every claim on a baked slide is also present as real text in the PDP's live sections (benefits, comparison, ritual) — that both satisfies WCAG's "same info as real text" out and kills SEO loss; (b) alt text per slide (attach.py already writes it); (c) keep the hero slide clean, bake only slides 2+; (d) don't bake anything that changes with data — star ratings/counts, guarantee, price framing stay live in the theme; (e) for FR, either re-bake the set from the same compositor with FR strings (cheap — it's scripted) or route French visitors to live sections.
- **Baking rules** (Amazon genre + Baymard mobile): one claim per slide; headings ≥8–10% of image height, labels 5–6% ([Sizemarker](https://www.sizemarker.com/blog/amazon-infographic-images-that-convert)); keep all text inside a central safe zone (~1500/2000 of the canvas) and never at the bottom edge; arrows *or* numbered markers, never both; two accent colors max (we already obey via Desert Rose); verify every slide rendered at ~400×400 before shipping.
- The alternative — a dedicated `taurra-infographic` Liquid section rendering chips/callouts over a base photo (taurra-hotspot pattern) — is worth building **once**, for the one or two slides where Nadil expects to iterate copy weekly (e.g. the ritual slide), not for the whole set. Theme-rendered = always crisp, per-breakpoint repositionable, and localizable for the planned FR store — but it only exists on the PDP.

### Step-by-step

**Stage 0 — one-time setup (≈30 min, no credits)**

1. Pick/confirm the avatar. If the existing AI avatar has ≥20 clean, varied, well-lit portraits, train a **Soul ID** from them (`higgsfield soul-id create --soul-2`); if not, generate a portrait batch (AI Influencer or Soul 2.0) and train the Soul ID on those. This is the only reliable face lock ([HF Soul ID docs](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-create-and-use-a-soul-id-character)).
2. Create the **Marketing Studio product** entry for The Polish from the real photos (`higgsfield marketing-studio products create`) so every generation pulls the same item ([HF product-photos guide](https://higgsfield.ai/blog/how-to-make-ai-product-photos-without-a-studio)).
3. Build a **Moodboard + Soul HEX** from our Desert Rose references (sandstone/surface/taupe/ink) so lighting+palette are locked at the model level ([HF fashion guide](https://higgsfield.ai/blog/ai-fashion-photo-generator)).
4. Write the **shot list** (9–12 frames): hero (Studio white, no text) → 2–3 lifestyle/in-use with model → 1 faceless usage → 1 scale/in-shower context → 2–3 feature close-ups (chevrons, grip, hook) → 1 ritual 3-step → 1 "works with any wash" → 1 social-proof/stat slide. One claim per slide.

**Stage 1 — generate the hero base, lock the look (≈30–60 min, ~10–20 credits)**

5. Generate the first base with **Nano Banana Pro** (or Soul 2.0 + Soul ID if the face is the priority in that frame), 1:1, 2K, using: product reference (real photo) + Soul ID/avatar + Moodboard/Soul HEX + one locked preset. Prompt skeleton = our gen.sh BASE pattern (palette, "EXACTLY the product shown", moderation-safe framing: back three-quarter, towel wrap, face out of frame where possible).
6. QC the hero against the real product photo (shape, ridge count, grip emboss, hook). Approve the grade. This image is now the **style anchor** — every later slide gets a Color Transfer/color-grade pass matched to it.

**Stage 2 — mass-produce the set (≈2–4 h, ~40–80 credits with retries)**

7. Generate the remaining bases in batches of 4, changing **only the scene clause** per slide; keep every other reference identical. Iterate at 1.5K/1K; only finals at 2K.
8. Fix locally instead of regenerating globally: HF **Inpaint** for a bad hand/grip area, **Relight** to match a slide to the hero's light, **Remove Background** when we want the flat brand-color composite, **Expand & Crop** for ratio changes, **Upscale** (ByteDance/Topaz) to 2048².
9. QC every frame: product fidelity (side-by-side with real photo), face consistency vs Soul ID reference, no text artifacts on any baked-in label (there should be none — text comes in Stage 3).

**Stage 3 — overlay layer in code (≈1–2 h first time, ~15 min per new set)**

10. Compose overlays with the existing PIL/HTML→screenshot pipeline (compose_sq.py): chips with check/X icons, numbered clay circles, callout lines with dot anchors, stat blocks, Caslon/Inter type — desktop 2048×2048 + mobile-checked crops. Text NEVER rendered by the image model.
11. Export: 2048×2048 PNG (quality-95 JPG if weight matters; Shopify auto-serves WebP/AVIF variants), sRGB, <20MB, alt text written per slide (attach.py already does Files CDN + `productCreateMedia` + reorder + alt).

**Stage 4 — ship (≈30 min)**

12. Upload via Files + `productCreateMedia`, reorder so the gallery sequence = hero → in-use → scale → features → ritual → social proof ([Prodofoto](https://www.prodofoto.com/blog/shopify-product-gallery-sequence)).
13. Verify at 1440 and 412px (our standard check), including Shrine's zoom behavior on slide 2+.
14. Optional: build the one `taurra-infographic` live-overlay section for the slide(s) Nadil expects to re-copy often — `image_picker` + repeated `feature` blocks with `hotspot_x/hotspot_y` % ranges (taurra-hotspot schema), so text swaps happen in the theme editor with zero code.

**File specs (final):** 1:1 square, 2048×2048 export masters (Shopify displays best and keeps zoom crisp; supports to 5000²/20MB — no need to go higher), PNG for slides with fine line-work, sRGB, descriptive alt text per slide, per-slide filenames `gi-model-<n>_<variant>.png` matching our CDN handle conventions (clean names, no UUID suffixes).

---

## 6. Costs & effort

Traditional benchmarks (fetched 2026-11-01):

- Studio day rate: **$1k–$8k/day US mid-market; $10k–$25k/day high-end campaign** — [YetOnePro](https://yetone.pro/blog/photography-studio-pricing) (Jun 2026)
- Per finished image: **$15–$300** (white-background turnkey $25–$50; styled lifestyle **$75–$300**, higher model-led) — [YetOnePro](https://yetone.pro/blog/photography-studio-pricing)
- Amateur vs professional per image: **$15–$20 vs $50–$1,000** — [Pro Photo Studio](https://www.prophotostudio.net/blog/how-much-should-product-photography-cost/)
- The "same lip balm, two ways" example: $35 on a white sweep vs $220 styled with props and a hand model (YetOnePro) — i.e. the *annotated lifestyle* frame we want is the expensive end of traditional pricing.

AI-stack costs — Higgsfield (official help center for mechanics; plan $ from an Oct 2026 third-party read of higgsfield.ai/pricing, cross-corroborated — the pricing page itself is JS-rendered):

- Plans: Free $0 (no credits, watermark) · **Starter $19/mo (270 credits)** · **Plus $59/mo (1,200)** · **Ultra $129/mo (3,000+)** · Team $79/seat (1,000/seat, pooled). Credits don't roll over; CLI/API always deducts credits even on plans with "unlimited" web gens. ([HF help: plans](https://higgsfield.ai/creator-hub/help-center/plans/how-do-higgsfield-plans-work), [credits](https://higgsfield.ai/creator-hub/help-center/credits/what-uses-my-credits), [ThePostFlow pricing read, Oct 2026](https://thepostflow.com/ai/higgsfield-pricing))
- Effective per-image cost (HF convention ≈ 20 credits ≈ $1): **Nano Banana Pro 2K ≈ $0.10, 4K ≈ $0.20** · GPT Image 2.5 1K-Low ≈ $0.075, 2K-High ≈ $0.275 · Marketing Studio product shot 2K ≈ $0.075–$0.20 · Soul 2.0 image ≈ $0.006 · Remove Background $0.05 · Edit Text $0.18. ([HF blogs cited in §2.4](https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro))
- HF's own costed example: **a full 8–10 image product set ≈ $1.60–$2.40** ([HF blog](https://higgsfield.ai/blog/how-to-make-ai-product-photos-without-a-studio))
- Commercial rights on all plans incl. free ([HF help: ownership](https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially))

Our own measured cost: ~2 Higgsfield credits per base image (hf-square run, Oct 2026) — consistent with the ~$0.10–0.20/image figures above.

**The overlay/design layer, if outsourced instead of built:** freelancer/offshore infographic design ≈ **$25–$100 per image**; full listing-image packages **$200–$500** (6–7 images); agency listing images **$400–$1,000** (avg $750) ([Redd Studio guide](https://reddstudio.ai/guides/amazon-infographic-services), [Marissa Puttagio pricing, Apr 2025](https://www.marissaputtagio.com/blog/amazon-graphic-design-services)); Fiverr entry gigs $5–$15/image. AI-based infographic tools are the cheap middle tier ([Pixii roundup, Nov 2025](https://www.pixii.ai/updates/best-amazon-infographic-tools)).

**Bottom line:** a traditional studio-produced, designer-annotated 9–12 image set ≈ **$1,500–$8,000+** and 2–4 weeks; the same set via our AI stack ≈ **$2–$5 in credits + one working session**, with product fidelity QC as the real cost driver (human time, not dollars).

---

## 7. Pitfalls and mitigations

| Failure mode | What it looks like | Mitigation used by practitioners |
|---|---|---|
| Product drift | Wrong ridge count, grip shape, logo/wordmark misspelled | Reference image every run + explicit "EXACTLY the product shown" wording (our gen.sh); vision QC vs real photo; regenerate failures, don't retouch |
| Character drift | Same "model" with a different face across slides | Train a **Soul ID** (20+ photos) — "strong, no drift"; NB Pro alone "drifts over time" ([HF: Soul 2 vs NB Pro](https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro)); lock Moodboard + Soul HEX + one preset per series |
| Grade drift across the set | Slides look like different shoots | Generate hero at 2K, approve, then Color Transfer the hero's grade over the set ([HF fashion guide](https://higgsfield.ai/blog/ai-fashion-photo-generator)) |
| Text artifacts | Models render "some letter-shaped stuff" — they don't read the words ([Pebblely](https://pebblely.com/blog/ai-product-photos-text-extraction)); even NB Pro logs "invented text characters" ([arXiv eval](https://arxiv.org/html/2512.15110v1)) | Never let the model render body copy; if on-image text is unavoidable: quote exact strings, spell brand names letter-by-letter, give the logo its own reference so it is "copied, not redrawn," generate at 2K (small text blurs at 1K) |
| Plastic/uncanny skin | Waxy, pore-less "plastic skin" look | Prompt the micro-imperfection trio — visible pores, micro-asymmetry, fine micro-texture ([LifehackedAI](https://lifehackedai.com/articles/ai-image-failure-modes)); NB Pro is the model practitioners praise for skin in product-in-context shots ([Melius](https://www.melius.com/blog/product-in-hand-photos-ai)) |
| Edit-chain degradation | Quality loss after ~6 chained edits (BFL's own docs); identity softens late in chains | Always restart from the clean original + reference bundle; one change per turn; restate the keep clause every generation ([BFL](https://bfl.ai/blog/flux-1-kontext), [FelloAI](https://felloai.com/ai-product-photography)) |
| Water/soap translucency | Lather, condensation, translucency are high-drift-risk (no solid authoritative source found; reflections/glass treated as high-risk analogs) | Keep water-rendered regions small; specify refraction/condensation explicitly; verify per frame; composite real lather photos where possible |
| Product drift (the core SKU risk) | Silent changes to logo, label text, ridges, proportions, exact color even on "background-only" edits | A Photoroom vendor benchmark (4,250 gens, via [Lamina](https://uselamina.ai/blog/data-report-can-an-ai-image-generator-edit-any-part-of-a-product-photo-without-changing-the-prod)) put the best **full-product-fidelity pass rate at 29%** (38% with a dedicated fidelity layer) — so: keep the real product crop and generate only the surroundings when pixel-exact matters; hard-gate logos/labels; inspect "untouched" regions too; human fidelity approval before PDP |
| Uncanny hands/fingers | Extra/merged fingers, grips that don't contact the product, wrong scale — "models have no concept of the 3D geometry of a hand" ([Melius](https://www.melius.com/blog/product-in-hand-photos-ai)) | 3–4 variations per in-hand frame and keep the best; inpaint only the hand, not the frame; give real product dimensions in the prompt (proportions guessed wrong "roughly half the time"); state anatomy explicitly; or photograph a real hand and swap the product in |
| Moderation rejects | gpt-image-1 output-moderation on shower + bare skin (observed locally 2026-09-19) | Back three-quarter view, face out of frame, towel wrap — the framing that passed |
| Mobile illegibility | Baked desktop text unreadable at 412px | Baymard: design mobile-first or separate mobile crops (we ship desktop + mobile variants per slide) |
| Overlay/product collision | Chips covering the product at crop ratios | Percentage-anchored overlay positions with per-breakpoint offsets (taurra-hotspot pattern) |
| Prompt doesn't protect the product | Model "improves" the product shape/color | End every prompt with a keep clause — "Keep the product exactly as it appears in my photo: the same shape, proportions, colours and materials" ([FelloAI](https://felloai.com/ai-product-photography)) — our gen.sh BASE already does this |

---

## Tools table

| Tool | Role in pipeline | Strength | Weakness | Cost |
|---|---|---|---|---|
| **Higgsfield (Nano Banana Pro)** | Base images with exact product | 14 refs, photoreal, 4K, object-level edits, in-place inpaint | Identity drifts without Soul ID | ~$0.10–0.20/image |
| **Higgsfield (Soul 2.0 + Soul ID)** | Same model across the set | Trained face, no drift; Moodboard/Soul HEX brand locks | Text on image "not a core strength"; limited product-mockup support | ~$0.006/image + one-time training |
| **Higgsfield Marketing Studio (image)** | Fast templated product+avatar shots | 1,500+ templates; product slot; 9 photo formats (Studio white/UGC/Faceless/…) | Template look can read generic | ~$0.075–0.20/image |
| **Higgsfield Layers / edit suite** | Cutout, background, grade, relight, text fix | Remove BG $0.05, Edit Text $0.18, Upscale to 4K, Relight | Web-only for some flows | per-action credits |
| **GPT Image 2.5 (via HF or OpenAI)** | Slides where text must be baked | Best-in-class text rendering; 16 refs | Output moderation on shower+bare-skin (observed) | ~$0.075–0.275/image |
| **Claude Code + PIL/HTML compositor** | Overlay layer, exact typography | Pixel-exact Desert Rose tokens, reproducible, scriptable | Code pass needed per new layout | ~free (our time) |
| **Shopify theme (custom Liquid section)** | Live overlay alternative | Editable, crisp, localizable | Doesn't travel with the image (zoom/feeds) | one-time build |
| **Nano Banana Pro (direct API)** | Same as above, outside HF | 14 refs / 5 faces / 4K; cents per image | Same drift issues; no Soul ID | ~$0.04/MP (fal) |
| **Seedream 4.5 (ByteDance)** | Bases + batch multi-reference | #1 ranked T2I+editing (Sep 2025); 10+ refs | Text weaker than GPT Image | ~$0.045/image |
| **FLUX.1 Kontext (pro API)** | Instruction edits on a chosen base | Multi-turn, minimal drift | Degrades after ~6 chained edits; dev weights non-commercial | API cents |
| **Midjourney V7 `--oref`** | Identity/product lock for mood frames | Omni-reference covers objects | Occasional product distortion; weak in-image text | $10–$120/mo tiers |
| **Photoroom** | Backgrounds + **apparel** on-model | Fashion models, relight API, visual QA | Garment-centric; no pricing shown | subscription |
| **Caspa AI** | Hard-product + human model scenes | "Product stays unchanged"; A/B by audience | Generic look vs custom pipeline | $39–59/mo entry |
| **Pebblely** | Product scenes, label text extraction | Cheap, text-preserving | **No human models** | $9–$39/mo |
| **Canva Pro** | Overlay templates for non-coders | Fast, brand kit, non-designers learn in minutes ([ENX2](https://www.enx2marketing.com/photoshop-canva-figma-which-one-is-best-for-your-business-marketing)) | No pixel-exact token control; template look | $15/mo |
| **Figma** | Overlay design w/ components + auto-layout | Reusable chip components, crisp exports | Learning curve for non-designers | Free–$15/seat |
| **Photoshop** | Full compositing/masking control | Industry standard for cutouts/retouch ([ENX2](https://www.enx2marketing.com/photoshop-canva-figma-which-one-is-best-for-your-business-marketing)) | Overkill for us; $22.99/mo | $22.99/mo |

## "What to do first tomorrow" checklist

- [ ] **Audit the avatar library**: do we have ≥20 clean, varied, well-lit portraits of the current AI avatar? If yes → `higgsfield soul-id create --soul-2` (needs Basic+ plan — ✅ we're on **Plus** with ~1,193 credits as of 2026-11-01, confirmed via `higgsfield account status`). If no → generate the batch first (Soul 2.0 / AI Influencer), then train.
- [ ] **Create the Marketing Studio product entry** for The Polish: `higgsfield marketing-studio products create --title "The Polish" --image <real photos, multiple angles>` — one command, pays off every future generation.
- [ ] **Pull 15–20 Desert Rose reference images** (site screenshots, polish/ finals, live slides) into one folder as the Moodboard source; extract Soul HEX from the sandstone hero.
- [ ] **Write the 9–12 frame shot list** in a spec .md (frame, claim, preset, model, references) — hero (Studio white), 2–3 model-in-use (back-view/towel framing for moderation safety), 1 faceless usage, 1 scale, 2–3 macro features, 1 ritual steps, 1 works-with-any-wash, 1 social proof.
- [ ] **Generate slide 1 hero only** (Nano Banana Pro, 1:1, 2K, product ref + Soul ID + moodboard). QC against `final-01-hero.png`. Iterate prompt until product fidelity is 7/7 — this is the calibration image; don't batch until it passes.
- [ ] **Re-run compose_sq.py on the new base** to prove the overlay layer on a model-in-frame image (chips must not sit on the model's face/limbs — per-slide anchor coords will need adjusting).
- [ ] **Decide the one live-overlay slide** (likely ritual steps) and spec the `taurra-infographic` section (image_picker + feature blocks with % positions) as a follow-up spec for @taurra-shop — per the routing rule, no code until the spec exists.

## Sources

- [Baymard — Product Page UX: Include Descriptive Text or Graphics for Product Images](https://baymard.com/research-articles/product-images-descriptive-text)
- [Ideogram — AI Product Photography: From Packshot to Campaign](https://ideogram.ai/blog/ai-product-photography-workflow) (Oct 2026)
- [YetOnePro — Photo Studio Pricing: Day Rate vs Per Asset](https://yetone.pro/blog/photography-studio-pricing) (Jun 2026)
- [Pro Photo Studio — How Much Should Product Photography Cost?](https://www.prophotostudio.net/blog/how-much-should-product-photography-cost/)
- [ENX2 — Photoshop, Canva, Figma: Which One Is Best](https://www.enx2marketing.com/photoshop-canva-figma-which-one-is-best-for-your-business-marketing) (May 2026)
- blissal.com catalog fetch evidence (this session, 2026-11-01)
- Local repo evidence: kit/gallery_infographics/* (compose.py, compose_sq.py, attach.py, hf_square/gen.sh), sections/taurra-hotspot.liquid, memory/gpt-image-lifestyle-moderation-recipe.md
