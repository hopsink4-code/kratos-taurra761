# TASK: Finish the remaining performance audit items (queued; run when Claude Code session resets)

READ FIRST: perf_and_color_bug_spec.md (context; Parts A2-A5 remain), UX_AUDIT_REPORT.md section 6 (Do NOT change).
Rules: live read-modify-write via Admin API (token /private/tmp/taurra_token; refresh /Users/nadilperera/Taurra/Docs/shopify-token.sh). Read LIVE files first; push specific files only; never a wholesale theme push; never touch animations_type or the license check; no design/copy/layout changes. Playwright: NODE_PATH=/Users/nadilperera/tools/meta-ads-scraper/node_modules node <script>.js, waitUntil:'load'.

## ALREADY DONE (do not redo; verified live by the owner's agent)
- layout/theme.liquid: the shopify.jsdeliver.cloud/js/config.js script tag REMOVED (it was rewriting to unroutable 240.1.2.3 and hanging page load; backup /private/tmp/theme.liquid.before_config_js_removal).
- Material Symbols subset: 4.0MB -> ~10KB (commit 762c1dd); icons verified rendering correctly on the homepage header.
- Hero image fetchpriority=high (same commit).
- Buy box Scrubber 1 colour snap-back bug FIXED (commit 3d829c1); all 9 colour combos verified live; cart shows two lines, total 3749, discount line present.
- Current measured speeds (desktop): /collections/all DCL 481ms load 830ms; /pages/contact DCL 515 load 861; PDP DCL 622 load 1002 LCP ~500ms; / DCL 523 load 1005 LCP ~392ms.

## REMAINING (small)
1. JS error: the PDP used to log twice `Uncaught TypeError: _0x434ab7[_0x3a73d3(...)] is not a function` (obfuscated). A re-check today showed 0 page errors, so it may be intermittent or already fixed by the font/config changes. Reproduce across 5 fresh loads of the PDP and 2 of / with CDP runtime Domain + stack capture; if it appears, identify the script (initiator, url, stack) and whether it is Shrine runtime, an app embed, or our code. If it is OUR code, fix it (push that file only). If it is Shrine's vendored runtime or an app, report only - do NOT modify Shrine runtime.
2. Third-party inventory: list every external script/stylesheet/host on /, the PDP, /collections/all with size + sync/defer/async. Confirm GSAP (cdn.jsdelivr.net) is loaded async and degrades safely; confirm js.shrinetheme.com main.js is the only required Shrine runtime. Report anything unexpected; fix only what is ours and safe.
3. Lazy-loading sweep: below-fold images/videos on / and the PDP should be loading="lazy" (except the LCP element); the Orbit section video must use preload="metadata" and not fetch before nearing the viewport. Verify with a network log that no large media is fetched before scroll. Fix only in our files (taurra-orbit.liquid etc.); report Shrine-vendored issues without changing them.
4. Slow-4G + 4xCPU spot check on / and the PDP (CDP Network.emulateNetworkConditions 1.6Mbps/150ms + Emulation.setCPUThrottlingRate(4)): FCP/LCP/CLS numbers before and after your changes; confirm nothing regressed from today's fixes.

Verify with real measurements before/after each change; screenshots for anything visual; theme check zero new offenses on touched files; one commit with a clear message; scrollWidth == viewport at 1440/412/390 after any push. Report concisely: findings table, what you changed and why, commit hash, anything you could not verify.
