"""What the family mu = phi / Omega^alpha allows in the plane (n_s, r), with the running of n_s and the tilt s of the quartic at the pivot.
Dense grid: alpha 0 to 1 in steps of 0.1, xi from 0.03 to 1 (11 values). Setup and caveats of alpha_scan.py. Exploratory."""
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402

if __name__ == "__main__":
    alphas = np.round(np.arange(0, 1.01, 0.1), 2)
    xis = np.round(np.geomspace(0.03, 1.0, 11), 4)
    with ProcessPoolExecutor(max_workers=12) as ex:
        res = [(a, x, q) for a, x, q in ex.map(al.point, [(float(a), float(x)) for a in alphas for x in xis]) if q]
    L = ["alpha  xi      n_s     r       dn_s/dlnk  s       N"]
    for a, x, q in res:
        L.append(f"{a:4.1f}  {x:6.4f}  {q['n_s']:.4f}  {q['r']:.4f}  {q['run']:+.5f}  {q['s']:+.4f}  {q['N']:.1f}")
    A = np.array([(a, x, q["n_s"], q["r"], q["run"], q["s"]) for a, x, q in res])
    L.append("")
    L.append("envelope: for n_s in a band, the r and the running that the family reaches (xi <= 1)")
    L.append("n_s band          points  r min   r max   run min    run max    alpha range   s range")
    for lo, hi in ((0.9640, 0.9665), (0.9665, 0.9700), (0.9700, 0.9725), (0.9725, 0.9760), (0.9760, 0.9800), (0.9800, 0.9870)):
        B = A[(A[:, 2] >= lo) & (A[:, 2] < hi)]
        if len(B):
            L.append(f"{lo:.4f}-{hi:.4f}   {len(B):4d}   {B[:, 3].min():.4f}  {B[:, 3].max():.4f}  {B[:, 4].min():+.5f}  {B[:, 4].max():+.5f}  {B[:, 0].min():.1f}-{B[:, 0].max():.1f}       {B[:, 5].min():+.3f} to {B[:, 5].max():+.3f}")
    L.append("")
    L.append("is n_s - n_s(alpha=1, same xi) a function of s alone?  slope of the shift against s, per xi")
    for x in xis[::2]:
        B = A[A[:, 1] == x]
        base = B[B[:, 0] == 1.0][0]
        d = B[:, 2] - base[2]
        ok = B[:, 5] > 1e-3
        L.append(f"xi {x:6.4f}: shift/s = " + " ".join(f"{v:.3f}" for v in d[ok] / B[ok, 5]) + f"   (s from {B[ok, 5].min():.3f} to {B[ok, 5].max():.3f})")
    print("\n".join(L))
    open("analysis/explore/alpha_band_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
