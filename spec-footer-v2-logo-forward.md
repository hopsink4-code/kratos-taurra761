Spec: Rebuild footer layout to match reference (v2), Desert Rose colors

SCOPE
Edit sections/footer.liquid ONLY. Do not touch sections/footer-group.json, config/settings_data.json, or any other file. Do not touch settings.animations_type (Shrine license token) anywhere, ever.

CONTEXT
We just shipped a footer (commit a9230f0, later cleaned up in 68f87ba) with: newsletter card at top, then brand column + Shop/Help/Company link columns in a row, then a 4-cell promise row, then a legal line. Nadil says he does not like this layout and wants it restructured to match a reference screenshot (a competitor's footer, "Grovo+"), but keeping our own Desert Rose colors (sandstone background, ink text, dusty-rose accent only on CTA buttons) — do NOT copy the reference's orange/peach palette.

REFERENCE LAYOUT TO MATCH (structure only, not colors)
Two-zone layout, not three stacked rows:
- LEFT ZONE (roughly 40% width on desktop): top-to-bottom stack of:
  1. Newsletter signup: a heading like "Join the list", an email input with a single arrow/submit button beside it (not a separate full-width "Sign up" button below — the input and submit control sit on one line, compact), a one-line disclaimer/incentive note below it, "Email me instead" style secondary link is NOT needed for us (skip it).
  2. Below the email signup block: our wordmark logo, rendered BIG (roughly 2.5x-3x the size it is in the header — this is the single most important visual change requested: "have our logo in big the same way"). Use the same ink-colored CSS mask technique already in the file (settings.logo via webkit-mask), just scaled up significantly. Place it with reasonable spacing below the newsletter block, left-aligned.
  3. To the right of (or just below, whichever reads cleaner at the chosen logo size) the big logo: the existing social icons row (already built — reuse the has_social_icons logic and markup, just reposition). If no social URLs are set, this row stays hidden exactly as now (that logic must not change).
- RIGHT ZONE (roughly 60% width on desktop, two columns side by side): reuse our existing Shop / Help / Company link columns content exactly as currently written (same links, same hrefs, same headings) — just visually grouped as two columns on the right instead of three columns in their own row. Consolidate Shop+Company into one column and Help into the other, or keep as reasonable — use your judgment on which two-column split reads best, but do not invent new links or drop any existing link.
- Do NOT add a legal/compliance disclaimer box like the reference's supplement FDA box — that is specific to their product category and not relevant to us.

BELOW THE TWO-ZONE AREA
Keep our existing 4-cell promise row (30-day money-back guarantee / free shipping / quality-inspected / reply within 1 business day) exactly as currently built, positioned below the two-zone area described above.

BELOW THE PROMISE ROW
Keep the existing legal line exactly as currently built: © {year} Taurra, Privacy Policy, Terms of Service, language selector. Do not change this.

COLOR RULES (hard constraint)
- Stay entirely within existing Desert Rose tokens: sandstone background, ink text/logo, dusty-rose (#C86848-family "clay"/accent colors already defined in the theme) ONLY on the submit button / CTA accents.
- Do NOT introduce the reference's orange/peach background or any new hex value not already used elsewhere in this theme's Desert Rose palette.
- The big logo must use the ink color mask (same technique as current footer code), not a new color.

NEWSLETTER FORM BEHAVIOR
Keep the exact same Shopify newsletter form action/logic currently wired (CASL consent line, Privacy Policy link, email field, Shopify customer subscribe endpoint) — only change the VISUAL layout: email input + a compact square/circular submit button with an arrow icon sitting right next to it on the same line, instead of a separate pill-shaped "Sign up" text button below/beside. Reuse an existing arrow icon already present elsewhere in this theme if one exists (check assets/icons or snippets/icon*.liquid); if none fits, a simple inline SVG arrow is fine, matching stroke weight used elsewhere in the theme.

RESPONSIVE
Mobile: stack newsletter block, then big logo (can shrink proportionally but must still read as prominent, e.g. not smaller than the current header logo), then social icons, then the two link columns stacked full-width, then promise row (likely 2x2 grid on mobile as it may already be), then legal line. Match the breakpoint pattern already used elsewhere in this file (989/749/359px).

VERIFICATION REQUIRED BEFORE YOU FINISH
1. Run `shopify theme check` — zero new offenses in footer.liquid vs the pre-existing baseline (currently ~216 total repo-wide; do not exceed that delta for this file).
2. Confirm settings.animations_type is untouched (you are not editing settings_data.json at all, so this should be automatic — just don't touch that file).
3. Report in your final summary: whether you reused an existing arrow icon or added an inline SVG, which two columns you grouped the links into and why, and the logo's new rendered width in both breakpoints (give actual rem/px values you set) so it can be checked against "the header logo, scaled 2.5x-3x."
4. Do not push or deploy — @taurra-shop (a separate process) will review the diff, run visual QC on a Shopify preview/live push, and deploy separately. Just commit locally with a clear message once theme check passes.
