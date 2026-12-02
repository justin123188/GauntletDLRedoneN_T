# 0058: The brief for G1's buildings, props and plants; the checkers read cut-outs

decisions/0044's step 4, begun on the owner's "Yes, start it": the brief
for the rest of G1, which finishes the level
(docs/remaster/art-briefs/g1-buildings-plants.md, with a copy in the art
folder's G1_Buildings_Plants).

## The survey

Read 2026-12-01 from the model export (levels/G1.glb and objects/G1, the
export of decisions/0021; scratch m49). G1 draws 835 scenery objects.
Each was sorted by its textures, in this order:
1. installed ground (the 53 pieces of decisions/0040 to 0056);
2. effects: camera-facing, or any of FLAME00, LAMP_GLOW, NICEGLOW,
   EMBERS_01, BURNT_02, TRAMPLE, GROUND_TRAN, BRIDGE_BLEND, COLORS,
   CIRCLE_SHAD, AAAWHITE;
3. water: RAPIDS00, SWAMP_03, SWAMP_ANIMOVERLAY, WATERFALL;
4. creatures: RAVEN, RAVEN_02;
5. moving: file flags & 0x1000;
6. more ground: ground textures only;
7. plants: CORN_*, GRASS_TUFFS, MOSS_*, BRANCH_01 or MARSH_02 with no
   building or prop texture;
8. trees: bark and root textures, with at most CUTLOG03;
9. props: the hay, straw, woodpile, crate, lamp, torch, wagon, rope,
   pulley, spike, saw, cog, sun dial, mill blade and water wheel
   textures, with at most wood;
10. buildings: the rest.

One correction by hand: G1NC#0, the windmill's stone lift, carries a
CIRCLE_SHAD shadow, so rule 2 took it for an effect. It moves, and is
part 3's.

Each object's area is the ground briefs' area of the ground piece under
its centre (a ray down from its top). Where none is under it, the nearest
piece's triangle centroid, for 74 objects.

The walk figures are check_ground.py's measure with each original as its
own replacement: the walkable collision under it, the share within 0.10,
and the walkable samples beside it where it stands in the way.

**The finding: 42 ground pieces the ground briefs missed.** Those briefs
took the pieces named G1#nn and G1FLOOR#nn. These 42 carry ground
textures only, under other names (LOFTEDSU, POLYSURF, POLYSURFACE,
PPLANE):
- 24 rock walls, mostly along the edges and at the hilltop;
- 8 ground strips;
- 5 hill-ground pieces (the hilltop's three squares are walked on, 94 to
  95 % within);
- 4 earth sides at the lake by the start;
- 1 slope.

They are the brief's part 1, under the rest-ground brief's rules.

**The parts:**

| Part | What | Objects | Shapes | Floors walked on | Moving |
| --- | --- | --- | --- | --- | --- |
| 1 | the rest of the ground | 42 | 42 | 4 | 0 |
| 2 | plants and trees | 157 | 117 | 18 | 0 |
| 3 | buildings and props, the start area and areas A and B | 243 | 164 | 31 | 20 |
| 4 | buildings and props, areas C and D | 238 | 175 | 27 | 21 |
| stays | effects, water, ravens, camera-facing ropes | 102 | | | |

"Floors walked on": walked within 90 % or more with at least 50 samples.

**Kits** (copies of one shape):
- Objects with the same materials, vertex and triangle counts were fitted
  vertex by vertex to the first copy: a similarity transform (Umeyama).
- A copy counts when every vertex is within 0.02 and the UVs are the
  same.
- The result: 491 shapes, 87 of them with copies (276 objects). 25 copies
  are scaled and 78 tilted.
- Every copy rebuilt from the table's own rounded numbers is within
  0.0185 of its file.
- Seven kits have copies in both parts 3 and 4.

## The checkers

tools/blender/check_colour.py:
- **Cut-out and see-through materials** (alphaMode MASK or BLEND) are
  measured where they show:
  - each sample weighs by the mipmap's alpha there;
  - for MASK, the texture is cut at alphaCutoff before the mipmaps, so a
    mipmap's alpha is the share that shows, as the game's cut-out
    mipmaps keep it;
  - for BLEND, the alpha / 255;
  - the mipmaps average the colour weighted by alpha;
  - a material's share is of the area that shows.
- Opaque materials are measured as before, their alpha ignored.
- A .glb whose buffer is in a file beside it is read (plain relative
  names only), as check_ground.py now does too.

Verified (scratch m49):
- **G1's 53 ground pieces:** the output is byte-identical to the old
  checker's.
- **With only the hidden texels repainted** (white or magenta, at alpha
  0 under BLEND and alpha < 128 under a MASK copy), every number is
  unchanged.
- **POWERUPS' crystal cores** (BLEND): the numbers differ, as they
  should.
- **ITEMS_G** now reads its 103 pieces. Both versions failed there before,
  on its external buffers.
- **check_ground.py:** the same output for G1#065 and G1#047 as the art
  folder's copy.

## Moving parts in the model pack

No moving scenery had been replaced in the game before. Decisions/0033's
K1 platform does not move. So, before the brief asked for it, a control
(2026-12-01, scratch m49 movetest.ps1 and movedump.py):
- **The setup:**
  - the installed build (5b8aaffd) in the scratch copy, with no G1 pack;
  - two debug cameras, the windmill's and the mill house's;
  - frozen at update 300 and at 420, with GDL_SCENE_DUMP at frame 1500;
  - first the disc's objects, then ten moving objects replaced by their
    own exports: the windmill's four sails (G1GROUP20 to 23), its hub
    (G1MILL_BLADES), the stone lift G1NC#0 and its post G1NS#00, the
    water wheel G1NSNC_MILL_WHE, and the lifts G1ELEV1 and G1ELEV2.
- **All ten load.** Three are lit live, as their originals are: G1NC#0,
  its post G1NS#00 and the water wheel have no lightmaps on the disc. The
  other seven carry their originals' light.
- **What moved:** between 300 and 420, 24 of the replaced meshes move on
  the disc:
  - the sails, about a quarter turn, so the two frames look alike;
  - the hub;
  - the stone lift and its post;
  - the water wheel.

  The two lifts did not move in that time.
- **The result:** at both moments and from both cameras, each of the 24
  is drawn as a replacement at exactly its original's world transform.
  So is every other replaced mesh (92 of 92 and 34 of 34).
- **The frames against the disc's:**
  - the windmill's: 148,936 pixels differ at 300 and 152,609 at 420;
  - the mill house's: 66,465 and 66,200;
  - at most 248, on the replaced objects only. The largest are the water
    wheel and the lift G1ELEV2.

So the game moves a replacement as it moves its original. The brief asks
for moving parts in their files' frames, within their originals' boxes
plus 0.3.

**The water wheel and the lift.** Both looked darker as replacements. A
third run of the mill house's view at 420 had a materials.tsv in the pack
naming each of the ten objects' materials with the types the game guesses
from the disc's labels. It changed:
- **The water wheel:** its box's mean is 45.4, 39.4, 31.2, the same as
  the disc's. Without the list it was 23.3, 17.2, 9.0.
- **The whole frame:** 11,524 pixels differ (at most 112), down from
  66,200.
- **The lift's platform is still dark:** 12.1, 8.0, 1.9 against the
  disc's 29.8, 16.5, 4.5. Without the list it was 11.8, 7.7, 1.7.
  - The scene dump shows its replacement parts with lightmaps and detail
    maps.
  - One difference seen in every replaced object: the disc's parts are
    sampled at the GS level of detail with their TEX1 K (scale.z −5 to
    −2.9, scale.w 1). The replacements use ordinary mipmaps (0, 0).
  - The water wheel has the same difference and matches, so this is not
    shown to be the cause. The cause is not found (Open).

So the brief asks for a materials.tsv line for every material.

## Every original as its own replacement

A second control (2026-12-01, scratch m49 allload.ps1): all 680 of the
brief's originals in the scratch copy's model_pack/G1 at once (the
installed build 5b8aaffd), the start, frozen at 300, two runs with the
disc's objects and two with the pack, GDL_FRAME_LOG on.
- **All 680 load,** with no model pack messages.
- **660 carry their original's light.** 20 are lit live, as their
  originals are:
  - G1XDNS, a tree trunk with roots;
  - G1NCNSNODE#0 to #6, the seven lanterns;
  - G1NC#0 and its post G1NS#00;
  - the water wheel G1NSNC_MILL_WHE and the cogs G1NS#08 to #10;
  - the small windmill's hub G1GROUP82 and sails G1GROUP83 to #86;
  - the sun dial G1NCNS_DIAL.

  The table's `light` column marks them "live" and the rest "baked".
- **The frame:** 329,973 pixels differ from the disc's (at most 72), on
  the plant cards and the fence. The whole frame's mean is 25.2, 26.1,
  12.1 against the disc's 25.0, 25.8, 11.9. The two runs of each are
  identical.
- **The load:** the pack takes 5,461 ms the first time (a cold disk
  cache) and 629 ms after.
  - From load to the first update: 3,788 and 4,137 ms with the disc's
    objects;
  - 9,392 ms cold and 4,523 ms warm with the pack.
  - This is the originals' 680 files; the art's will be larger.

## The art folder

The art folder's G1_Buildings_Plants (outside the repository; derived
from the disc):
- the brief's copy;
- G1_BP_Objects.tsv and G1_BP_Kits.tsv;
- the map by part, part 1's map with three labelled close-ups, and a
  sheet of 15 game views;
