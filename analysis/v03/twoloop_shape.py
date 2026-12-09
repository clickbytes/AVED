"""Does the two-loop running of the portal (C-0016) move the CMB observables? Exploratory (EXPLORATION.md).
For the same m_rho the valley factor f = (lam_H - delta)/lam_H * lam_sigma/lam_sigma(m_rho) is built with the one-loop and with the one-plus-two-loop
betas of analysis/v02/beta2.py (each with its own delta0**) and fed to the inflation model of efolds.py (prescription I and II, xi = 0.1, smooth quartic)."""
import math
import sys
import warnings

import numpy as np
from scipy.interpolate import CubicSpline

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v02")
sys.path.insert(0, "analysis/v03")
import fastrun as fr  # noqa: E402
import twoloop as tl  # noqa: E402
import efolds as ef  # noqa: E402

warnings.filterwarnings("ignore")
G = fr.extended_grid(300 * fr.MBAR)
fast = fr.Fast(tl.CENTRAL, mus=G)


def shape(m, mode, ls0=2e-10):
    d, _, _, _, _ = tl.v2(fast, m, mode, ls0)
    st = fast.profiles(m, d)[:, :, 0]
    mus = fast.mus; on = mus > m; i0 = int(np.argmax(on)); f_ = tl._betas(mode); lnmu = np.log(mus)
    lhs, ls = -math.sqrt(d * ls0), ls0
    f = np.ones(len(mus)); f[i0] = (1 - d / st[i0, 4])
    for i in range(i0, len(mus) - 1):
        a, b = st[i], st[i + 1]; h = (lnmu[i + 1] - lnmu[i]) / tl.SUB
        for k in range(tl.SUB):
            s0, s1, s2 = (a + (b - a) * (k + c) / tl.SUB for c in (0.0, 0.5, 1.0))
            k1 = f_(*s0[:5], lhs, ls)
            k2 = f_(*s1[:5], lhs + h / 2 * k1[0], ls + h / 2 * k1[1])
            k3 = f_(*s1[:5], lhs + h / 2 * k2[0], ls + h / 2 * k2[1])
            k4 = f_(*s2[:5], lhs + h * k3[0], ls + h * k3[1])
            lhs += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); ls += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        f[i + 1] = (1 - lhs ** 2 / ls / st[i + 1, 4]) * ls / ls0
    return d, f


def model(f, presc, xi=0.1):
    cs = CubicSpline(np.log(G), f)
    lo, hi = np.log(G[0]), np.log(G[-1])
    return ef.model_smash(xi, lambda mu: cs(np.clip(np.log(mu), lo, hi)), presc)


L = []
for m in (2.0e6, 2.7e6):
    for presc in ("I", "II"):
        row = []
        for mode in ("ode-engine", "1-loop", "2-loop"):
            d, f = shape(m, mode); q = model(f, presc); row.append((d, q["n_s"], q["r"], q["lam0"]))
        (d0, n0, r0, l0), (d1, n1, r1, l1), (d2, n2, r2, l2) = row
        L.append(f"m_rho {m:.1e} prescription {presc:2}: delta0** {d0:.4f} / {d1:.4f} / {d2:.4f} (engine / 1-loop / 2-loop); n_s {n0:.4f} / {n1:.4f} / {n2:.4f}; r {r0:.4f} / {r1:.4f} / {r2:.4f}; "
                 f"2-loop minus 1-loop: dn_s {n2 - n1:+.5f} dr {r2 - r1:+.5f}; lam0 ratio {l2 / l1:.4f}")
print("\n".join(L)); open("analysis/v03/twoloop_shape_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
