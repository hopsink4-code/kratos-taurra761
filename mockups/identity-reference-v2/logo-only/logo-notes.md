# Taurra logo-mark run: notes

Date: 2026-11-28. Scope: the signature mark only. Palette, type, layout, copy voice and the wordmark (`logo-real.png`, #B98B6F) are unchanged from Run A.

**Winner: A1, the basin window.** It is a twin arched window on a projecting sill. Look again and the pier between the two lights is a pedestal basin standing on the ledge.

## Files

| File | What it is |
|---|---|
| `taurra-mark-final.html` | Final page with six sections: the mark, construction, three scale cuts down to 12 px, on colour plus lockups, applications (packaging corner, social avatar, app icon), and use rules. |
| `candidates/direction-a-1-basin-window.html` | A1, chosen |
| `candidates/direction-a-2-lavabo-niche.html` | A2, rejected |
| `candidates/direction-a-3-drop-door.html` | A3, rejected |
| `candidates/direction-b-1-bracket-pair.html` | B1, runner-up |
| `candidates/direction-b-2-hang.html` | B2, rejected |
| `candidates/direction-b-3-quadrant.html` | B3, rejected |
| `src/build.py` | Generates every page from exact shapely geometry. It runs self-checks before writing (below). |
| `src/proto*.py` | Exploration sheets: about 30 shapes tried before the six candidates were picked. Kept for the record. |

`build.py` checks each page before writing it:
- **Mark geometry:** one solid with one connected void, and the rim slit stays at least ~1 px at the smallest size each cut is used.
- **Self-contained:** no `http`, and no `url()` that isn't a data URI or a `#` reference.
- **Colours:** every hex value is in the Run A palette.
- **Copy:** no exclamation marks.
- **Wordmark:** every embedded PNG decodes byte-for-byte to `logo-real.png`.

## Direction A: dual-reading mark

### A1, the basin window: CHOSEN

**Reading one (immediate):** a twin arched window set in a wall, on a sill. It brings in light, morning, a bathroom wall and the door you close behind you.

**Reading two (the "oh"):** the pier between the two lights is a pedestal basin, with rim, bowl, stem and foot, standing on the ledge with light either side. Two details create it:
- a 1U slit that joins the two crowns and lifts the rim free of the lintel;
- two 3U fillets at the inner feet of the lights, which flare the stem into a pedestal.

**Construction:**
- Module 1U = arch radius / 6. The mark is 34U × 19U.
- Two 6U round-headed lights, 2U apart, with 2U jambs and lintel.
- A 3U sill that overhangs the wall by 2U on each side.

**Scale cuts:** the slit and pier are thickened so the mark holds at small sizes.

| Cut | Use | Changes |
|---|---|---|
| Large | 64 px and up | Base geometry |
| Small | 24–63 px | 2U slit, 4U pier |
| Micro | under 24 px | 3U slit, 5U pier, narrower 5U lights, foot fillets dropped |

**Why it won:**
- It is the only candidate where the second reading arrives late instead of at the same moment.
- It holds as a recognisable shape at 16 px. At micro size the basin reading fades but the window survives.
- The projecting ledge is Direction B's support gesture carried inside the winner, which is what the product does: it holds the ritual on the wall.
- Structurally soft (arches, a vessel at the centre, fillets, symmetry) without pink or petals.

**Honest weaknesses:**
- The early versions read as a "T": the pier between two round arches is naturally a trumpet shape. The foot fillets fix this at large and small sizes. At 16 px it can still read as a stubby "I" or "T". It was not derived from the letters of the name, but a stranger might assume it was.
- The outer silhouette is still a wide rectangle. Only the ledge overhang breaks it. It reads as "wall on a ledge", not "block", but it is not a bold silhouette.
- At 12 px it is a window. The basin needs about 24 px or more.

### A2, the lavabo niche: REJECTED

An arched alcove with a basin set into its foot.
- It reads instantly at every size, which is the problem: there is only one reading, because doorway and basin are seen together.
- A single arch inside a tile is the default wellness mark of recent years.
- The tile repeats the anonymous-block failure of the Lull Tile.

### A3, the drop door: REJECTED

A water drop with a doorway cut into its foot.
- At a glance it reads as a flame over a hearth.
- Flame-and-drop is stock plumbing and heating-company language (see prior art).

### Also tried in A, not carried to candidate pages (in `src/proto*.py`)
- **A1 open arcade** (doors down to the ground): reads as "m".
- **Arch over a reflected basin:** closes into a pill or "0" and looks medical.
- **Towel over a rail:** reads as "q".
- **Moonset niche:** one reading.
- **Fermata pause** (arc over a dot): prior art.
- **Doorway on basin:** reads as a padlock.
- **Bifora with an offset frame** (two humps): reads as "m" or "ω", and the notch at the valley is awkward.

## Direction B: refined bracket / support mark

### B1, the bracket pair: RUNNER-UP

Two shelf brackets, each one mounting edge plus one supporting quarter arc, mirrored so they close into a doorway.
- It is the strongest B, and the natural bridge to A.
- It breaks the brief's one-mounting-point rule.
- At 16 px the seam closes and it becomes a plain arch, the trend the brief warns against.
- Its idea (support becoming architecture) survives in the winner's ledge.

### B2, the hang: REJECTED

The paddle's domed top edge with its real soft-trapezoid hang-hole, measured from the product macros in the Wüsthof "The Cut" spirit.
- It is honest and specific, but it reads as a mailbox slot or a handbag.
- It sits one step from a product silhouette.
- Worth keeping as a secondary detail, for example a deboss inside a packaging lid.

### B3, the quadrant: REJECTED

A ledge, a quarter disc beneath it, and one mounting point. It is exactly the brief and exactly anonymous:
- generic Bauhaus geometry;
- an off-the-shelf bracket;
- close to the cove proposal already set aside.

### Also tried in B (in `src/proto*.py`)
- **Square minus quarter circle:** generic, and the cove again.
- **Cradle:** reads as "b".
- **Monoline hold:** reads as "P".
- **Corbel:** generic.
- **Hook:** reads as "J".
- **Hang-hole as a positive shape:** an anonymous bowl.

## Prior-art check (logged honestly)

All searches were web text searches, not a trademark-register search. Visual reverse-image search was not available in this run.

| Shape searched | Result | Decision |
|---|---|---|
| Flame + water drop | A stock template for plumbing and heating companies on several logo marketplaces (Dreamstime, Pinterest boards, logo.com generators). | Kills A3 and the warm-drop idea. |
| Single arch / arch above or below a wordmark | Flagged as a saturated wellness and skincare default in 2023-era "overused logo trends" round-ups (Creative Bloq, logodesign.net). | Kills a plain-arch answer, including A2. |
| Fermata (arc over a dot, "hold") | Used by several music organisations (Fermata Town, La Fermata, Fermata Works, a Fermata School of Music, a Philadelphia music venue). Also Hotel Fermata (Costa Rica, opened Dec 2025, has a spa) and Fermata Wellness (Seoul). Their actual logos were not verified. | Rejected for crowding. |
| Twin arched window | Thousands of generic arched-window icons on stock sites (Vecteezy, IconScout). A "Double Arch Mushroom Mark" template on logo-icons.com shows two domes side by side. A search summary also described a template with two arched window cut-outs inside a dome on a rectangular base. That is close to my rejected offset-frame bifora, which is one more reason it was dropped. | No mark found that uses the pier between two lights as a basin. Generic church and window-company logos use single arched windows. |
| Pedestal sink + arch, negative space | No brand mark found. Results were product listings and generic sink icons (Vexels, LogoDix). | Clear in this search. |
| Figure-ground ancestor | Rubin's vase (1915) is the acknowledged ancestor of reading a vessel between two shapes. | This is a technique, not a mark, so it is not a conflict. |
| Quarter-circle shelf bracket | A common product form and generic geometry. | Kills B3. |

**Recommendation:** before any trademark filing, run a proper visual search (WIPO Global Brand Database image search, plus USPTO / IP Australia design codes for arches/windows, 07.01.x, and basins, 11.x) on A1.

## Open questions for Nadil

1. **The T worry.** At small sizes the basin pier can still look like a "T" or "I". It is not built from the name, but some people will see "T for Taurra". Is that an acceptable accident (like Teapod's T-cup), or should the pier be pushed further from a letter, for example with a fuller round bowl that makes the windows asymmetric?
2. **Silhouette.** The outer shape is a wide rectangle broken only by the ledge overhang. Would you trade some calm for a more distinctive outline, such as a round-headed outer frame? I tried this; it read as "m" or "ω", so I held back.
3. **Home colour and naming.** I kept Bay as the mark's home colour per Run A, and never Clay beside the Clay wordmark. Is Bay right for the signature, or should the mark live in Umber on packaging? Separately: is "the basin window" fine as the internal name, or do you want a single earth-word name in the product-naming style?
