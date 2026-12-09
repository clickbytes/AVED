"""The corrected setup (plateau end of inflation, smooth quartic, N from SMASH's expression): the portal family s,
the inputs, and f_A. Exploratory: written after the first results were seen (analysis/v03/EXPLORATION.md)."""
import sys
import warnings

import numpy as np

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import fastrun as fr  # noqa: E402
import efolds as ef  # noqa: E402

warnings.filterwarnings("ignore")
G = fr.extended_grid(300 * fr.MBAR)
C = (172.60, 125.13, 0.1180, 80.3625)
L = []


def P(s=""):
    print(s)
    L.append(s)


fast = fr.Fast(C, mus=G)
P("A. portal family at the central inputs, xi = 0.1 (s = delta / delta0**; s = 1 is V2)")
for presc in ("II", "I"):
    for s in (1.0, 1.1, 1.2, 1.3, 1.4, 1.5):
        q = ef.fixed_point(fast, presc, 0.1, s=s, smooth=True)
        P(f"  {presc:2} s {s:.1f}: n_s {q['n_s']:.4f} r {q['r']:.4f} m_rho {q['m_rho']:.2e} N {q['N']:.2f} end {q['phi_end']:.2f}M")
P("\nB. inputs, prescription I and II, xi = 0.1, s = 1: central difference over +-1 sigma (M_t 0.27, M_h 0.11, alpha_s 0.0009) and over +-2 sigma")
rows = {}
for name, i, sg in (("M_t", 0, 0.27), ("M_h", 1, 0.11), ("alpha_s", 2, 0.0009)):
    for k in (-2, -1, 0, 1, 2):
        inp = list(C); inp[i] += k * sg
        q = ef.fixed_point(fr.Fast(tuple(inp), mus=G), "I", 0.1, smooth=True)
        qq = ef.fixed_point(fr.Fast(tuple(inp), mus=G), "II", 0.1, smooth=True)
        rows[(name, k)] = (q, qq)
        P(f"  {name:8} {k:+d} sigma ({inp[i]:.4f}): I n_s {q['n_s']:.4f} r {q['r']:.4f} m_rho {q['m_rho']:.2e} | II n_s {qq['n_s']:.4f} r {qq['r']:.4f}")
tot_r = tot_n = 0.0
P("  linear 1-sigma effect (half of the +-1 sigma difference):")
for name in ("M_t", "M_h", "alpha_s"):
    a, b = rows[(name, 1)][0], rows[(name, -1)][0]
    dr, dn = (a["r"] - b["r"]) / 2, (a["n_s"] - b["n_s"]) / 2
    tot_r += dr ** 2; tot_n += dn ** 2
    P(f"    {name:8} dr {dr:+.4f}  dn_s {dn:+.4f}")
P(f"    quadrature sum: sigma_r {tot_r ** 0.5:.4f}  sigma_ns {tot_n ** 0.5:.4f}")
P("\nC. f_A at V2 saturation, xi = 0.1: n_s, r, m_rho")
for fa in (3e10, 7e10, 1.2e11):
    for presc in ("II", "I"):
        q = ef.fixed_point(fast, presc, 0.1, fa=fa, smooth=True)
        P(f"  f_A {fa:.1e} {presc:2}: n_s {q['n_s']:.4f} r {q['r']:.4f} m_rho {q['m_rho']:.2e}")
open("analysis/v03/corrected_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
