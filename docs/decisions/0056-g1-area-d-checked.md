# 0056: G1's area D (the hills), checked (models-plan M6)

Area D of the rest of G1's brief (decisions/0041) came back on
2026-11-28, after the note for it (decisions/0054, the art folder's
G1_Ground/G1_Area_C_Accepted.md). The art folder's
G1_Ground/review_pack/G1 adds:
- 13 pieces: the hill (G1#047), the path up (G1#054), the hilltop
  (G1#055) and its three steps (G1FLOOR#38 to #40), the two ledges
  (G1#052, G1#058) and five rock walls (G1#048, G1#049, G1#050, G1#053,
  G1#066);
- textures/hill.png (2048 px) and textures/rock_hill.png (1024 px);
- one materials.tsv line, G1GROUND_hill grass. The walls take the
  existing G1GROUND_rock stone.

With it, G1's ground is complete: 53 pieces. ChatGPT's checks, maps,
renders and notes are beside the pack.

Checked here (2026-11-28, the owner's PC):
- **The rest of the pack is unchanged:** the 53 installed files (the
  start area, areas A to C) are byte-identical to the pack's, but for
  materials.tsv, which gains the one line.
- **The colour checker** (the corrected one, decisions/0048): its output
  over the 53 pieces is byte-identical to the hand-off's.
  - Area D's pieces are all within: the colour 0.92 to 1.09 of the
    originals'.
  - The contrast at the camera: the hill pieces 18 to 25 % against the
    originals' 11 to 19 %, the walls 30 to 39 % against 29 to 36 %.
  - It marks the same 11 pieces as before (decisions/0054).
- **The ground checker:**
  - G1#047 is 95.7 % within, the same as its original. G1#055 is 90.5 %
    (its original 89.5 %), G1#054 98.7 % (88.2 %), the steps 97.7 to
    100 %, the same as theirs. The rest is collision above them (per the
    hand-off, the steps, mounds and the lift), as in the originals.
  - G1#049 is 100 % within (its original 66.7 % of 3 samples). G1#048
    is 43.3 % (10 %).
  - No holes.
  - Standing in the way: none, where G1#048's original stood in 1.
- **The files:**
  - 491,930 triangles (G1#049 117,696; G1#048 80,272).
  - Longest edges 0.508 to 0.515; no zero-area or repeated triangles; no
    extensions or animation; opaque RGB textures.
- **The textures, against the note's measures** (decisions/0054):
  - hill.png: 22.0 % green texels and 38.8 % brown, where the disc's
    HILL_GROUND has 22.1 and 39.3 %. Its brightness spread is 35 % (the
    disc's 30 %).
  - rock_hill.png: a brightness spread of 57 %, the disc's ROCK_WALL_02's
    own (rock.png 38 %, rock_farm.png 48 %). Its green and brown shares
    equal the disc's too, 5.8 and 31.9 %.
- **In the game,** with the installed build (5b8aaffd) in the scratch
  copy, the installed G1 pack (the start area, areas A to C) against the
  review pack, at ChatGPT's four spots: d1 the hill (-49.5, 63.5,
  -361.5), d2 the hilltop (81.5, 83.9, -478.5), d3 the upper path (-33,
  66.5, -408), d4 the south wall (its debug camera):
  - All 53 pieces load with the light carried over, and there are no
    messages.
  - **The mean colour** of the pixels that differ is 0.83 to 1.26 of the
    installed pack's. Those pixels are dark (means of 14 to 34), so the
    blue's ratio runs higher, up to 1.56 at d1's top.
  - **Frame times** (at d1, vsync off, two packs alike in each round):
    8.36 against 8.34 ms in the first round. The second and a third ran
    at 16.67 ms in either pack, capped at 60 a second by something
    outside the test. So no difference shows.
  - **The load:** G1's model pack takes 3.16 to 3.81 s against 2.56 to
    2.74 s, about 0.6 s more. The first update comes at 7.47 to 8.49 s
    against 6.71 to 6.92 s.
  - **The simulation hashes** over the 600-update G1 walk, with the pack
    (and C2's runestone, decisions/0057), equal the reference in the
    defaults and the baseline.
- **The look** (the art folder's G1_Ground/G1_Rest_Area_D_Checked.png):
  - The hill and the hilltop keep the disc's mix of green turf and
    brown, with grey stone breaking through. The stone patches on the
    hilltop read a little blue-grey.
  - The rock walls have sharp, fine cracks and modelled plates where
    the disc's are soft, blurred streaks. They read lighter than the
    disc's: at d3 the wall is 16 to 20 % brighter.

## Installed

2026-11-28 (the owner's "Install both"): the review pack's G1, all of
G1's ground (68 files, 53 .glb, 88 MB), as model_pack\G1, byte-identical
to the review pack. The previous G1 pack (the start area, areas A to C:
53 files) is kept as model_pack-G1-areaC-backup\G1 beside the game. The
exe is unchanged (5b8aaffd).

Checked in the installed game (an isolated APPDATA) at d1 to d4:
- All 53 pieces load with their light carried over, with no messages.
- d1 and d4 equal the checked frames above, but for the HUD's "LV 1"
  label (619 pixels, the owner's font; decisions/0047).
- d2 and d3 differ more (107,685 and 132,411 pixels): the checked
  frames had the disc's crystals, the installed game the new ones
  (decisions/0052, 0053). With the scratch copy given a copy of the
  installed model pack, its d2 and d3 equal the installed game's, but
  for the label.

Not yet: the owner's look in the game.
