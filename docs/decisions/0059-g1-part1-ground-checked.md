# 0059: G1's buildings and plants, part 1 (the rest of the ground), checked

Part 1 of the buildings and plants brief (decisions/0058) came back on
2026-12-02: the 42 ground pieces the ground briefs missed. The art
folder's G1_Buildings_Plants/review_pack/G1 has:
- the 42 pieces;
- seven textures (bank, gully, hill, moss, path, rock_farm, rock_hill);
- a materials.tsv with six lines.

ChatGPT's checks, renders, sources and notes are beside it
(G1_BP_Part1_Handoff.md).

Checked here (2026-12-02, the owner's PC; scratch m50):
- **The files against the brief and the installed pack:**
  - the 42 labels are exactly the brief's part 1;
  - the seven textures are byte-identical to the installed pack's;
  - the six material lines are already in the installed table, so it
    stays as it is;
  - no name clashes with the installed 53;
  - the installed G1 pack is unchanged (byte-identical to
    G1_Ground/review_pack/G1);
  - the art folder's checkers are the repository's.
- **The materials:**
  - the 24 rock walls: G1GROUND_rock, 19 with rock_hill and 5 with
    rock_farm;
  - the four earth sides at the lake: bank and gully;
  - the slope G1POLYSURF#007: gully, bank and moss;
  - the five hill-ground pieces and four ground strips: hill;
  - the other four strips: path.
- **The colour checker:** its output is byte-identical to the hand-off's.
  All 42 are within, the colour 0.93 to 1.08 of the originals'. The
  contrast at the camera:
  - the rock walls 26 to 50 %, against the originals' 9 to 41 %;
  - the earth sides 21 to 23 % (19 to 25 %);
  - the strips and hill-ground 8 to 23 % (4 to 16 %);
  - the slope 22 % (13 %).
- **The ground checker:**
  - The four floors are 94.4, 94.3 and 95.1 % within (the three hilltop
    squares) and 93.5 % (the rock G1POLYSURF#029), the same as their
    originals. The new tops are at most 0.035 to 0.047 below the
    collision on the squares, 0.093 on the rock.
  - The other pieces with walkable collision under them have the same
    shares as their originals.
  - No holes.
  - Standing in the way: 352 samples, each piece the same as its
    original (the squares 87, 102 and 50; G1POLYSURF#047 50, #049 32).
- **The size:** every side is within 0.28 of the original's outward
  (G1LOFTEDSU#095's bottom, below the lake's water) and 0.06 inward (the
  squares' tops). The brief's limit is 0.3.
- **The files:**
  - 225,590 triangles. The largest are G1LOFTEDSU#105 (22,993),
    G1POLYSURF#089 (21,970) and G1LOFTEDSU#064 (19,694). G1's ground then
    has about 2.1 million.
  - The longest edges are 0.494 to 0.512.
  - No zero-area or repeated triangles, no extensions or animation,
    opaque RGB textures.
- **The lake's texture:** bank.png against the disc's GROUNDSIDE_01. Its
  green texels are 4.4 % against 3.4 %, its brown 93.9 % against 82.9 %,
  its brightness spread 33 % against 50 %.
- **In the game:**
  - The setup: the installed build (5b8aaffd) in the scratch copy, the
    installed G1 pack (53 pieces) against it plus the 42.
  - The spots: ChatGPT's five (the lake by the start, the cliffs above
    the farm, the waterfall crossing, the shelves below the hilltop, the
    hilltop square), each from the player's view after a teleport and
    from ChatGPT's debug camera. Also the other two hilltop squares, with
    the same offsets.
  - All 95 pieces load with their light carried over, with no messages.
  - **The mean colour** of the pixels that differ is 0.64 to 1.76 of the
    installed pack's. Those pixels are dark (means of 5 to 33).
  - At the waterfall crossing, the player's view shows none of them. The
    teleport lands where the game camera sees only the hero, with either
    pack.
  - **Frame times** at the hilltop square (vsync off), three rounds:
    8.90, 8.64 and 8.20 ms with the installed pack, against 8.72, 8.47
    and 8.25 ms. The first round overlapped my picture making; the third
    ran alone. No difference shows.
  - **The load:** G1's model pack takes 3.49 to 3.57 s against 3.10 to
    3.22 s, about 0.4 s more. The first update comes at 7.81 to 7.95 s
    against 7.25 to 7.75 s.
  - **The simulation hashes** over the 600-update G1 walk, with the
    pack, equal the reference in the defaults and the baseline.
- **The look** (the art folder's G1_BP_Part1_Checked.png, the five
  debug-camera pairs, and G1_BP_Part1_Ridge.png):
  - The cliffs above the farm: the disc's flat, stretched streaks on the
    tall wall become modelled rock folds.
  - The lake's earth faces: smoother, in the installed banks' colour. The
    disc's small green flecks are gone, and its near-black furrows read
    lighter.
  - The rock at the waterfall and the shelves: modelled plates and folds
    where the disc has fine cracks, as with areas C and D's walls
    (decisions/0054, 0056).
  - **The ridge G1POLYSURF#049** across the first hilltop square reads as
    a light grey slab with a straight edge, where the disc's is a dark,
    cracked ridge. In the summit view its south end is 2.2 times as
    bright as the disc's (23.9, 35.2, 33.9 against 10.9, 16.5, 14.4),
    and its north end 1.2 to 1.3 times.

**The ridge's cause: the texture's placement.**
- Not the light:
  - its vertices lie on the original's 4 triangles (ChatGPT's
    light_distances: 0);
  - its normals are on average within 2° of those faces';
  - the disc's own export as its replacement draws as the disc does
    (9.9, 15.2, 13.1 at its south end).
- Not the square: with every new piece but G1PPLANE514#0, the slab is
  still there.
- Per face of the original, the new texture's mean under it is, in luma:
  - 1.45 times the disc's on one face;
  - 0.73 on another;
  - 0.91 and 1.00 on the other two.

  The whole piece averages the same, so the colour checker passes it.

The same measure for all 42 (scratch m50 facetex_all.py, not one of the
checkers) finds 18 pieces with more than 10 % of their area outside 0.80
to 1.25 of the disc's colour there. All are rock walls but one strip
(G1POLYSURFACE96). The new rock textures have larger light and dark
patches than the disc's tiled 128-pixel one. In the seven views that
reads as the walls' new look. Only the ridge stands out, where it
crosses the walked floor.

Not yet: the owner's look, and the install.
