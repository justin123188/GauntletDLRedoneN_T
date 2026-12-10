# Brief: G1's buildings, props and plants

G1's ground is done and in the game: the start area and areas A to D,
53 pieces (decisions/0040 to 0056). This brief finishes the level: the
rest of what G1 draws, **680 objects in four parts**. As with the ground,
the parts go one at a time, part 1 first. Hand each part back on its own.
We check it in the game, and any notes on it carry into the next part.

## What is in the folder

The art folder's `G1_Buildings_Plants`:
- `G1_BP_Objects.tsv`: every object, by part. Its label, area, what it is
  (read from its textures), whether it moves, its light ("baked" or
  "live", see "The light"), its textures, triangles, size and centre
  (game x, y, z), the walk figures below, and its kit.
- `G1_BP_Kits.tsv`: the objects that are copies of one shape, with each
  copy's placement (see "Kits").
- `G1_BP_map_parts.png`: the level from above, coloured by part.
- `G1_BP_map_part1.png`, with labelled close-ups `_hilltop`, `_crossing`
  (the waterfall) and `_lake`: part 1.
- `G1_BP_views.png`: the original in the game at 15 spots. Each spot has a
  player's view and an overview from higher up.
- `private_export/objects/G1/`: the 680 originals. Also
  `private_export/levels/G1.glb`, the level with the collision, and
  `private_export/textures/`, the 86 textures of G1's scenery as PNGs.
- `checkers/`: check_colour.py and check_ground.py, updated (see "The
  checkers").

Game coordinates, as in the ground briefs: x across, y up, and z more
negative toward the hills. "North" is toward the hills (up on the maps).
The files use the export's frame, with x negated against the game's.

What the table's walk columns mean (check_ground.py's measure, with each
original as its own replacement):
- **Walked samples:** the walkable collision under the object's surface.
- **Walked within:** the share of those samples within 0.10 of the
  surface. At 90 % or more the object is a floor that heroes walk on: a
  plank floor, a platform, a lift's top, flagstones. A low share means
  the collision under it is the ground, not the object.
- **In the way:** walkable samples beside the object where the original
  already stands over the path (2 units of headroom).

## The four parts

| Part | What | Objects | Shapes | Original triangles | Floors walked on | Moving |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | the rest of the ground | 42 | 42 | 389 | 4 | 0 |
| 2 | plants and trees | 157 | 117 | 1,406 | 18 | 0 |
| 3 | buildings and props south of the river (the start area, areas A and B) | 243 | 164 | 2,482 | 31 | 20 |
| 4 | buildings and props north of the river (areas C and D) | 238 | 175 | 1,833 | 27 | 21 |

"Shapes" counts each kit once. The areas are the ground briefs' areas;
`G1_BP_map_parts.png` shows them.

### Part 1: the rest of the ground, 42 pieces

