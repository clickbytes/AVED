"""Fast driver of dessert's Standard Model running with one tree-level jump (AVED; amendment 1 of analysis/gate/PLAN.md).

`dessert.extended.run` integrates every grid point as its own trajectory from m_t: 361 trajectories of 2000 RK4 steps
per profile, and one (M_J, dlam) per call. With only a tree-level jump `dlam` at `M_J` the beta function is
`dessert.sm.beta` (three loops, autonomous in t = ln mu^2) on both sides of the jump, so:

- the Standard Model trajectory below every jump is shared, computed once per input point, stored at the grid;
- above the jump each column (one pair m_rho, delta) is integrated once through the grid points above its own m_rho;
  all columns go through one array, each on its own time nodes (left-padded with zero-length steps), so the cost
  is that of one trajectory regardless of how many pairs are asked for;
- RK4 with `sub` steps between consecutive nodes and a node exactly at m_rho.

Validated against `extended.run` in tests/test_fastrun.py. Nothing in related/dessert is changed; only `sm.beta`
and `matching.start` are called.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "related" / "dessert" / "src"))
from dessert import matching, sm  # noqa: E402

MBAR = 2.435e18
P16 = 16 * math.pi ** 2
MUS = np.logspace(math.log10(300), math.log10(30 * MBAR), 361)
TG = 2 * np.log(MUS)


def extended_grid(top: float) -> np.ndarray:
    """MUS continued with the same logarithmic step until it reaches `top` (GeV): the first 361 points are MUS itself,
    so everything computed on them is unchanged (tests/test_fastrun.py::test_extended_grid_keeps_the_first_points)."""
    step = math.log(MUS[-1] / MUS[0]) / (len(MUS) - 1)
    n = int(math.ceil(math.log(top / MUS[-1]) / step - 1e-12))
    return np.concatenate([MUS, MUS[-1] * np.exp(step * np.arange(1, n + 1))]) if n > 0 else MUS.copy()


try:
    import os as _os
    if _os.environ.get("AVED_NUMPY"):
        raise ImportError("AVED_NUMPY set: numpy reference path")
    import fastkernel as _fk
except ImportError:  # numba missing, or the reference path asked for
    _fk = None
KERNEL = "numba" if _fk is not None else "numpy"


def _rk4_nodes(x, T, sub):
    """x (5, n); T (L, n) node times per column (non-decreasing). Returns states at every node, (L, 5, n).
    With numba, the compiled kernel (bit-identical to _rk4_nodes_numpy, tests/test_fastrun.py::test_golden)."""
    if _fk is not None:
        T = np.ascontiguousarray(T, dtype=float)
        anynz = np.any(np.diff(T, axis=0) != 0, axis=1)
        return _fk.rk4_nodes(np.ascontiguousarray(x, dtype=float), T, int(sub), anynz)
    return _rk4_nodes_numpy(x, T, sub)


def _rk4_nodes_numpy(x, T, sub):
    """The reference: numpy, every column in one array."""
    out = np.empty((T.shape[0],) + x.shape)
    out[0] = x
    with np.errstate(all="ignore"):
        for j in range(T.shape[0] - 1):
            h = (T[j + 1] - T[j]) / sub
            if np.any(h != 0):
                for _ in range(sub):
                    k1 = sm.beta(x)
                    k2 = sm.beta(x + h / 2 * k1)
                    k3 = sm.beta(x + h / 2 * k2)
                    k4 = sm.beta(x + h * k3)
                    x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            out[j + 1] = x
    return out


def _rk4_scalar(x, T, sub):
    """One column on plain Python floats: the same operations, in the same order, as _rk4_nodes (bit-identical,
    tests/test_fastrun.py::test_golden), about 17 times faster because numpy's per-call overhead is gone.
    x: 5 floats; T: node times. Returns the states at every node, (len(T), 5)."""
    beta = sm.beta
    x = [float(v) for v in x]
    out = [x]
    for j in range(len(T) - 1):
        h = (float(T[j + 1]) - float(T[j])) / sub
        if h != 0:
            h2, h6 = h / 2, h / 6
            for _ in range(sub):
                k1 = beta(x)
                k2 = beta([a + h2 * b for a, b in zip(x, k1)])
                k3 = beta([a + h2 * b for a, b in zip(x, k2)])
                k4 = beta([a + h * b for a, b in zip(x, k3)])
                x = [a + h6 * (b1 + 2 * b2 + 2 * b3 + b4) for a, b1, b2, b3, b4 in zip(x, k1, k2, k3, k4)]
        out.append(x)
    return np.array(out)


class Fast:
    """Profiles on MUS for one input point (Mt, Mh, alpha_s, MW)."""

    def __init__(self, inputs, sub: int = 1, mus=None):
        """mus: the grid of scales (default MUS, 300 GeV to 30 reduced Planck masses); see extended_grid."""
        self.inputs, self.sub = inputs, sub
        self.mus = MUS if mus is None else np.asarray(mus, dtype=float)
        self.tg = TG if mus is None else 2 * np.log(self.mus)
        tg = self.tg
        self.t0 = 2 * math.log(inputs[0])
        self.x0 = matching.start(*inputs)[0].reshape(5, 1)
        n0 = max(4, int(math.ceil((tg[0] - self.t0) / (tg[1] - tg[0])))) * sub
        if _fk is not None:
            first = _rk4_nodes(self.x0, np.array([[self.t0], [tg[0]]]), n0)[-1]
            self.sm_states = _rk4_nodes(first, tg[:, None], sub)[:, :, 0]      # (361, 5)
        else:
            first = _rk4_scalar(self.x0[:, 0], [self.t0, tg[0]], n0)[-1]
            self.sm_states = _rk4_scalar(first, tg, sub)                       # (361, 5)
        self.sm = self.sm_states[:, 4]

    def profiles(self, mrho, delta) -> np.ndarray:
        """States (361, 5, n) for the pairs (mrho[i], delta[i]) (broadcast): Standard Model below each mrho,
        lambda raised by delta at mrho and run above it."""
        mrho, delta = np.broadcast_arrays(np.atleast_1d(np.asarray(mrho, float)), np.atleast_1d(np.asarray(delta, float)))
        n = len(mrho)
        tJ = 2 * np.log(mrho)
        k = np.searchsorted(self.tg, tJ)                                             # first grid index above each jump
        below = np.clip(k - 1, 0, None)
        xa = np.where(k > 0, self.sm_states[below].T, self.x0)
        ta = np.where(k > 0, self.tg[below], self.t0)
        xj = _rk4_nodes(xa, np.stack([ta, tJ]), 4 * self.sub)[-1]
        xj[4] += delta
        L = int(len(self.tg) - k.min()) + 1
        T = np.empty((L, n))
        for c in range(n):
            m = len(self.tg) - k[c]
            T[: L - m, c] = tJ[c]
            T[L - m:, c] = self.tg[k[c]:]
        st = _rk4_nodes(xj, T, self.sub)                                        # (L, 5, n)
        out = np.repeat(self.sm_states[:, :, None], n, axis=2)
        for c in range(n):
            m = len(self.tg) - k[c]
            if m > 0:
                out[k[c]:, :, c] = st[L - m:, :, c]
        return out


def valley(states, mrho, delta, mus=None):
    """lambda_H, delta(mu), lam_s(mu)/lam_s(m_rho), mask mu > m_rho; one loop above m_rho as obliczenia.py (S-0016)."""
    mrho, delta = np.broadcast_arrays(np.atleast_1d(np.asarray(mrho, float)), np.atleast_1d(np.asarray(delta, float)))
    g1, g2, yt, lH = states[:, 0], states[:, 1], states[:, 3], states[:, 4]  # (361, n)
    mus = MUS if mus is None else mus
    on = mus[:, None] > mrho[None, :]
    dln = np.diff(np.log(mus))[:, None]
    i0 = np.argmax(on, axis=0)
    cols = np.arange(len(mrho))
    with np.errstate(all="ignore"):
        gam = (12 * lH + 6 * yt - 4.5 * g2 - 0.9 * g1) / P16
        I = np.vstack([np.zeros((1, len(mrho))), np.cumsum(0.5 * (gam[1:] + gam[:-1]) * dln, axis=0)])
        ratio = np.exp(2 * (I - I[i0, cols]))
        dls = 8 * delta * ratio / P16
        lsr = np.vstack([np.zeros((1, len(mrho))), np.cumsum(0.5 * (dls[1:] + dls[:-1]) * dln, axis=0)])
        lsr = lsr - lsr[i0, cols] + 1.0
        return lH, delta * ratio / lsr, lsr, on


def valley_min(fast: Fast, mrho, delta):
    st = fast.profiles(mrho, delta)
    lH, de, _, on = valley(st, mrho, delta, fast.mus)
    v = np.where(np.isfinite(lH - de), lH - de, -np.inf)                      # a blown-up column counts as unstable
    k = np.argmin(np.where(on, v, np.inf), axis=0)
    cols = np.arange(v.shape[1])
    return v[k, cols], fast.mus[k]


class V2NoRoot(ValueError):
    """V2 has no solution with a jump inside the bracket (the valley is already non-negative at its lower end)."""


def v2(fast: Fast, mrho, lo: float = 0.011, hi: float = 0.25, n: int = 48, passes: int = 3) -> np.ndarray:
    """delta0**(m_rho) for every m_rho at once: min over mu > m_rho of (lambda_H - delta) = 0.

    Each pass evaluates n deltas per m_rho in one integration and narrows the bracket to one interval; after the
    last pass the root is the linear interpolation inside it (bracket ~ (hi-lo)/(n-1)^passes)."""
    mrho = np.atleast_1d(np.asarray(mrho, float))
    m = len(mrho)
    lo_, hi_ = np.full(m, lo), np.full(m, hi)
    root = np.empty(m)
    for _ in range(passes):
        D = lo_[:, None] + (hi_ - lo_)[:, None] * np.linspace(0, 1, n)[None, :]  # (m, n)
        v, _ = valley_min(fast, np.repeat(mrho, n), D.ravel())
        v = v.reshape(m, n)
        for i in range(m):
            # A root is a change of sign between two finite values. A step from a finite value to a blow-up of the
            # profile (NaN, at large delta) is not one: where the Standard Model is nearly stable the valley minimum is
            # already positive at `lo`, and the first "change" is that blow-up (T-0018).
            fin = np.isfinite(v[i, :-1]) & np.isfinite(v[i, 1:])
            s = np.where(fin & (np.sign(v[i, :-1]) != np.sign(v[i, 1:])))[0]
            if len(s) == 0:
                raise V2NoRoot(f"no root of the valley minimum in [{lo_[i]}, {hi_[i]}] at m_rho {mrho[i]:.3e}: "
                               f"the minimum at the lower end is {v[i, 0]:+.3e}")
            j = s[0]
            a, b, va, vb = D[i, j], D[i, j + 1], v[i, j], v[i, j + 1]
            lo_[i], hi_[i] = a, b
            root[i] = a - va * (b - a) / (vb - va) if np.isfinite(vb) else 0.5 * (a + b)
    return root


def lambda_I(sm_lambda: np.ndarray, mus=None) -> float:
    mus = MUS if mus is None else mus
    k = int(np.argmax(sm_lambda < 0))
    if k == 0:
        return float("nan")
    a, b = math.log(mus[k - 1]), math.log(mus[k])
    return math.exp(a + (b - a) * sm_lambda[k - 1] / (sm_lambda[k - 1] - sm_lambda[k]))
