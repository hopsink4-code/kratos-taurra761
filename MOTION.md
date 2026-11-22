# MOTION.md - Taurra motion system (law for all films/animations)

Durations: micro 150ms / standard 250ms / scene entrance 400ms / scene exit 300ms
Stagger: 6 frames (Remotion) / 60-80ms (web)
Easing: entrances spring({damping:200, stiffness:120}); exits bezier(0.16,1,0.3,1);
  NEVER linear; overshoot only via spring, never manual keyframes
Loop grammar: first frame == last frame; seamless; 2-4s micro-loops
Typography: word-by-word reveal (opacity + 12px translateY, 2-frame stagger);
  headline weight contrast 700/300; kickers uppercase letterspaced taupe
Palette in motion: sandstone bg, ink type, taupe support, accent #C67B5C / #D97B5A
  reserved for ONE active element per scene; NO gradients, NO glow, ever
Sound palette (ads only): plink=droplet, whoosh=transition, tick=counter,
  thump=logo lockup; -14 LUFS bed, sounds duck under VO
Critique rubric (vision pass, 1-10 each): easing readability, composition balance,
  typography hierarchy, palette compliance, physics credibility; fix anything under 7
