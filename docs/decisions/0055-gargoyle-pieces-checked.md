# 0055: The gargoyle pieces, checked

Part 2 of the gems brief (decisions/0050, art-briefs/gems.md) came back
on 2026-11-27. The art folder's Gems/review_pack/POWERUPS adds
GARGEAGLGROUP1, GARGLIONGROUP1 and GARGSERPGROUP1 (the eagle's feather,
the lion's claw, the serpent's fangs). Beside them:
- three materials.tsv lines (Gems/Gargoyle_material_additions.tsv:
  GARG*_gold metal bump=0.9 rough=0.22, as the treasure's coins);
- renders, ChatGPT's checks, its source script and a hand-off note.

Checked here (2026-11-28, the owner's PC):
- **The files:**
  - 2,736, 2,784 and 2,628 triangles (the originals 202, 334 and 313;
    the brief's limit 3,000);
  - each exactly its original's bounds, to the thousandth;
  - the same single node as its original, with no transform, so the
    feather stays centred on its node;
  - closed surfaces: no open edges, and no edge on three triangles;
  - one buffer, no extensions, no animation;
  - one opaque material each, named as asked, with one embedded 1024 px
    RGB texture.
- **The original is drawn by its UVs:** the client has no reflection
  mapping, and GOLD_REF is opaque (alpha class 0). The game slides or
  animates none of the gold (decisions/0050's texture modifier check).
- **In the game,** with the installed build (5b8aaffd) in the scratch
  copy and the three lines merged into its POWERUPS table, at update
  242 from the hand-off's close-up cameras (GDL_DEBUG_CAMERA):
  - A1's feather, C1's claw and G1's fangs: the three files load in each
    level, and there are no messages.
  - Each piece is at its original's place and size. The feather's barbs
    and shaft, the claw's sheath and the fangs' scales show (the art
    folder's Gems/Gems_Gargoyle_Checked_InGame.png).
  - **The glow changes colour a little.** Gem glow lights a pickup's
    surroundings in its texture's colour (gem_colour: the mean, its
    largest channel 1). The new gold is less saturated:
    - the original GOLD_REF's light is 1.00, 0.75, 0.12;
    - the new pieces' 1.00, 0.72, 0.27 (the feather), 1.00, 0.68, 0.20
      (the claw) and 1.00, 0.73, 0.26 (the fangs), as the hand-off's
      telemetry gives.
    - The walls and floors near the pieces are 1 to 3 levels bluer. At
      A1, 470,839 pixels differ, 402,432 of them by 1 to 3. With bloom
      off it is 426,372, so it is not the bloom.
  - **The simulation hashes:** decisions/0054's run had the pieces too.

## Installed

2026-11-28 (the owner's "Install both"): the three files into
model_pack\POWERUPS, byte-identical to the review pack, and their three
rows (GARGEAGL_gold, GARGLION_gold and GARGSERP_gold, metal bump=0.9
rough=0.22, from the art folder's Gargoyle_material_additions.tsv)
appended to its materials.tsv. The previous POWERUPS folder (the crystals
and the treasure: 45 files) is kept as model_pack-POWERUPS-crystals-backup
beside the game. To roll back, restore materials.tsv from it and delete
the three GARG files.

Checked in the installed game (an isolated APPDATA), from the close-up
cameras:
- The three files load at A1, C1 and G1, with no messages.
- C1 equals the checked frame, but for the HUD's "LV 1" label (619
  pixels, the owner's font).
- A1 and G1 differ more (54,495 and 28,328 pixels). A1's checked frame
  had the disc's blue crystal, and G1's had no G1 pack.
- With the scratch copy as installed (the crystals, the G1 pack, these
  files and rows), its A1 and G1 equal the installed game's, but for the
  label.

## The note for part 3

2026-11-28, the art folder's Gems/Gems_Part2_Accepted.md (the owner's
"Yes, write them"). Measured for it:
- **The runestones' glow colour.** gem_colour takes the texture whose
  scaled mean colour has the widest spread between its channels. From
  the export:
  - the cards: 0.78 (blue), 0.87 (red), 1.00 (yellow, green);
  - the stones: 0.21; the shadows: 0.37.
- **In the game** (G1, GDL_DEBUG_GLOW=1, the scratch copy): RUNEC2
  glows 0.83, 1.00, 0.00, the yellow card's colour.

The note asks for two things:
- the stone's overall colour with its weakest channel at least half its
  strongest (a spread under 0.5);
- a Runestone_material_additions.tsv with the thirteen `RUNE<id>_stone
  stone` rows.

ITEMS_C has no folder in the installed pack yet, so its stone (C1) will
need a new folder and table.

Not yet: the owner's look in the game; part 3, the runestones.
