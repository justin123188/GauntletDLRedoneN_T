"""Compare a replacement's colour with its original's face by face: the
texture's mean under each of the original's triangles (decisions/0059).

    python check_faces.py ORIG.glb NEW.glb [--tolerance 0.10] [--min-area 1.0]
    python check_faces.py ORIG_DIR NEW_DIR [LABEL ...] [...]
                          (each NEW_DIR/LABEL.glb, or every NEW_DIR/*.glb,
                           with an ORIG_DIR file of its name)

Blender's own Python (numpy) runs it, as check_colour.py, whose readers it
uses (keep the two side by side).

check_colour.py takes a piece's mean colour in all, so a light patch on one
face and a dark one on another average out and pass. A replaced piece of
scenery keeps the original's light (decisions/0035, 0037), so where the
texture lays a lighter patch the game draws a lighter patch. This checker
takes each of the original's triangles of MIN_AREA square units or more (a
"face"), and compares:
- the original's texture under it;
- the replacement's under its own triangles nearest that face (each new
  triangle goes to the original triangle nearest its centre, so modelled
  relief counts with the face it stands on).

Each mean is the base colour texture times its factor, sampled at random
points weighted by area, the UVs repeating, at full size. Cut-out and
see-through materials weigh by alpha, as check_colour.py does.

It prints each face's area, the two means (texels 0..255) and new /
original per channel. It marks a face whose channel is off by more than the
tolerance, and gives the share of the area marked. It ends with "all
within" when no face of any piece is marked. A file checked against itself
gives 1.00 throughout.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_colour as cc  # noqa: E402

SAMPLES = 4000


def triangles(path):
    """Every triangle: its corners (world), its UVs, and its material's
    texture, alpha, factor and alpha mode."""
    js, bin_ = cc.load(path)
    tri, uv, mats = [], [], []
    for pos, tc, idx, mat in cc.primitives(js, bin_):
        t = idx.reshape(-1, 3)
        tri.append(pos[t])
        uv.append(tc[t])
        mats.append((cc.texture(path, js, bin_, mat), len(t)))
    owner = np.concatenate([np.full(n, k) for k, (_, n) in enumerate(mats)]) if mats else np.zeros(0, int)
    return np.concatenate(tri), np.concatenate(uv), [m for m, _ in mats], owner


def closest(p, a, b, c):
    """Distances from points p (n, 3) to the triangle abc (Ericson's
    closest point on a triangle)."""
    ab, ac, ap = b - a, c - a, p - a
    d1, d2 = ap @ ab, ap @ ac
    bp = p - b
    d3, d4 = bp @ ab, bp @ ac
    cp = p - c
    d5, d6 = cp @ ab, cp @ ac
    va, vb, vc = d3 * d6 - d5 * d4, d5 * d2 - d1 * d6, d1 * d4 - d3 * d2
    den = va + vb + vc
    den = np.where(np.abs(den) < 1e-12, 1e-12, den)
    q = a + ab * (vb / den)[:, None] + ac * (vc / den)[:, None]

    def safe(x):
        return np.where(x == 0, 1e-12, x)

    m = (vc <= 0) & (d1 >= 0) & (d3 <= 0)
    q[m] = (a + ab * (d1 / safe(d1 - d3))[:, None])[m]
    m = (vb <= 0) & (d2 >= 0) & (d6 <= 0)
    q[m] = (a + ac * (d2 / safe(d2 - d6))[:, None])[m]
    m = (va <= 0) & (d4 - d3 >= 0) & (d5 - d6 >= 0)
    q[m] = (b + (c - b) * ((d4 - d3) / safe((d4 - d3) + (d5 - d6)))[:, None])[m]
    q[(d1 <= 0) & (d2 <= 0)] = a
    q[(d3 >= 0) & (d4 <= d3)] = b
    q[(d6 >= 0) & (d5 <= d6)] = c
    return np.linalg.norm(p - q, axis=1)


def area(tri):
    return 0.5 * np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1)


def mean(tri, uv, mats, owner, rng):
    """The texture's mean colour over these triangles, and the area."""
    a = area(tri)
    if a.sum() <= 0:
        return None, 0.0
    t = rng.choice(len(tri), size=SAMPLES, p=a / a.sum())
    r = rng.random((SAMPLES, 2))
    flip = r.sum(1) > 1
    r[flip] = 1 - r[flip]
    at = uv[t, 0] * (1 - r[:, :1] - r[:, 1:]) + uv[t, 1] * r[:, :1] + uv[t, 2] * r[:, 1:]
    col, wt = np.zeros((SAMPLES, 3)), np.ones(SAMPLES)
    for k in np.unique(owner[t]):
        s = owner[t] == k
        img, alpha, fac, _, mode, cutoff = mats[k]
        if img is None:
            col[s] = fac * 255
            continue
        h, w = img.shape[:2]
        x = np.floor(np.mod(at[s, 0], 1.0) * w).astype(int) % w
        y = np.floor(np.mod(at[s, 1], 1.0) * h).astype(int) % h
        col[s] = img[y, x] * fac
        if mode in ("MASK", "BLEND") and alpha is not None:
            al = alpha[y, x]
            wt[s] = np.where(al >= 255 * cutoff, 1.0, 0.0) if mode == "MASK" else al / 255.0
    if wt.sum() <= 0:
        return None, float(a.sum())
    return (col * wt[:, None]).sum(0) / wt.sum(), float(a.sum())


