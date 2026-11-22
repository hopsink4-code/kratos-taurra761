# Research task: controlled accent-color-on-headline-word experiment (within Desert Rose)

RESEARCH ONLY. Do not write Liquid/CSS/JS, do not touch sections/templates, do not run
`shopify theme check`, do not commit. Deliverable is one markdown report, written
INCREMENTALLY (append as you finish each section — a kill mid-run must not lose progress).

**RUN WITH SUBAGENTS.** You have the Task tool. Spawn parallel sonnet subagents for independent
tracks (at minimum: track 1 competitor pattern scan of colored-word-in-headline techniques on
premium AND loud-color DTC brands, track 2 WCAG contrast math for rose-on-word across every
Desert Rose background the headline could sit on, track 3 drafting 3-5 real candidate headline/
word pairs using copy already live in this repo, not invented claims). YOU stay the single
writer to the deliverable file. Run tracks concurrently.

Deliverable file: `/Users/nadilperera/Taurra/Website/shrine-work/accent_word_research.md`

## Context and the decision already made

Taurra brand law: `DESIGN.md` (Desert Rose: sandstone #F5E6D8, dusty-rose #D97B5A as the ONLY
accent, ink #1F1410, Libre Caslon Display headings, Inter body, no gradients, single-accent
rule — "Do use Tertiary for exactly one action per screen", "Don't mix Tertiary with alternate
accents; the single-accent rule is load-bearing", radii 4/10/20px, spacing in 8/16/32 steps).
`COMPONENTS.md` section 1 defines rose as reserved for interactive CTAs/links only, never
decorative headline text, as the system stands today. `CLAUDE.md` has Shrine Pro quirks (badge
block absolute-positioned only, margin steps of 3, block names max 25 chars, NEVER touch
`settings_data.json` -> `current.animations_type`).

**Why this research exists:** Nadil looked at Grovo+ and Grüns (gummy-vitamin DTC brands) and
asked whether Taurra should adopt their loud 3-color branding system (e.g. Grüns colors "21
vitamins and minerals" in green mid-headline; both brands use saturated accent colors directly
on words inside headlines, not just on buttons). @taurra-shop's assessment, which Nadil then
approved to research further: do NOT adopt the full loud 3-color system (it would undercut
Taurra's premium-minimal positioning — those brands are selling an "energetic daily habit"
feel that is the opposite of what Desert Rose is built for), BUT the narrower technique of
"accent color on one key word inside a headline, used sparingly" might be worth testing as a
controlled, low-risk experiment — separate from and smaller than adopting their whole palette
approach. This research evaluates ONLY that narrow technique, within the existing Desert Rose
palette (rose/ink/sand/surface/taupe — no new colors, no gradients, no font change). Do not
revisit or re-litigate the "should we adopt their whole color system" question — that's closed,
this is about the one narrow idea.

## What to actually test

1. **Does "rose on one headline word" pass contrast on every background it could realistically
   sit on?** Desert Rose headlines currently render in ink on: sandstone (#F5E6D8), surface
   (#FBF1E5), and (per the testimonial-spotlight research already in this repo, read
   `testimonial_spotlight_research.md` section 1 for the existing methodology) potentially an
   ink band in one proposal. Compute WCAG contrast of rose #D97B5A TEXT (not an underline this
   time — actual colored letters, which need the full 4.5:1 text minimum, not 3:1) on sandstone
   and surface. Cite the formula source and show the math — do not assume, the prior research
   in this repo already found rose fails 3:1 as a thin decorative stroke on these backgrounds,
   so check carefully whether full rose TEXT at heading size clears 4.5:1 (larger text has a
   different minimum — confirm which WCAG rule actually applies to large display type, cite
   it precisely: is there a "large text" 3:1 threshold that applies here, and does our Libre
   Caslon Display heading size qualify).
2. **Competitor pattern scan — colored headline words, both premium-minimal AND loud-color
   brands.** Find at least 3 examples of each: (a) premium-minimal brands that use a SINGLE
   colored word in an otherwise neutral headline sparingly (if any exist — note if this is rare
   among premium brands, that itself is a finding), (b) Grovo+/Grüns-style loud brands doing it
   liberally. What's different about HOW they do it (frequency per page, word choice — is it
   always a number/stat, or any word, size relative to surrounding text, is it ever used in
   MORE than one headline per page)? Cite URLs.
3. **Which existing Taurra headlines would be candidates, and does the colored word distort
   the claim?** Pull 3-5 REAL headlines already live in this repo (search `templates/
   product.json`, `templates/index.json`, and any `sections/taurra-*.liquid` default settings
   for existing heading copy — do not invent new headline copy) and identify which single word
   in each would be the natural emphasis target if this technique were applied. Flag any case
   where coloring a word would make an unsupported claim MORE prominent (same honesty discipline
   as every other research doc in this repo — a colored word draws the eye, so if the word is
   part of an unverifiable claim like "5K+ happy customers", coloring it makes the problem
   worse, not better; note this explicitsly for any headline that has this risk).
4. **Frequency rule.** Given the single-accent-rule is explicitly "ONE active element per
   scene" (MOTION.md), does a colored headline word on a page section that ALSO has a rose CTA
   button violate the rule (two rose elements visible in one viewport) or is it fine because
   the word is static, non-interactive, and reads as part of the SAME single accent "use" as
   the button? Research how other single-accent-rule design systems (search for "single accent
   color design system" best practices, cite sources) typically handle a decorative text accent
   coexisting with an interactive accent element in the same viewport.

## Deliverable: ranked proposals

Produce exactly 2-3 ranked proposals for HOW (if at all) to pilot this technique:
- Proposal A should be the most conservative testable pilot (e.g. exactly one section, one
  headline, one word, measured against a page that currently has no other rose element in the
  same viewport, so the single-accent-rule question in task 4 doesn't even arise in the pilot)
- Additional proposals can be bolder reads if findings support them
- Each proposal: exact section + exact existing headline + exact word, WCAG contrast number for
  that specific background, and a clear "revert trivially" plan (since this changes a locked
  brand rule, Nadil needs to see it live and be able to say no cheaply)
- A proposal to NOT do this at all is a valid ranked option if the research finds the risk
  outweighs the benefit (e.g. if rose text fails contrast everywhere, or if no clean pilot
  candidate exists without raising the double-accent question)

End with a one-paragraph recommendation and an "open questions for Nadil" list — whether this
constitutes editing a "locked" brand rule (DESIGN.md says "Reserve it" for rose, COMPONENTS.md
section 1 defines rose's only current job as CTAs/links) and needs his EXPLICIT sign-off before
any pilot touches live code MUST be in that list, stated plainly.

Do not build. Reading (not modifying) other files/git history in the repo is fine.
