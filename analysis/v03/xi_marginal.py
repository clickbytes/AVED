"""C-0026 with the inputs marginalised: 400 Gaussian draws of (M_t, M_h, alpha_s) per xi, prescription I, V2 saturated, f_A 7e10, corrected setup.
Exploratory (EXPLORATION.md)."""
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from functools import partial

import numpy as np

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import collapse as cp  # noqa: E402

warnings.filterwarnings("ignore")
ACT = {"Planck": (0.9649, 0.0042), "ACT+Planck": (0.9709, 0.0038), "ACT+lens+DESI DR2": (0.9752, 0.0030)}

if __name__ == "__main__":
    rng = np.random.default_rng(20261211)
    draws = cp.C + cp.SG * rng.standard_normal((400, 3))
    L = ["xi     n_s mean+-sd        r 16/50/84 %              P(r>0.032) P(r>0.036) | sigma from n_s: " + ", ".join(ACT)]
    for xi in (0.03, 0.05, 0.07, 0.1, 0.2, 0.3):
        with ProcessPoolExecutor(max_workers=12) as ex:
            A = np.array(list(ex.map(partial(cp._one, xi=xi), draws, chunksize=4)))
        r, n = A[:, 7], A[:, 6]
        sg = ", ".join(f"{(n.mean() - m) / s:+.1f}" for m, s in ACT.values())
        L.append(f"{xi:5.2f}  {n.mean():.4f}+-{n.std():.4f}  {np.percentile(r, 16):.4f} {np.percentile(r, 50):.4f} {np.percentile(r, 84):.4f}   {(r > 0.032).mean():.2f}       {(r > 0.036).mean():.2f}      | {sg}")
        print(L[-1], flush=True)
    open("analysis/v03/xi_marginal_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
