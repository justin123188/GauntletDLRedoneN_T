# Plan: the model phase (draft for the owner, 2026-11-22)

Roadmap item 2 (HANDOFF §8). The owner asked to plan models together with
water, terrain, vegetation and material types. Nothing here is built yet.
Every feature below is NATIVE: a setting that is off in
`Settings::baseline()`, with the original mode bit-identical.

## What the game has (read from the code and research, 2026-11-22)

- **Scenery is named objects placed by the level.** Each level's OBJECTS
  package holds objects with 16-character labels (the labels the game itself
  looks up). Each object is made of parts: one texture each, plus an
  optional lightmap. The WORLDS file places them (G1: 930 placed objects,
  1,706 parts; research/geometry.md).
- **Collision is separate data** in WORLDS (G1: 3,461 records;
  research/collision.md). Changing what is drawn does not change where
  anyone walks. A new model must still follow the collision shape, or feet
  float or sink.
- **The scenery's light is baked.** Lightmaps (16 shades, they only darken)
  and vertex colours hold all of it (research/rendering.md). Characters and
  items are lit live by one sun direction and an ambient level. There is no
  list of the lights the lightmaps were made from.
- **Water** is ordinary scenery with animated textures: frame swaps (G3's
  WATER, JET, BIGSPLASH) and scrolling. Collision objects with flag 0x200
  set the wading height (C1WATER19; collision.md "Water"). The flag also
  marks some rock piles and flame holders. There is no water shader.
- **Plants** are cut-out textured cards: alpha-tested, with hard edges.
  Some nodes turn to face the camera (the CameraFace flags).
- **Characters** are rigid pieces, one per skeleton node (HEAD, the hands
  and so on). The original clips move each piece (gdl_play spawn_body,
  RigNode). The held weapon (WEAP_HOLD) hangs under the right hand. Enemies
  are built the same way, plus flip-book nodes (OANIM).
- **One material**, the GS-style GsMaterial. It has no normal, roughness or
  metal maps. The enhancements add point lights, torch lights, a sun shadow
  for characters, SSAO and bloom.
- **Tools at hand.** A research glTF exporter (tools/python, Linux,
  diagnostic materials; Blender imported its G1 scene). Bevy's tangent
  generator is already in the build. Bevy's glTF loader is not: adding it
  means new pinned dependencies (the `gltf` crates), explained when added
  (AGENTS.md rule 9).

## How replacement works

