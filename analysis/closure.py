"""The m_rho fixed point of V2 (F1 of I-0001), batched: every (prescription, xi, f_A) advances together.

Each step makes one call of fastrun.v2 and one of fastrun.Fast.profiles for all unconverged points (columns are
independent, so each point gets exactly the numbers it would get alone; tests/test_fastrun.py::test_golden). Chunks
of points can go to separate processes (`workers`), which changes nothing but the wall time.
"""
from __future__ import annotations

import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "gate"))
warnings.filterwarnings("ignore")
import fastrun as fr  # noqa: E402
import inflation_xi as inf  # noqa: E402

ROW_A = (172.60, 125.20, 0.1180, 80.3692)


def _lamfun(lH, de, lsr, on, c, mus=None):
    """Valley factor lam(mu)/lam(m_rho) as a function of mu; frozen outside the grid (the default grid ends at 30
    reduced Planck masses, which prescription I reaches: Q-0009; pass a longer grid to avoid it)."""
    mus = fr.MUS if mus is None else mus
    f = np.where(on[:, c], (1 - de[:, c] / lH[:, c]) * lsr[:, c], 1.0)
    return lambda mu: np.interp(np.log(np.clip(mu, mus[0], mus[-1])), np.log(mus), f)


def fixed_points(combos, inputs=ROW_A, m_start=1e6, tol=1e-3, max_steps=30, N=55, A_s=None, mus=None):
    """combos: list of (prescription, xi, f_A). Returns one dict per combo: m_rho, converged, path of
    [m_rho, delta0**, lam_sigma, n_s, r] per step (the state at the start of each step)."""
    fast = fr.Fast(inputs, mus=mus)
    n = len(combos)
    m = np.full(n, float(m_start))
    paths = [[] for _ in range(n)]
    active = list(range(n))
    done = [False] * n
    saved = inf.A_S
    if A_s is not None:
        inf.A_S = A_s
    try:
        for _ in range(max_steps):
            if not active:
                break
            ma = m[active]
            d = fr.v2(fast, ma)
            lH, de, lsr, on = fr.valley(fast.profiles(ma, d), ma, d, fast.mus)
            still = []
            for c, i in enumerate(active):
                presc, xi, fA = combos[i]
                q = inf.model(xi, _lamfun(lH, de, lsr, on, c, fast.mus), presc)[N]
                new = math.sqrt(2 * q["lam0"]) * fA
                paths[i].append([float(m[i]), float(d[c]), q["lam0"], q["n_s"], q["r"]])
                step = abs(math.log(new / m[i]))
                m[i] = new
                if step < tol:
                    done[i] = True
                else:
                    still.append(i)
            active = still
    finally:
        inf.A_S = saved
    return [dict(combo=list(combos[i]), m_rho=float(m[i]), converged=done[i], path=paths[i]) for i in range(n)]


def _chunk(args):
    combos, kw = args
    return fixed_points(combos, **kw)


def fixed_points_parallel(combos, workers=6, **kw):
    """The same as fixed_points, with the combos split into `workers` chunks run in separate processes."""
    chunks = [combos[i::workers] for i in range(workers) if combos[i::workers]]
    with ProcessPoolExecutor(max_workers=len(chunks)) as ex:
        parts = list(ex.map(_chunk, [(c, kw) for c in chunks]))
    by = {tuple(r["combo"]): r for part in parts for r in part}
    return [by[tuple([p, xi, fA])] for p, xi, fA in combos]

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
