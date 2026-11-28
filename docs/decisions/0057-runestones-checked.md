# 0057: The runestones (gems part 3), checked; the brief's card offsets corrected

Part 3 of the gems brief (decisions/0050) came back on 2026-11-28, after
the note for it (decisions/0055, the art folder's
Gems/Gems_Part2_Accepted.md). The art folder's Gems/review_pack adds the
thirteen stones, each in its package's folder (ITEMS_A, B, C, D, G, H,
I, J, K), and Gems/Runestone_material_additions.tsv with the thirteen
rows `RUNE<id>_stone stone`.

ChatGPT's checks, renders and notes are beside them.

**A correction to the brief.** The brief's table gave each glyph card's
centre in the stone file's frame, but its x was the game's: the tree
dump's NSPPLANE offsets (m42's rune-trees.txt), which the export negates
(decisions/0021). ChatGPT found it in part 3 and placed the cards at the
negated x. The brief's renders of the originals
(Gems_Runestones_Originals.png) placed the cards the same wrong way,
which is why strips of card showed beside several stones there.
- docs/remaster/art-briefs/gems.md and the art folder's copy now give
  the negated x, with a line saying so.
- The depth test below confirms it: with the negated x, each original
  stone shows its card only through its cut.

Checked here (2026-11-28, the owner's PC):
- **The files** (a scratch check, m48 runecheck.py):
  - 1,902 to 3,549 triangles (the originals 174 to 368); at most 4,000.
  - Each 0.995 to 1.035 of its original's size per axis (z, the depth,
    the most) and at most 0.016 outside the original's box.
  - One node with no transform, one buffer, no extensions or animation,
    no vertex colours. One opaque material, `RUNE<id>_stone`, with one
    1024 px RGB PNG.
  - No repeated or zero-area triangles. The open edges (24 to 101) are
    the back rims of the glyph cut, at z 0.359, just in front of the card
    (0.361). The originals' cuts are open there too (A1, C2, D2 and E1
    measured: 18 to 76).
- **The glyph** (an orthographic depth test from the front, 448 px over
  the stone, with the card at its tree offset and x negated): every new
  stone shows exactly the original's card pixels, 5,824 to 18,111 of
  them, with none more or fewer. With the brief's x the originals show
  different ones (for example A2 15,229 against 13,181).
- **The glow's colour** (gem_colour, decisions/0055): the new stones'
  textures have a spread of 0.08 to 0.09 (the limit 0.5, the cards' 0.78
  to 1.00), so the card still gives the colour.
- **In the game,** with the installed build (5b8aaffd) in the scratch
  copy, each rune's level (A3, K3, K1, B1, I2, I3, C1, G1, G4, D2, J6, J4,
  H3), the original stone against the new, frozen at update 242:
  - A first pass with the originals logged each rune's place and glow
    (GDL_DEBUG_GLOW) and its stone's facing (GDL_SCENE_DUMP). From those
    a debug camera 3.6 in front of each stone.
  - All 13 stones load, one line each, with no messages. For C1 the
    scratch copy took a new ITEMS_C folder with only the stone and its
    row.
  - The glow is the same before and after in all 13: blue 0.22, 0.57,
    1.00; red 1.00, 0.17, 0.13; yellow 0.83, 1.00, 0.00; green 0.04,
    1.00, 0.00.
  - **The simulation hashes:** decisions/0056's run had C2's stone.
- **The look** (the art folder's Gems/Gems_Runestones_Checked_InGame.png
  and Gems_Runestones_Checked_E1.png, each original beside its new one):
  - Each glyph shows through its cut as on the disc, now with a bevelled
    edge catching the light.
  - The stones are grey with lichen spots, where the disc's are olive
    with a mossy top. They read lighter: the face's brightness (with its
    glyph) is 1.17 to 1.45 times the original's. Their textures' mean is
    0.39, 0.38, 0.36 against the disc's 0.28, 0.28, 0.22.

## Installed

2026-11-28 (the owner's "Install both"): the thirteen stones into their
packages' folders, byte-identical to the review pack. Each package's
materials.tsv gains a comment line and its rows from
Runestone_material_additions.tsv (two rows in ITEMS_G, I, J and K, one
in the others). So the ITEMS tables are no longer all identical
(decisions/0047). ITEMS_C is a new folder, with the C1 stone and a
table of the usual first line, the comment and its row. The eight
previous tables (ITEMS_A, B, D, G, H, I, J, K) are kept as
model_pack-ITEMS-runes-backup beside the game. To roll back, restore
them and delete the thirteen stones and ITEMS_C.

Checked in the installed game (an isolated APPDATA), from the cameras
above:
- All 13 stones load, one line each, with no messages. The glow is the
  card's in all 13.
- A1, A2, A3, B1, D2, D3 and E1 equal the checked frames, but for the
  HUD's "LV 1" label (619 pixels, the owner's font).
- B2, B3, C1, C2 and D1 differ more (640 to 33,451 pixels): the checked
  runs had the disc's crystals and, for C2 in G1, no G1 pack. With the
  scratch copy given a copy of the installed model pack, they equal the
  installed game's, but for the label.
- C3 in G4 differed by 2,593 pixels, 1,974 of them in a fire's flames
  at the frame's edge. A second run of the installed game equals the
  checked frame, but for the label: those flames vary from run to run.

Not yet: the owner's look in the game.