The ground briefs covered the 53 pieces named G1#nn and G1FLOOR#nn. These
42 pieces carry the same ground textures under other names (LOFTEDSU,
POLYSURF, POLYSURFACE and PPLANE):
- the rock walls along the edges (ROCK_WALL_02, 24 pieces);
- the hilltop's rocks, with their hill-ground tops (HILL_GROUND, 5);
- ground strips (GROUND_01, 8);
- the earth sides at the lake by the start (GROUNDSIDE_01, 4);
- one slope (SLOPE_01, G1POLYSURF#007).

Pairs of pieces at one spot (a rock with a hill-ground top, a rock face
in bands) are named on the close-ups. The rest-ground brief's rules apply
as they stood for area D: the light, the colour and contrast, the 0.10
tolerance on walked-on ground, vertices at most about 0.5 apart, and the
seams with the installed pieces.
- **Walked on:** the three hilltop squares G1PPLANE514#0, 515#0 and 516#0
  (94 to 95 % within) and the rock G1POLYSURF#029 (93.5 %).
- **The textures:** reuse the installed ones. Match each piece to its
  neighbour: `rock_hill` or `rock_farm` for the rock, `hill`, `path`, and
  the start area's `bank` and `gully` for the earth sides. Materials:
  `G1GROUND_<surface>`, as installed. Add a texture only for a surface
  that has none yet.

### Part 2: the plants and trees, 157 objects

- **The corn**, 80 objects:
  - the tops (CORN_TOP_02, 38);
  - the edge cards (CORN_BLEND, 19): flat cards along the fields' edges,
    lying on the ground. 18 of them are walked on, so keep them flat,
    within 0.10;
  - the stalks (CORN_BASE_05, CORN_MID_01, 16): the big ones cover
    fields of up to 9,400 square units;
  - the side cards (CORN_SIDE, 7).
- **Grass tufts** (GRASS_TUFFS, 13), **hanging moss** (MOSS_WAD_02, 12),
  **bare branches** (BRANCH_01, 10) and **marsh reeds** (MARSH_02, 6).
- **The trees:**
  - fallen logs (TREEBARK_01 with CUTLOG03, 13);
  - stumps (9);
  - trunks with their roots (ROOT_BASE_02, 8);
  - trunks (BARK_02, 4);
  - cut trunks (2).

### Part 3: buildings and props south of the river, 243 objects

The start area and areas A and B. Among them:
- the windmill: its stone tower, shingle cap, cloth sails (G1GROUP20 to
  23, a kit of 4) and hub (G1MILL_BLADES), and the stone lift beside it
  (G1NC#0);
- the mill house: its water wheel (G1NSNC_MILL_WHE), stairs and docks;
- the fields' sheaves (21, kits of 14 and 6) and haystacks (3);
- the dry-stone walls (31) and the stone bridge;
- the lifts (G1ELEV1 and G1ELEV2), the floating logs at the bridge
  (G1ELEV3 to 5) and the gates (G1BACKGATE1 and 2, with their floors
  G1FLOOR#41 and 42);
- lanterns, brackets, woodpiles, pulleys, ropes, crates and carts.

### Part 4: buildings and props north of the river, 238 objects

Areas C and D. Among them:
- the barn: its plank walls, thatched roof, barn floor and palisade;
- the log yard: logs on trestles, saws and woodpiles;
- the small windmill (G1GROUP82 to 86) and the sundial (G1ELEV9 and
  G1NCNS_DIAL);
- the hilltop gate (G1GROUP109 and 110), its plank walls and torches;
- carts, crates, straw bales (22), cogs and spiked stakes.

### What stays the original's: 102 objects

These are effects, water and creatures, which get their own steps:
- flames (46), scorch marks (16), lamp glows (7), embers (4) and other
  glows (2);
- trampled leaves (2), the ground and bridge blends (3), shadows and
  markers;
- the camera-facing ropes G1FFNC#0 to 3, which turn to face the camera;
- the rapids, the swamp and the waterfall;
- the ravens (9).

## Rules for every part

### The files

- **Each object in its original's file name and frame.** The export
  places each object at its spot in the level, with no node transform.
  Keep it there: the game draws the new file where it draws the original,
  and moves it as it moves the original (see "Moving parts").
- **Materials:**
  - names `G1PLANT_<name>`, `G1PROP_<name>` and `G1BUILD_<name>`
    (`G1GROUND_<surface>` in part 1);
  - at most about 3 materials an object;
  - one line each in `materials.tsv`, for every material, reused ones
    too. A material with no line gets no detail maps, and the game
    guesses its type from its name. In our test the water wheel drew
    about half as bright without its lines (decisions/0058).
- **Textures:**
  - a shared `textures/` folder;
  - PNGs, 1024 or 2048 for buildings and large pieces, 512 for small
    props;
  - the base colour factor at 1;
  - no vertex colours;
  - no repeated or zero-area triangles.
- **Types** in `materials.tsv`:

  | Type | For |
  | --- | --- |
  | `wood` | planks, beams, posts, doors, carts, crates, logs, bark, trunks, stems, the water wheel's blades |
  | `stone` | walls, the tower, flagstones, slabs, the bridge |
  | `metal` | saw blades, cogs, spikes, lantern frames, brackets, nails and bands |
  | `cloth` | the sails, ropes and sacks |
  | `grass` | hay, straw, thatch and grass tufts |
  | `foliage` | corn, leaves, reeds and hanging moss |
  | `ground` | earth, and straw lying flat on the ground |

### Cut-outs and see-through cards

The game reads glTF MASK and BLEND materials, and doubleSided. Its plant
effects (decisions/0017, 0045) sway a plant by moving its texture, not
its shape, and let light through leaves.
- **Leaves, corn, reeds, moss and grass tufts:** cards with a MASK
  material, alphaCutoff 0.5 and doubleSided. Their alpha is only 0 or 255:
  cut-out mipmaps keep their coverage only then.
- **BLEND** only for a single soft card. The game sorts BLEND per mesh,
  not per triangle, so crossing cards in one BLEND mesh draw in the wrong
  order. Use MASK wherever cards cross.
- **The sway moves the texture:**
  - by up to about 0.017 of its width (u) and 0.005 of its height (v)
    for foliage;
  - 0.010 and 0.003 for cut-out grass.

  So keep a transparent margin of at least 2 % of the texture's width
  and 1 % of its height around each leaf's opaque texels, inside the part
  of the texture its card uses. Then the sway never pulls in a
  neighbour's leaf or a hard edge.
- **What sways:**
  - foliage always sways, opaque or not. So trunks, stems and bark are
    `wood` and never share a material with leaves;
  - grass sways only when it is cut out or see-through. Opaque hay,
    straw and thatch stay still;
  - straw lying flat on the ground (HAY_STRANDS, 13 objects) is `ground`,
    so it stays still.

### The light

The game carries each original's baked light to its new model. Each new
vertex takes the light of the nearest point on the original's surface.
- **Keep new surfaces near the original's.** A face far from any of the
  original's faces takes the light of whatever is nearest: an overhang or
  a beam may take a wall's dark side.
- **Paint the shading of your own shapes** into the textures: darker in
  recesses, grooves, undersides and between planks, lighter on edges.
  Paint no light of the level's own: no cast shadows or torch glow.
- **20 objects are the exception** (the `light` column of the table says
  "live"). They have no baked light: the game lights the originals live,
  as it lights items, and so lights their new models the same way. Paint
  only their own shading, as for the rest. They are:
  - the tree trunk G1XDNS;
  - the seven lanterns G1NCNSNODE#0 to #6;
  - the stone lift G1NC#0 and its post G1NS#00;
  - the water wheel G1NSNC_MILL_WHE and the cogs G1NS#08 to #10;
  - the small windmill's hub G1GROUP82 and sails G1GROUP83 to #86;
  - the sun dial G1NCNS_DIAL.

### Shape and size

- **The look**, in the owner's words "an evolution of the game's core
  look":
  - keep the original's silhouettes, proportions and palette;
  - use rounder curves, bevelled edges and more polygons where the PS2
    cut corners;
  - readability from the game camera comes first.
- **The size** (the box of each object against its original's):
  - **Buildings, walls, fences, floors, platforms, gates and doors:**
    each side within 0.3 units of the original's. The collision stays
    the original's: a wall moved in leaves a gap where heroes stop, and
    one moved out swallows their feet.
  - **Props:** within 10 % per axis, on the same base.
  - **Plants and trees:** within 15 % per axis, on the same base.
  - **Moving parts:** within the original's box plus 0.3, since they
    pass close to other things.
- **Floors that heroes walk on** (80 objects: walked within 90 % or more
  in the table): the top within 0.10 of the collision, with no holes
  (check_ground.py).
- **Nothing over the path:** the checker's "in the way" no worse than the
  table's figure for the original, and 0 where it is 0. Some originals
  already stand in the way, among them the woodpile G1LOFTEDSU#117
  (1,066), the plank floor G1FLOOR#25 (635) and the carts G1GROUP150 and
  153 (78 and 72).

### Triangles

These caps are for the first round. We measure the frame times and the
load at each part's check, and raise them if they hold.

| Kind | At most |
| --- | --- |
| Plant cards (corn, grass, moss, reeds, branches) | 2,000 an object; 20,000 for corn pieces whose largest face is over 1,000 square units |
| Trees, trunks, logs and stumps | 4,000 |
| Props | 3,000; 8,000 for the carts, the water wheel and the sundial |
| Buildings, walls, roofs, floors, fences and gates | 15,000; 2,000 for posts, beams, trestles and plank pieces under 20 square units |
| Part 1's ground | the rest-ground brief's density |

Every copy of a kit counts. In all, about 300,000 triangles for part 2
and 500,000 each for parts 3 and 4. For comparison, the installed ground
has 1.88 million. With its last area the frame time was 8.36 ms against
8.34 ms before (decisions/0056).

### The colour

As for the ground (`check_colour.py`):
- each object's mean colour within 10 % of its original's per channel;
- the contrast at the camera at least 80 % of the original's.

The checker in this folder measures cut-out and see-through materials
where they show (see "The checkers").

## Moving parts

41 objects move in the game: the `moves` column of the table. They are:
- the lifts (G1ELEV1, 2, 8, 12 and 13, and the stone lift G1NC#0 with
  its post G1NS#00);
- the gates and their floors (G1BACKGATE1 and 2, G1FLOOR#41 and 42);
- the windmills' sails and hubs, and the water wheel;
- the sundial (G1ELEV9 and G1NCNS_DIAL, with G1FLOOR#31) and the cogs
  (G1NS#08 to 10);
- the floating logs (G1ELEV3 to 5) and the moving platforms (G1CRATE1
  and 2, G1PLAT1, G1FLOOR#29 and 44);
- the arm G1WOOD_ARM, two rock pieces (G1ELEV10 and 11) and two fences
  (G1XS#31 and G1XSNC#12).
- **The frame:** keep each in its file's frame and place. The game moves
  the new model as it moves the original. We checked this with ten moving
  objects replaced by their own exports: every part that moved was drawn
  exactly where its original was, at both moments tested. The ten were
  the windmill's sails, hub and stone lift, the water wheel and two lifts
  (decisions/0058). All 680 originals also load together as their own
  replacements.
- **The size:** within the original's box plus 0.3.
- **Walked on:** the lift tops, the gate floors and the moving platforms
  within 0.10 at the pose in the file.

## Kits

87 shapes have copies: 276 objects in all (`G1_BP_Kits.tsv`). For
example, the 14 and 6 sheaves, 13 of the loose straw, 9 trestles, 7 each
of lanterns, lamp brackets, plank walls and straw bales, and the four
sails of each windmill.
- **Make each kit's model once**, over its first copy (the `first copy`
  column).
- **Each other copy** is that model under the copy's placement, in the
  file's (glTF) frame: copy = t + scale × R(q) × first copy. The table
  gives q (qx, qy, qz, qw), the scale and t (tx, ty, tz).
  - `yaw` gives the same turn about y, in degrees, for the copies that
    are not tilted.
  - Some copies are scaled (25) or tilted (78; 30 of them by less than
    a degree, some turned on their side or upside down).
  - Bake the placement into the vertices, so that each file keeps no
    node transform, as the originals do.
  - Each copy keeps its own file, under its own label, and the same
    textures.
- **The check:** rebuilt from the table's own numbers, every copy is
  within 0.019 units of its file. A copy also has the same UVs as its
  first copy.
- **Seven kits have copies in both parts 3 and 4.** Make them in part 3,
  and place their part 4 copies in part 4.

## The checkers

Use the two in `checkers/`. They replace the G1_Ground copies and work on
the ground as before.
- **check_colour.py** now measures cut-out and see-through materials
  where they show. Each sample weighs by the texture's alpha there:
  - for MASK, the texture cut at its alphaCutoff first, so a mipmap's
    alpha is the share that shows;
  - for BLEND, the alpha / 255.

  A material's share is of the area that shows. Opaque materials are
  measured as before: on G1's 53 ground pieces its output is
  byte-identical to the old checker's.
- **Both checkers** also read a .glb whose buffer is in a file beside it.

    python check_colour.py private_export/objects/G1 review_pack/G1
    python check_ground.py private_export/levels/G1.glb <label> review_pack/G1/<label>.glb --map <label>_map.png --report <label>_check.json

Run check_ground.py on each walked-on floor and on anything with an "in
the way" figure.

## What to hand back, per part

- **The part's files** in `review_pack/G1` in this folder, with their
  textures and `materials.tsv` lines. Reused ground textures keep their
  names and contents.
- **The checkers' output:**
  - `check_colour.py` on the part ("all within");
  - `check_ground.py`'s reports and maps for its floors and for anything
    with an "in the way" figure.
- **Renders** from about the game's camera at the part's spots, beside
  the original, as in `G1_BP_views.png`.
- **A short note** of what changed, and of any kit made or reused.

We will check each part in the game here.

## Part 1 delivered

2026-12-02: ChatGPT's 42 pieces in the art folder's
G1_Buildings_Plants/review_pack/G1 (G1_BP_Part1_Handoff.md). Checked in
decisions/0059: both checkers pass, and in the game the floors, the
light, the frame times and the simulation hashes hold. The ridge
G1POLYSURF#049 across the first hilltop square reads as a light slab.

## Part 1 fix round

2026-12-02 (the owner's "Let's fix the ridge first"): the art folder's
G1_Buildings_Plants/G1_BP_Part1_Fix.md, with G1_BP_Part1_Fix_Views.png
and checkers/check_faces.py (the repository's
tools/blender/check_faces.py). It covers two flat rock walls on the
hilltop: the ridge #049 and the step wall G1POLYSURF#047 at the second
square.
- **Both were left flat:** part1_rock.py fades the relief out within
  about 2.6 units of walkable collision, and both lie within it.
- **Their faces carry the new rock texture's light and dark patches:**
  on #049, 1.42 to 1.55 and 0.67 to 0.77 of the disc's; on #047, 0.64 to
  1.56.

Asked for:
- **The colour:** each of the disc's faces within 10 % per channel
  (check_faces.py "all within").
- **The look:** the other walls' plates and dark joints, by the joints in
  the texture's placement or by relief:
  - within the brief's 0.3;
  - cut into the rock where a wall faces a walked square;
  - "in the way" no worse;
  - the seams closed.
- **The textures:** rock_hill.png unchanged.
- **The other flat pieces:** G1LOFTEDSU#130 rendered, and treated the
  same if it reads as a slab; the moss strip G1POLYSURF#080 left as it
  is.

The other pieces stay as delivered.

Delivered 2026-12-03 (passed on 2026-12-09), checked in decisions/0060.
#047, #049 and #130 were rebuilt in a new texture, ridge.png. It redraws
the disc's ROCK_WALL_02 at 1024 px with traced plate joints, and the
joints are cut up to about 0.25 behind the disc's surface.
- check_faces.py: all 14 faces within, at 0.95 to 1.10.
- The ground: as the originals.
- In the game: the ridge and the step wall at the disc's colour, within
  2 % from the cameras. #130 is a little lighter in its deep shadow.

Installed 2026-12-09 (decisions/0060).
