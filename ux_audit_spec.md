# TASK: READ-ONLY UX + craft audit of the LIVE store (NO edits, NO pushes, NO commits)

Pages: https://taurra.store/ (homepage) and https://taurra.store/products/silicone-body-scrubber-taurra (PDP),
at 1440x804 and 412x915 (Playwright: NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules).
Fetch the rendered DOM + computed styles + screenshots. Do not modify any file in the theme or the repo
except writing the report file below.

Run, in this order:
1. ux-laws-reviewer skill, Standard mode, on both pages (score + severity-tagged findings + WCAG 2.2 snapshot).
2. tastemaker AUDIT SCRIPTS ONLY (from ~/.claude/skills/tastemaker/scripts): anti_slop_scan.py on the
   page HTML/CSS, audit_motion.py on assets/taurra-motion.js + taurra-animated-icons.css + base CSS,
   check_contrast.py on the real foreground/background pairs found in the DOM (CTA ink-on-rose #1F1410 on
   #D97B5A, taupe #9E7B6E captions on #F5E6D8, kickers, nav pill, sticky ATC). DO NOT run generate_palette
   or create a style-lock. DESIGN.md is law.
3. review-animations + make-interfaces-feel-better (quick mode) on our motion code and component CSS.

Respect context: DESIGN.md/COMPONENTS.md/MOTION.md are law. Flag only what violates a UX law, WCAG, or our
own spec. Single-accent, no-gradient, flat-matte are intentional - do not flag them as defects.
Truth-only marketing copy is fixed - do not suggest new claims.

Write /Users/nadilperera/Taurra/Website/shrine-work/UX_AUDIT_REPORT.md:
- Score per page (laws reviewer rubric), top 10 findings ranked Critical/Major/Minor with: page, element
  (selector), law/WCAG criterion, evidence (measured value), concrete fix (CSS/Liquid-level, specific).
- A separate "Quick wins under 15 minutes" list.
- A separate "Do NOT change (intentional)" list so we don't regress design decisions.
Report to me: model used, scores, the top 5 findings in one line each.
