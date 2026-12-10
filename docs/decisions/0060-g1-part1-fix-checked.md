# 0060: G1's part 1 fix round (the hilltop walls), checked

The fix round of decisions/0059 came back: ChatGPT's files are dated
2026-12-03, and the owner passed it on 2026-12-09. The art folder's
G1_Buildings_Plants (G1_BP_Part1_Fix_Handoff.md) has:
- **Three pieces rebuilt:** G1POLYSURF#047 (the step wall at the second
  square), G1POLYSURF#049 (the ridge across the first) and
  G1LOFTEDSU#130 (the small rock face on the hilltop, behind the lift).
- **A new texture,** textures/ridge.png (1024 px, opaque RGB).
- **materials.tsv** with a new line, `G1GROUND_ridge stone`.

Checked here (2026-12-09, the owner's PC; scratch m52):
- **The files against the first delivery:** the other 39 pieces and the
  seven textures (rock_hill.png among them) are byte-identical, and the
  moss strip #080 is unchanged. The art folder's three checkers are the
  repository's.
- **The texture:** ridge.png redraws the disc's ROCK_WALL_02 (128 px) at
  1024 px (source/part1_ridge.py). It:
  - samples the disc's tile with small warps;
  - multiplies in the grain of rock_hill.png;
  - darkens the plate joints, traced from the disc's cracks, and adds a
    light lip along them;
  - holds the broad colours to the disc's.

  Its mean is 53.1, 50.1, 32.6, the same as ROCK_WALL_02's, and its luma
  spread 58 % (57 %). #047 and #049 take the disc's own UVs; #130 has its
  own unwrap, fitted to the joints (part1_fix_130.py). Being drawn from a
  disc texture, it stays with the other art, out of the repository.
- **The relief** (ChatGPT's seams.json and joint_depth.json):
  - the joints are cut into the rock, at most 0.23 (#047), 0.24 (#049)
    and 0.29 (#130) behind the disc's surface, about 0.04 on average;
  - on #047 and #049 nothing stands out by more than 0.0000013;
  - the rims of all three are within 0.000002 of the originals'.

  Here, each piece's box is the original's to 0.00 on every side.
- **The colour checker:** all within, its output byte-identical to the
  hand-off's. Per piece, against the first delivery:
  - #047: 0.99, 0.98, 0.97 of the original's (1.01, 1.00, 1.00); the
    contrast at the camera 28 % against the original's 31 % (33 %);
  - #049: 0.98 (1.01 to 1.02); the contrast at the camera 9 % against 9 %
    (50 %);
  - #130: 0.94, 0.93, 0.91 (0.99); the contrast at the camera 23 %
    against 25 % (39 %). Close up it is 38 % against 50 %, marked low;
    the checker's verdict goes by the contrast at the camera.
- **check_faces.py:** all 14 faces within, its output identical to the
  hand-off's: #047 0.95 to 1.02, #049 0.97 to 1.02, #130 1.01 to 1.10.
- **The ground checker:** no holes. Standing in the way: #047 50 and #049
  32 samples, as their originals; #130 0.
- **The files:**
  - #047 21,116 triangles (the first delivery 1,663), #049 10,578 (834),
    #130 2,156 (530). The joints need the density: the longest edges are
    0.248, 0.231 and 0.452.
  - Part 1 then has 256,413 triangles, and G1's ground about 2.14 million.
  - No zero-area or repeated triangles, no extensions or animation.
- **In the game** (the installed build 5b8aaffd in the scratch copy; the
  installed G1 pack plus the first delivery's 42, the three rebuilt
  swapped in, ridge.png and the table's line added):
  - The views: the three hilltop squares (the summit view of decisions/
    0059 and the same moved to the other two), each from the debug
    camera and the player's view after a teleport; and ChatGPT's camera
    at #130 (eye 116.85, 83.1, -465; the player teleported to 110, 83,
    -467), with the installed pack, the first delivery and the fix.
  - All 95 pieces load with their light carried over, with no messages.
    One player's view at #130 came back as a 1-by-1 picture; taken
    again, it was whole.
  - **The simulation hashes** over the 600-update G1 walk, with the
    fix, equal the reference in the defaults and the baseline.
  - **The colour on screen**, the mean of each wall's pixels. For #047
    and #049 those are the pixels that change when their UVs move
    (decisions/0059's tests); for #130, where the first delivery and the
    fix differ.

    | Wall, view | Disc | First delivery | Fix |
    | --- | --- | --- | --- |
    | #049, summit camera | 10.9, 15.7, 13.1 | 17.5, 25.7, 23.1 | 11.1, 15.9, 13.4 |
    | #049, its third nearest the camera | 11.6, 16.7, 16.2 | 23.2, 33.5, 34.2 | 11.4, 16.4, 15.8 |
    | #049, summit player's view | 10.2, 14.9, 12.0 | 16.8, 27.0, 21.1 | 11.4, 16.7, 12.2 |
    | #047, second square camera | 11.8, 26.9, 19.8 | 13.6, 31.5, 22.8 | 11.7, 26.7, 19.7 |
    | #047, second square player's view | 15.1, 31.3, 23.0 | 9.6, 20.2, 14.4 | 14.7, 30.6, 22.5 |
    | #047, third square camera | 11.0, 25.8, 19.2 | 11.5, 27.7, 20.0 | 10.9, 25.7, 19.0 |
    | #130, ChatGPT's camera | 2.8, 7.8, 4.7 | 5.3, 13.6, 9.8 | 4.0, 9.8, 6.7 |
    | #130, player's view | 2.9, 8.3, 4.9 | 5.3, 14.3, 10.1 | 3.6, 9.2, 6.0 |

    #047 and #049 come within 2 % of the disc's in the camera views and
    within 12 % in the player's views (782 pixels of #049 there). #130,
    in deep shadow, is 1.1 to 1.4 times the disc's, against 1.7 to 2.1
    for the first delivery, as ChatGPT's note says.
  - **Frame times** at the summit (vsync off). The first two rounds: 9.07
    and 9.14 ms with the fix, against 9.05 and 9.02 ms with the
    installed pack. No difference shows.
    - In round 3 the fix ran 9.1 ms until frame 1500, then held at 16.67
      ms, exactly 60 a second, in a frozen scene. The installed pack ran
      9.21 ms and the first delivery 8.89 ms in that round.
    - In round 4 the fix held at 16.7 ms throughout, and the installed
      pack at 16.5 to 16.8 ms over frames 500 to 1,000 (9.66 ms in all).
    - So a cap from outside the game, which hit the installed pack too.
      I stopped the timing there.
  - **The load:** G1's model pack takes 3.65 to 3.69 s with the fix
    (rounds 1 to 3), against 3.20 to 3.27 s installed and 3.78 s for the
    first delivery (round 3). The first update comes at 8.15 to 8.37 s
    against 7.63 to 7.71 s (8.40 s for the first delivery). The fix costs
    no more than the first delivery.
- **The look** (the art folder's G1_BP_Part1_Fix_Checked.png: the
  summit, the second square's camera and player's view;
  G1_BP_Part1_Fix_130.png: #130. Each is the disc, the first delivery and
  the fix, left to right):
  - The ridge #049 reads as the disc's cracked ridge again, with finer
    detail. The light slab is gone.
  - The step wall #047 shows stone plates with dark joints and the moss
    along its top, as the disc's wall does. The light and dark patches
    are gone.
  - #130 shows plates and joints too. In its deep shadow it is a little
    lighter than the disc's.

The fix round does what decisions/0059 asked.

## Installed

2026-12-09 (the owner's "Install part 1"):
- **The backup:** the previous G1 pack (the start area and areas A to D,
  68 files, decisions/0056) is kept as model_pack-G1-areaD-backup\G1
  beside the game. It is identical to the pack it copies, file by file.
- **What went in:**
  - the review pack's 42 .glb, added to model_pack\G1;
  - textures/ridge.png;
  - the line `G1GROUND_ridge stone`, appended to the installed table,
    which stays (13 lines).
- **The pack now:** model_pack\G1 is byte-identical to the pack checked
  above: 95 .glb, 111 files, 96 MB. The model pack holds 1,144 .glb,
  1,484 files and 430 MB. The exe is unchanged (5b8aaffd).

Checked in the installed game (an isolated APPDATA) at the summit (the
debug camera and the player's view), the second square (both) and #130
(both):
- All 95 pieces load with their light carried over, with no messages.
- **On the three walls,** the installed game draws as the checked
  frames: in the summit view 5 of the ridge's 40,951 pixels differ by
  more than 8, and in the other views none. The walls' means are equal
  to 0.1.
- **#130 from ChatGPT's camera** differs from its checked frame only in
  the HUD's "LV 1" label (619 pixels, the owner's font; decisions/0047).
- **The other views** differ outside the walls too: the label, and
  560 to 14,147 pixels by more than 8 at the screen's left and bottom.
  Most likely these are the installed game's other replacements
  (decisions/0056), which the scratch copy lacks. That is not checked
  here.

Not yet: the owner's look in the game.
