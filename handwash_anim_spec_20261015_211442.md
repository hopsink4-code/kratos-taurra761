# TASK: Animate the handwash icon (it was missed — it IS live on the PDP)

## Bug
The "WORKS WITH ANY WASH" ritual card on the live PDP shows the handwash icon as a
STATIC PNG. The previous icon run wrongly concluded this icon wasn't on the PDP.

## Fix
1. Locate the live card (ritual section, "WORKS WITH ANY WASH") and confirm the icon
   slot (it renders taurra-dr-handwash.png or similar PNG).
2. Build an animated SVG version matching the other animated icons' style: cupped hand
   static (ink outline, sandstone fill per the existing matte icon set), the three
   suds bubbles RISE gently and one POPS softly (scale up + fade, opacity peak .8)
   in a 3s seamless loop. transform/opacity only; reduced-motion -> static.
   Palette: sandstone #EAD9C4 fill, ink #1F1410 outline, rose #D97B5A bubble accents
   (match the existing animated set exactly).
3. Swap it into the card slot (same routing as droplet/scrubber/hook animated icons —
   the icon router already maps names to animated SVGs; add 'handwash').
4. Size: this card's icon must render at the same role size as the other ritual tip
   icons (56px desktop / 44px mobile per the icon sizing pass — check the slot and
   apply the same size; the user explicitly said this one was too small).

## Verify + push
- Live read-modify-write; theme check zero NEW offenses.
- Live PDP 1440x804 + 412x915: the WORKS WITH ANY WASH icon animates (check the SVG
  is present and CSS animation applied), size matches sibling icons; no overflow.
- Screenshot /private/tmp/handwash_anim.png (desktop) + _mobile.png.
- Commit: "Animate handwash icon: suds bubble loop, size-matched to ritual tips".
Report: files changed, computed icon size before/after.
