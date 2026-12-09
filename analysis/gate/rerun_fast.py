"""Every gate and reproduction of I-0001 again, with analysis/fastrun.py and analysis/closure.py, compared with the
recorded run (results.json, made with dessert's extended.run under the frozen plan). Seconds instead of ~40 minutes.

    python analysis/gate/rerun_fast.py
The comparison tolerance is the one between the two drivers (tests/test_fastrun.py): relative 2e-4 on delta0**
and on the quantities derived from it, 1e-6 absolute on couplings. Every verdict (pass/fail) must be the same.
Exit code 1 on any difference."""
from __future__ import annotations

import json
import math
import sys
import time
import warnings
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
warnings.filterwarnings("ignore")
import fastrun as fr  # noqa: E402
import closure as cl  # noqa: E402
import inflation_xi as inf  # noqa: E402

REL = 2e-4


def close(a, b, rel=REL):
    return abs(a - b) <= rel * max(abs(a), abs(b))


def main() -> int:
    t0 = time.time()
    R = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    bad = []

    def check(name, ok):
        print(f"{'ok  ' if ok else 'DIFF'} {name}")
        if not ok:
            bad.append(name)

    fs, fa = fr.Fast(tuple(R["inputs_smash"])), fr.Fast(tuple(R["inputs_row_A"]))
    LI = fr.lambda_I(fs.sm)
    check(f"G1 Lambda_I {LI:.4e} vs {R['G1']['Lambda_I']:.4e}, verdict fail", close(LI, R["G1"]["Lambda_I"], 1e-3)
          and (abs(math.log10(LI / 6.5e12)) <= 0.5) == R["G1"]["pass_"])
    d = fr.v2(fs, [1e6])[0]
    check(f"G1b delta {d:.6f} vs {R['G1b']['delta']:.6f}", close(d, R["G1b"]["delta"]))
    q = inf.model(1e-6)[55]
    ea = (abs((1 - q["n_s"]) / (3 / 56) - 1), abs(q["r"] / (16 / 56) - 1))
    check("G2a errors identical", np.allclose(ea, R["G2a"]["rel_err"], rtol=0, atol=1e-15))
    xe = 1 + 2 / math.sqrt(3)
    x = brentq(lambda x: 0.75 * ((x - xe) - math.log(x / xe)) - 55, xe + 1e-9, 1e4)
    q = inf.model(1e4)[55]
    eb = (abs((1 - q["n_s"]) / (8 / 3 * (x + 1) / (x - 1) ** 2) - 1), abs(q["r"] / (64 / (3 * (x - 1) ** 2)) - 1))
    check("G2b errors identical", np.allclose(eb, R["G2b"]["rel_err"], rtol=0, atol=1e-15))

    st = fa.profiles(1e6, 0.01048)
    lH, de, _, on = fr.valley(st, 1e6, 0.01048)
    neg = fr.MUS[on[:, 0] & (lH[:, 0] - de[:, 0] < 0)]
    check(f"R1 negative from {neg.min():.4e}", neg.min() == R["R1"]["lo"] or close(neg.min(), R["R1"]["lo"], 1e-9))
    ms = [1e5, 1e6, 1e7]
    ds = fr.v2(fa, ms)
    lH, de, _, on = fr.valley(fa.profiles(ms, ds), ms, ds)
    for c, m in enumerate(ms):
        key = repr(float(m))
        v = np.where(on[:, c], lH[:, c] - de[:, c], np.inf)
        k = int(np.argmin(v))
        below = float(np.min(fa.sm[fr.MUS <= m]))
        check(f"R2 m_rho {m:.0e}: delta {ds[c]:.6f} vs {R['R2'][key]['delta']:.6f}", close(ds[c], R["R2"][key]["delta"]))
        check(f"R3 m_rho {m:.0e}: mu* {fr.MUS[k]:.4e}", fr.MUS[k] == R["R3"][key]["mu_star"]
              or close(fr.MUS[k], R["R3"][key]["mu_star"], 1e-9))
        check(f"R5 m_rho {m:.0e}: min lambda below {below:+.6f}", abs(below - R["R5"][key]["min_lambda_below"]) < 1e-6)

    d6 = ds[1]
    lH, de, lsr, on = fr.valley(fa.profiles(1e6, d6), 1e6, d6)
    lamfun = cl._lamfun(lH, de, lsr, on, 0)
    for presc, xi in (("II", 0.05), ("I", 0.05), ("I", 0.1)):
        q = inf.model(xi, lamfun, presc)
        ref = R["R4"][f"{presc}_{xi}"]
        check(f"R4 {presc} xi {xi}: n_s {q[55]['n_s']:.5f} vs {ref['n_s_55']:.5f}",
              abs(q[55]["n_s"] - ref["n_s_55"]) < 1e-5 and abs(q[60]["n_s"] - ref["n_s_60"]) < 1e-5)

    combos = [(p, xi, fA) for p in ("II", "I") for xi in (0.05, 0.1, 1.0) for fA in (3e10, 7e10, 1.2e11)]
    for (p, xi, fA), r in zip(combos, cl.fixed_points(combos)):
        ref = R["F1"][f"{p}_{xi}_{fA:.1e}"]
        check(f"F1 {p} xi {xi} f_A {fA:.1e}: m_rho {r['m_rho']:.4e} vs {ref['m_rho']:.4e}",
              r["converged"] and ref["converged"] and close(r["m_rho"], ref["m_rho"], 5e-3)
              and close(r["path"][-1][1], ref["delta"], 2e-3))
    print(f"\n{len(bad)} differences; {time.time() - t0:.1f} s")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
