"""Package B of I-0004: for which inputs does V2 have a solution with a jump inside the solver's bracket [0.011, 0.25]?
2000 Gaussian draws of (M_t, M_h, alpha_s) (172.60 +- 0.54, 125.13 +- 0.11, 0.1180 +- 0.0009), seed 20261213, at m_rho = 1e6 and 1e7 GeV."""
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, "analysis")
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
G = fr.extended_grid(300 * fr.MBAR)


def one(p):
    fast = fr.Fast(tuple(p) + (80.3625,), mus=G)
    out = []
    for m in (1e6, 1e7):
        try:
            out.append(float(fr.v2(fast, [m])[0]))
        except fr.V2NoRoot:
            out.append(float("nan"))
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(20261213)
    P = np.array([172.60, 125.13, 0.1180]) + np.array([0.54, 0.11, 0.0009]) * rng.standard_normal((2000, 3))
    with ProcessPoolExecutor(max_workers=12) as ex:
        D = np.array(list(ex.map(one, P, chunksize=8)))
    ref = np.isnan(D)
    z = (P - np.array([172.60, 125.13, 0.1180])) / np.array([0.54, 0.11, 0.0009])
    comb = -z[:, 0] + 0.38 * z[:, 2]                       # low top mass and high strong coupling make the Standard Model more stable
    L = [f"draws 2000; refused at m_rho 1e6: {ref[:, 0].sum()} ({ref[:, 0].mean():.2%}); at 1e7: {ref[:, 1].sum()} ({ref[:, 1].mean():.2%})",
         f"accepted jumps at 1e6: min {np.nanmin(D[:, 0]):.4f}, median {np.nanmedian(D[:, 0]):.4f}, max {np.nanmax(D[:, 0]):.4f}",
         f"accepted jumps at 1e7: min {np.nanmin(D[:, 1]):.4f}, median {np.nanmedian(D[:, 1]):.4f}, max {np.nanmax(D[:, 1]):.4f}",
         f"refused points (1e6): M_t from {P[ref[:, 0], 0].min():.2f} to {P[ref[:, 0], 0].max():.2f}, alpha_s from {P[ref[:, 0], 2].min():.4f} to {P[ref[:, 0], 2].max():.4f}" if ref[:, 0].any() else "no refusals",
         f"z(alpha_s)*0.38 - z(M_t): smallest among refused {comb[ref[:, 0]].min():+.2f}, largest among accepted {comb[~ref[:, 0]].max():+.2f}" if ref[:, 0].any() else ""]
    print("\n".join(L))
    open("analysis/v04/v2_domain_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
