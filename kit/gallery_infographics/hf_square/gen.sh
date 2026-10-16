#!/bin/bash
# usage: gen.sh N model "scene" "text spec"
N=$1; M=$2; SCENE=$3; TEXT=$4
REF=/Users/nadilperera/Taurra/Products/polish/final-01-hero.png
BASE="Premium minimal e-commerce product infographic, perfectly square 1:1, flat matte sandstone #F5E6D8 background, no gradients, no glow. The product is EXACTLY the pink silicone body scrubber paddle shown in the reference image: soft pink (#F0B8C0 tone), rounded rectangle paddle with a finger loop cutout at top, diagonal chevron ridges, a center oval raised grip embossed with the lowercase word taurra. Keep its shape and color faithful. Typography: clean geometric sans-serif, UPPERCASE, letterspaced, ink #2B2622 headline, taupe #8A7A6C small labels, thin ink callout lines ending in small dot anchors, small rose #D97B5A accents only. Quiet premium, minimal, generous whitespace. Render ONLY these exact texts, spelled exactly, nothing else, no extra words, no logos: $TEXT. Scene: $SCENE"
higgsfield generate create $M --prompt "$BASE" --image-references $REF --aspect_ratio 1:1 --resolution 1k --wait --wait-timeout 10m 2>&1 | tee s$N.$M.log | tail -3
