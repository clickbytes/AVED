"""EXPLORATORY: where do the pivot (N=55) and the end of inflation sit relative to the grid end 30 M_P (7.3e19 GeV)?"""
import sys, warnings, math
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "gate")); warnings.filterwarnings("ignore")
import fastrun as fr, closure as cl, inflation_xi as inf

if __name__ == "__main__":
    M = 2.435e18
    for inputs in ((172.57, 125.20, 0.1180, 80.3692), (171.99, 125.20, 0.1189, 80.3692), (172.57, 125.20, 0.1189, 80.3692)):
        f = fr.Fast(inputs)
        for p, xi in (("I", 0.1), ("I", 0.3), ("II", 0.3)):
            r = cl.fixed_points([(p, xi, 7e10)], inputs=inputs)[0]
            m, d = r["m_rho"], r["path"][-1][1]
            lH, de, lsr, on = fr.valley(f.profiles(m, d), m, d)
            q = inf.model(xi, cl._lamfun(lH, de, lsr, on, 0), p)
            fac = (1 - de[:, 0] / lH[:, 0]) * lsr[:, 0]
            k = int(np.nanargmin(np.where(on[:, 0], fac, np.nan)))
            print(f"{inputs[0]} {inputs[2]} {p} xi {xi}: pivot phi {q[55]['phi']/M:5.1f} M_P, mu_pivot {(q[55]['phi'] if p=='I' else q[55]['mu'])/M:6.2f} M_P "
                  f"(grid end 30 M_P), n_s {q[55]['n_s']:.4f}; valley factor min {np.nanmin(np.where(on[:,0],fac,np.nan)):+.4f} at {fr.MUS[k]:.1e} GeV, at grid end {fac[-1]:+.4f}")