- private_export with:
  - the 680 originals (copies of the export's, none missing);
  - levels/G1.glb (SHA-256 b764100fef2e5399…, the same as the export's
    and G1_Ground's);
  - the 86 scenery textures;
- checkers/ with the two updated checkers.

## The ground scatter

The owner asked (2026-12-01) whether short plants are coming to the
ground itself. They are planned: models-plan V3, the extra scatter
chosen as an option on 2026-11-22. The brief doesn't include it. It is
the game's side, not ChatGPT's.

**When: after G1's art** (the owner's choice, 2026-12-01).

Proposed to the owner, not yet decided:
- grass and a few flowers, about ankle high, only on walkable ground
  typed grass. Each blade is coloured from the ground texture under it;
- taller clumps and shrubs only off the walkable collision: slopes,
  walls, the feet of buildings;
- the plant sway, and perhaps bending aside around the heroes;
- an F10 → Graphics switch and density, off in original mode;
- drawn only, outside the simulation.

## Open

- **The COLORS markers** (G1NS_MARKER#0 and #1, flat 5.6 and 6.3 unit
  squares at the windmill's lift and in the log yard) draw a rainbow
  cross in this build's G1. Whether the PS2 draws them was not checked.
  They stay out of the brief.
- **The lift G1ELEV2's platform** draws darker as its own export, even
  with a materials list (above). The cause is not found. Check it again
  when the art's lift is installed.
- **The game's type guesses from labels slip** on two of the disc's
  materials: WATER_BLADE_04, the water wheel's blades, is typed water
  (the word WATER), and MIL_BLADE, the windmill's sails, metal (the word
  BLADE). This is the original objects' look in this build, not the
  PS2's. Fixing the guesses would change NATIVE material effects on the
  disc's objects, so it is left for the owner to decide. The brief types
  the replacements' blades wood and the sails cloth.
- **Not yet:** the art, and the owner's look at the brief.