1. **Export.** A command (`gdl_play --export-models`, decisions/0021;
   built 2026-11-23) writes the originals to a folder (for the owner's
   copies, `model_work\export\` beside the game):
   - one `.glb` per object;
   - one scene per level, holding every placed object, the collision as a
     separate layer that is never drawn, and the water surfaces.

   New models are made in place against these. Characters get their
   skeleton (node names, rest pose), their pieces and a few clips for
   preview, with M8. Exports are disc-derived, so they are never uploaded.
2. **Model pack.** `model_pack\<source>\<LABEL>.glb` beside the game
   replaces object LABEL of that package, like `texture_pack\` does for
   textures. A missing or broken file falls back to the original model, with
   a message.
3. **Loading.** At level load, and again on F5. The glTF's own textures and
   material settings come with it.
4. **Gameplay never changes.** Collision, items, enemies and timing all
   stay the original data. The simulation hashes are the check.
5. **A checker for walkable ground.** It reports where a replacement floor
   is more than a set distance above or below the collision.

## Lighting new models (a choice for the owner)

- **A. Keep the game's light (recommended).** At load, each new vertex
  takes the original's baked light (lightmap × vertex colour) from the
  nearest original surface. Everything stays in the same mood with no
  baking work. Torches and the sun still add live highlights, through
  normal maps.
- **B. Modern live lighting.** The sun, point lights, ambient and AO light
  everything. This looks more modern, but the mood shifts from the
  original. It needs more renderer work, and there is no light list to
  start from.
- **C. Bake in Blender.** The best quality, but a lot of work per level,
  with the lights guessed.

The owner chose A, with live light on top (see the owner's choices below).

**Items have no baked light** (checked 2026-11-25 in the model export): none
of ITEMS_G's 278 objects carries vertex colours or a lightmap, against 849
of G1's 944 scenery objects with vertex colours. The game lights items with
the level's sun and ambient only (present_scene_light), wherever they stand,
and replaced items are lit the same way (decisions/0022). So option A is for
replaced scenery (M6); an item in a dark corner is as bright as one in the
open in the original. The remaster's option "Items in shade"
(decisions/0027, 2026-11-25) dims an item by the baked light of the ground
under it, original and replaced items alike, and since decisions/0032
(2026-11-26) tints it with half that light's hue.

## Material types

There would be a small library of surface types: stone, wood, metal,
ground, grass, foliage, water, lava, ice, cloth and skin.
- **Assigning types.** Each texture gets a type in `materials.tsv`
  (texture name → type and maps). Types are guessed from the labels (WATER*,
  LAVA*, GRASS*, BARK*) and shown in the texture dump page, where you
  confirm or change them.
- **Extra maps beside a texture** in the pack: `<name>_n.png` (normal) and
  `<name>_r.png` (roughness), with optional `_m` (metal) and `_h` (height).
  These work on today's models, before any new model exists.
- **Type behaviour:**
  - stone, wood and ground: bumps and shine under torches;
  - metal: highlights;
  - ice: gloss;
  - lava: glow and heat shimmer;
  - foliage: sway in the wind and let light through;
  - water: its own shader (below).
- **Free sources.** Poly Haven and ambientCG (CC0, no attribution needed)
  for realistic maps. Normal maps can also be generated from your ChatGPT
  textures.

## Water

- **W1, on today's water.** A water material with:
  - moving ripples, flowing the way the original texture scrolls;
  - a sky-coloured sheen at low angles;
  - glints from the sun and torches;
  - softer edges where it meets the shore (from the depth pass).

  The original animated texture stays visible underneath. Waterfalls and
  rapids get the same flow.
- **W2, replacement water meshes.** Finer meshes with visual waves. The
  wading height stays the original's.

## Terrain

- **T1, on today's ground.** Material types and maps, plus a detail texture
  that tiles fine grain over the ground near the camera. It hides big
  texels at high resolution: the largest gain for the least work.
- **T2, replacement ground for a level.** Exported together with its
  collision. Sculpted in Blender, with the walkable surface kept within a
  tolerance (the checker above). Rocks, ledges and smoother slopes go where
  the original is flat.

## Vegetation

- **V1, today's plants.** Wind sway (by height on the card), softer cut-out
  edges (alpha to coverage) and light shining through.
- **V2, replacement plants and trees.** 3D models keyed by label, like
  props. First targets, the owner (2026-11-22): G1's ground clumps of
  grass and reeds, which the owner finds weak.
- **V3, extra scatter (optional).** Grass and flowers on grass-type ground:
  drawn only, no collision, the same layout every time (seeded per level),
  with a density setting. After G1's art, the owner's choice 2026-12-01
  (decisions/0058, with the proposal: short cover on the walkable grass,
  shrubs off it).

## Characters (after the scenery)

- **Rigid pieces.** One replacement per piece, with the same pivot, so the
  original animations just work. The joints show seams, as the original
  does.
- **Skinned.** One continuous mesh with bones named after the nodes; the
  original animation drives the bones. It looks better, but needs weight
  painting (Blender's automatic weights, then cleanup).
- **Either way:** hit sizes, hand and head attachment points and the
  animations stay the original. New animations would be a separate step.

## Tools for the owner

**The owner's Blender experience is basic** (2026-11-23: "blender
experience is limited to make a cube of water smash into a sphere"). So
the owner chooses and scripts do the work: concept art, then an
image-to-3D tool, then our script fits the model to the original (size,
place, facing, polygon count, ground contact) and saves it into
`model_pack\`, then F5 in the game, and the owner says yes or "try
again". Blender by hand only for touch-ups, with click-by-click steps for
that one job.

- **Blender** (free): the current release, pinned once installed. Our
  scripts run it hidden (`--background`); tools/blender/check_glb.py
  imports exports and renders previews (decisions/0021).
- **A small Blender script or add-on from us.** It imports an export,
  checks size, pivot and polygon count, and saves into `model_pack\` under
  the right name.
- **Image-to-3D for rough models from ChatGPT concept art:** Meshy, Tripo,
  Hunyuan3D, TRELLIS. Expect cleanup: fewer polygons, UVs, textures. Check
  each tool's terms before sharing anything made with it.

## Proposed order

1. **M1** Material types on today's textures: the table, the guesses, the
   review page, normal and roughness maps. No modelling needed, and it sets
   the look direction early. Built 2026-11-22 (decisions/0015), with a gem
   type the owner asked for. The owner's playtest: "Looks good". The owner
   (2026-11-22): tune it further once better models and textures exist
   (strengths, types, hand-made maps), not before.
2. **M2** Water shader on today's water. Built 2026-11-22
   (decisions/0016): ripples, a wobbling texture, glints, a sheen and soft
   shores. The owner's playtest: "Looks good".
3. **M3** Foliage on today's plants: sway, edges, light through. Built
   2026-11-22 (decisions/0017): sway and light through leaves. Softer
   edges wait for MSAA, which ambient occlusion turns off. The owner's
   playtest: the moss, bushes and corn sway. G1's ground clumps of grass
   and reeds stay still; the owner wants them replaced in V2 rather than
   tuned.
4. **M4** Exporter: objects, level scenes and the collision layer, checked
   in Blender on Windows. Built 2026-11-23 (decisions/0021): every
   object of every level and shared package, and each level's scene with
   its COLLISION and WATER layers. Not yet: the player characters'
   models and skeletons (M8) and the items' own collision (counted).
   Checked in Blender 5.3.0: the counts agree, the textures load, and
   G1's collision lies on its paths and floors.
   The first test prop: G1's barrel is a flip-book (ITEMS_G
   BAROBJIDLE15F01 standing, BAROBJACTI16F01..F24 breaking,
   BAROBJDONE17F24 broken), so a replacement of the standing frame alone
   shows until the barrel is hit.
5. **M5** Model pack loader for props, with light transfer, F5 and the
   fallback. A handful of props on the first test level. First step
   built 2026-11-23 (decisions/0022): the model pack (by package and
   label, the fallback, live light) and tools/blender/fit_model.py,
   tested with a stand-in barrel in G1. The owner's barrel in the game
   2026-11-24 (the owner's playtest: "Looks good"); its breaking frames
   2026-11-24 (decisions/0023, tools/blender/break_frames.py: the fitted
   model cut into the original's pieces, each moved as the original's
   piece moves). Still to do: more of the owner's props (G1's chests: art
   brief 2026-11-25, docs/remaster/art-briefs/chest.md); light
   taken over from the baked scenery (option A) comes with replaced
   scenery, M6, since items have no baked light. The red and poison
   barrels 2026-11-24 (decisions/0024: the owner's barrel painted as the
   originals, tools/blender/recolour.py). Every realm's barrels 2026-11-24
   (decisions/0026: ten packages, files sharing their textures and
   geometry through tools/blender/share_data.py). Every world's chests
   but the desert's 2026-11-25 (decisions/0030); the desert world C's
   chests wait for its own overhaul (HANDOFF section 8, World overhauls).
   The treasure pickups (the shared POWERUPS package): the treasure
   barrels' brief 2026-11-26 (art-briefs/treasure-barrels.md), the other
   six pickups' brief the same day (art-briefs/treasure-pickups.md); the
   art delivered, checked and installed the same day (decisions/0031).
   F5 reloads the model pack (decisions/0033) and the pickups package is
   built once (decisions/0034), 2026-11-26. The junk chest's props: brief
   2026-11-26 (art-briefs/junk-chest-props.md), the junk pickup's new
   pipe, brick and wheel in the chest props' frames; checked 2026-11-27
   (decisions/0047) and installed the same day in every world's items.
   The gems (the crystals, the gargoyle pieces and the runestones): brief
   2026-11-27 (art-briefs/gems.md, decisions/0050), in three parts. The
   crystals checked and installed the same day, with the original's
   texture slide carried to replacements (decisions/0052). See-through
   crystals and a smooth aura in the game the same day (decisions/0053).
   The gargoyle pieces checked and installed 2026-11-28 (decisions/0055).
   The runestones checked and installed 2026-11-28 (decisions/0057).
6. **M6** Replacement ground for one level, with the collision checker.
   The owner (2026-11-26): M6 is a test on one level, and after it each
   level's terrain is part of that level's own overhaul; "I would also
   like to improve terrain geometry and not just texture" (T2 above: new
   ground geometry, the collision staying the original's, the checker
   keeping the walkable surface within a tolerance of it).

   **The M6 test (the owner's choices, 2026-11-26: G1, its start area
   first).** Read 2026-11-26 from the model export (levels/G1.glb, scratch):
   within 30 units of the hero's start (game (24.4, 0, 2.5)) G1 draws 10
   ground objects with 194 triangles (the G1#nn pieces: GROUND_01,
   SLOPE_01, GROUNDSIDE_01, SWAMP_03 with SWAMP_ANIMOVERLAY; G1FLOOR),
   over 446 collision triangles (337 walkable); the rest there is plants
   (corn, moss, marsh cards: M7). The steps:
   1. **Light carried over (option A), in the game.** A replaced level
      object is now lit live, as items are, and draws brighter than the
      scenery around it (decisions/0033's K1 platform). At load, each new
      vertex takes the original object's baked light (vertex colour ×
      lightmap, as ground_light reads it) from the nearest point of the
      original's surface, and the part draws as the scenery does (VU1
      program B, no lightmap). The test: a ground object replaced by its
      own export draws as the original. Built 2026-11-26 (decisions/0035):
      within about 1.5 / 255 of the original with material detail off
      (over the whole frame; per ground pixel 4 to 8). Since 2026-11-27
      (decisions/0037) the carried light draws through the original's
      lightmap pass (a ramp lightmap): 0.98 to 1.00 of the original, with
      ambient occlusion.
   2. **The checker** (tools/blender, also usable by the art tool): the
      new ground's surface against the level's collision layer over the
      walkable collision triangles: where it is above (feet sink) or below
      (feet float) by more than a tolerance. Built 2026-11-26
      (tools/blender/check_ground.py, decisions/0035), with holes and new
      ground standing over the path beside it. In the start area only
      G1#005 and G1FLOOR#02 are walked on (the collision exactly on their
      surface); the banks and the swamp bed are free.
   3. **The art brief** for the start area: new geometry for those 10
      objects in their own frames, the walkable surface within the
      tolerance of the collision, detail (ruts, roots, stones, banks)
      where heroes do not walk or within the tolerance; the swamp's
      animated overlay kept or redone (a replacement drops the original's
      texture scrolling). Written 2026-11-26
      (art-briefs/g1-start-ground.md, the art folder's G1_Ground): eight
      pieces, three walked on (G1#005, G1FLOOR#02, G1#004) and five free
      (G1#000, G1#001, G1#028, G1#029, G1#030); the swamp water (G1#063,
      G1#079) stays out. Vertices at most about 0.5 apart (the lightmap
      has about one texel a unit). The art delivered and checked the same
      day (decisions/0036). A fix round 2026-11-27 (decisions/0037,
      the brief's "Fix round"): the colour and contrast against the
      originals' (tools/blender/check_colour.py), bolder bank relief.
      Delivered and checked the same day (decisions/0038): both checkers
      pass; the colour is close to the original's in the game. Installed
      2026-11-27. The banks then get the original's vertical gullies in
      place of level layers (decisions/0039, the owner's choice). Keep
      the layered style for a drier realm. Delivered, checked and
      installed the same day (decisions/0040).
   4. **In the game:** frozen frames, the checker's report, the
      simulation hashes (the collision is the original's), the owner's
      playtest; then the rest of G1, then each level in its overhaul.
      G1's start area was accepted by the owner 2026-11-27
      (decisions/0040). The rest of G1: brief written 2026-11-27
      (art-briefs/g1-rest-ground.md, decisions/0041), four areas, A
      first. Area A checked and installed 2026-11-27 (decisions/0043).
      Area B checked 2026-11-27 (decisions/0046); the meadow's terraces
      asked for, and the colour checker corrected (decisions/0048); the
      terraces back, checked and installed the same day
      (decisions/0051). Area C checked and installed 2026-11-28
      (decisions/0054). Area D checked and installed 2026-11-28
      (decisions/0056).
7. **M7** Replacement plants and trees, and the optional scatter. First
   the game's side (decisions/0044): cut-out materials in the model pack,
   and the plant effects (decisions/0017) on replaced plants. Then G1's
   plants, with its buildings, to finish G1. The model pack already read
   cut-out, see-through and double-sided materials. Its types now mark
   plants with any of the three effects on, and CORN matches only as a
   word (decisions/0045). Plants keep their leaves as typed cards: the
   sway moves the texture. A sway of the shape is for later.
   G1's buildings, props and plants: brief written 2026-12-01
   (art-briefs/g1-buildings-plants.md, decisions/0058). 680 objects in
   four parts: the rest of the ground first (42 pieces under other
   names), then the plants and trees, then the buildings and props south
   and north of the river. 87 kits of copies; 41 moving objects, which
   the model pack moves as it moves their originals. check_colour.py
   reads cut-outs and see-through materials where they show. Part 1
   checked 2026-12-02 (decisions/0059), with a fix round for its two
   flat hilltop walls (check_faces.py measures face by face), checked
   2026-12-09 (decisions/0060).
8. **M8** Characters: rigid or skinned, your choice then.

**Each step gets:**
- an F10 row;
- a decision record;
- frozen-frame comparisons;
- the 600-update simulation hashes equal to the reference;
- your playtest.

## Owner's choices (2026-11-22)

- **Start with materials (M1).**
- **Extra grass and flowers:** yes, as an option (V3).
- **Art style, in the owner's words:** "an evolution of the game's core
  look", the way its designers might have made it with modern hardware.
  The working rules this gives:
  - Colours and palette come from the original textures, or from the
    owner's repaints in the same palette. Each realm keeps its colour theme.
  - Detail comes from the material maps (bumps, shine, depth), not from
    photo textures. CC0 photo maps may serve as bump and roughness sources
    only.
  - Shapes keep the original silhouettes and proportions, with rounder
    curves, bevelled edges and more polygons where the PS2 had to cut
    corners.
  - Readability from the game camera comes first: items, enemies, exits and
    danger must still stand out from the ground.
- **Lighting: keep the game's light as the base** (option A), with live
  light on top. The owner asked whether this still works once spells and
  effects get more particles and active lighting. It does: the baked light
  is the levels' fixed light, and the effect lights add to it, as the game's
  own spell lights and the torch lights already do (rendering.md, "Point
  lights"; enhancements.md "Lighting"). Normal maps make those live lights
  show bumps and shine. This mix of baked and live light is the usual way
  games combine them. The limits:
  - Baked shadows do not move. Moving shadows from effect lights would need
    shadow-casting point lights, which are costly, so only a few at a time.
  - The live light count (32 today) may need raising for particle-heavy
    effects.
  - Where a replacement model's shape is very different from the original,
    the transferred light is approximate. Such spots can be baked in Blender
    one by one (option C).

## M1 in detail: material types on today's textures

1. **The table.** `texture_pack\materials.tsv`: one line per texture name
   (the pack's 16-hex names) giving a type and options. The game writes the
   first version from guesses: label words (WATER, LAVA, GRASS, BARK, ROCK,
   WOOD, METAL, ICE), with the remaining textures marked "unsure". The
   texture dump page shows each texture's type, so the owner can check and
   correct them.
2. **Maps.** In the pack, beside a texture: `<name>_n.png` (normal),
   `<name>_r.png` (roughness), and optionally `<name>_m.png` (metal) and
   `<name>_h.png` (height). F5 reloads them. A generator makes first
   versions from the texture itself (height from brightness, then normal and
   roughness from that, shaped by the type). It is a starting point that can
   be replaced by hand-made or CC0-derived maps.
3. **Shading.** For parts whose texture has maps:
   - the mesh gets tangents, generated by Bevy's mikktspace;
   - GsMaterial reads the maps;
   - the live lights (spells, torches, the sun) use the bumped normal and
     the roughness for diffuse light and highlights;
   - the baked light gets a gentle bump shading from the sun's direction, so
     bumps show even away from torches.

   Parts without maps draw exactly as today.
4. **The setting.** F10 → Graphics, "Material detail", on by default in
   the Enhanced preset and off in the baseline and the original
   presentation.
5. **Checks:**
   - frozen frames of G1 and the Tower, with the setting on and off (off
     must be pixel-identical to the build before);
   - the simulation hashes;
   - the frame time on the owner's PC;
   - the owner's playtest.

Water (M2) and foliage (M3) build on the same table: their types choose
their shaders.
