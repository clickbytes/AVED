"""Does r (prescription I, V2 saturated) depend on the inputs only through the touching scale mu*? Exploratory (EXPLORATION.md).
40 Gaussian draws of (M_t, M_h, alpha_s) as in analysis/v02/robustness.py, xi = 0.1, f_A = 7e10, corrected setup."""
import sys
import warnings

import numpy as np

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import fastrun as fr  # noqa: E402
import efolds as ef  # noqa: E402

warnings.filterwarnings("ignore")
G = fr.extended_grid(300 * fr.MBAR)
C = np.array([172.60, 125.13, 0.1180])
SG = np.array([0.27, 0.11, 0.0009])

def _one(d, xi=0.1):
    f = fr.Fast(tuple(d) + (80.3625,), mus=G)
    q = ef.fixed_point(f, "I", xi, smooth=True)
    m = q["m_rho"]; d0 = float(fr.v2(f, [m])[0])
    _, mu = fr.valley_min(f, [m], [d0])
    return (d[0], d[1], d[2], np.log10(float(mu[0])), d0, m, q["n_s"], q["r"])


def run(n=40, seed=20261211, workers=1):
    rng = np.random.default_rng(seed)
    draws = C + SG * rng.standard_normal((n, 3))
    if workers > 1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=workers) as ex:
            return np.array(list(ex.map(_one, draws, chunksize=4)))
    return np.array([_one(d) for d in draws])


def residuals(A):
    out = {}
    for name, x in (("log10 mu*", A[:, 3]), ("delta0**", A[:, 4]), ("log10 m_rho", np.log10(A[:, 5]))):
        for y, yn in ((A[:, 7], "r"), (A[:, 6], "n_s")):
            c = np.polyfit(x, y, 1)
            out[(yn, name)] = (c[0], (y - np.polyval(c, x)).std(), y.std())
    return out


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    A = run(n, workers=int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    np.savetxt("analysis/v03/collapse_data.txt", A, header="M_t M_h alpha_s log10_mu* delta0** m_rho n_s r", fmt="%.6g")
    L = [f"{yn:4} vs {name:12}: slope {s:+.5f}  rms residual {e:.5f}  (spread of {yn}: {sd:.5f})" for (yn, name), (s, e, sd) in residuals(A).items()]
    X = np.column_stack([np.ones(len(A)), A[:, 0] - C[0], A[:, 1] - C[1], A[:, 2] - C[2]])
    for y, yn in ((A[:, 7], "r"), (A[:, 6], "n_s")):
        c, *_ = np.linalg.lstsq(X, y, rcond=None); L.append(f"{yn:4} linear in the three inputs: rms residual {(y - X @ c).std():.5f}")
    print("\n".join(L)); open("analysis/v03/collapse_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
