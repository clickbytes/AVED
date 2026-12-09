"""(n_s, r) of prescription I at V2 saturation against the three inputs, xi = 0.1, f_A = 7e10, smooth quartic, N from SMASH."""
import sys
import warnings

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import fastrun as fr  # noqa: E402
import efolds as ef  # noqa: E402

warnings.filterwarnings("ignore")
C = (172.60, 125.13, 0.1180, 80.3625)
G = fr.extended_grid(300 * fr.MBAR)
out = []


def run(inp, presc="I", xi=0.1):
    q = ef.fixed_point(fr.Fast(inp, mus=G), presc, xi, smooth=True)
    return q


rows = []
for name, i, steps in (("M_t", 0, (-0.54, -0.27, 0.0, 0.27, 0.54)), ("M_h", 1, (-0.22, -0.11, 0.0, 0.11, 0.22)), ("alpha_s", 2, (-0.0018, -0.0009, 0.0, 0.0009, 0.0018))):
    for d in steps:
        inp = list(C); inp[i] += d
        qI, qII = run(tuple(inp)), run(tuple(inp), "II")
        rows.append(f"{name:8} {inp[i]:9.4f}  I: n_s {qI['n_s']:.4f} r {qI['r']:.4f} m_rho {qI['m_rho']:.2e}   II: n_s {qII['n_s']:.4f} r {qII['r']:.4f}")
print("\n".join(rows))
open("analysis/v03/input_scan_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(rows) + "\n")

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