def show(orig, new, tolerance, min_area):
    ot, ouv, omats, oown = triangles(orig)
    nt, nuv, nmats, nown = triangles(new)
    centre = nt.mean(1)
    best, near = np.full(len(nt), np.inf), np.zeros(len(nt), int)
    for k in range(len(ot)):
        d = closest(centre, ot[k, 0], ot[k, 1], ot[k, 2])
        better = d < best
        best[better], near[better] = d[better], k
    print("%s" % os.path.basename(new))
    print("  face   area   original        new             new / original")
    total = marked = 0.0
    faces = bad = 0
    oarea = area(ot)
    for k in np.nonzero(oarea >= min_area)[0]:
        mo, ao = mean(ot[k:k + 1], ouv[k:k + 1], omats, oown[k:k + 1], np.random.default_rng((1, int(k))))
        sel = near == k
        if mo is None or not sel.any():
            print("  %4d %6.1f   %s" % (k, oarea[k], "nothing of the new piece on it" if mo is not None else "nothing shows"))
            faces += 1
            bad += 1
            total += oarea[k]
            marked += oarea[k]
            continue
        mn, _ = mean(nt[sel], nuv[sel], nmats, nown[sel], np.random.default_rng((1, int(k))))
        if mn is None:
            mn = np.zeros(3)
        ratio = mn / np.maximum(mo, 1e-9)
        off = bool((np.abs(ratio - 1) > tolerance).any())
        faces += 1
        total += oarea[k]
        if off:
            bad += 1
            marked += oarea[k]
        print("  %4d %6.1f   %3.0f %3.0f %3.0f     %3.0f %3.0f %3.0f     %.2f %.2f %.2f %s" % (
            k, oarea[k], mo[0], mo[1], mo[2], mn[0], mn[1], mn[2], ratio[0], ratio[1], ratio[2],
            "OFF" if off else "within"))
    share = 100 * marked / total if total else 0.0
    unit = "square unit" if min_area == 1 else "square units"
    print("  %d faces of %g %s or more; off: %d (%.1f square units, %.0f %% of their area)" % (
        faces, min_area, unit, bad, marked, share))
    return bad == 0


def main(argv):
    argv = argv[argv.index("--") + 1:] if "--" in argv else argv[1:]
    tolerance, min_area, paths = 0.10, 1.0, []
    i = 0
    while i < len(argv):
        if argv[i] == "--tolerance":
            tolerance = float(argv[i + 1])
            i += 2
        elif argv[i] == "--min-area":
            min_area = float(argv[i + 1])
            i += 2
        else:
            paths.append(argv[i])
            i += 1
    if len(paths) < 2:
        print(__doc__)
        return 2
    orig, new, labels = paths[0], paths[1], paths[2:]
    if os.path.isdir(new):
        names = [l + ".glb" for l in labels] if labels else sorted(f for f in os.listdir(new) if f.endswith(".glb"))
        pairs = [(os.path.join(orig, f), os.path.join(new, f)) for f in names if os.path.isfile(os.path.join(orig, f))]
        missing = [f for f in names if not os.path.isfile(os.path.join(orig, f)) or not os.path.isfile(os.path.join(new, f))]
        if labels and missing:
            print("not found: %s" % ", ".join(missing))
            return 2
    else:
        pairs = [(orig, new)]
    ok = all([show(o, n, tolerance, min_area) for o, n in pairs])
    print("all within" if ok else "not all within")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
