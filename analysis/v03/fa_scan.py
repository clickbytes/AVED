"""(n_s, r) against f_A at V2 saturation (s = 1), smooth quartic, N from SMASH's expression (analysis/v03/efolds.py)."""
import sys
import warnings

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import fastrun as fr  # noqa: E402
import efolds as ef  # noqa: E402

warnings.filterwarnings("ignore")
fast = fr.Fast((172.60, 125.13, 0.1180, 80.3625), mus=fr.extended_grid(300 * fr.MBAR))
FAS = (3e10, 5e10, 7e10, 1e11, 1.2e11)
lines = ["f_A [GeV]   m_A [ueV] (5.7 ueV x 1e12/f_A, standard relation, not sourced here)",
         "presc  xi   " + "".join(f"{fa:>26.1e}" for fa in FAS), "              (n_s r m_rho)"]
for presc in ("II", "I"):
    for xi in (0.05, 0.1, 0.3, 1.0):
        cells = []
        for fa in FAS:
            q = ef.fixed_point(fast, presc, xi, fa=fa, smooth=True)
            cells.append(f"{q['n_s']:.4f} {q['r']:.4f} {q['m_rho']:.1e}" if q else "-")
        lines.append(f"{presc:5} {xi:4.2f}  " + "".join(f"{c:>26}" for c in cells))
lines.append("m_A:          " + "".join(f"{5.7e12 / fa:>26.0f}" for fa in FAS))
print("\n".join(lines))
open("analysis/v03/fa_scan_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
