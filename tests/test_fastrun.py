"""analysis/fastrun.py (and its numba kernel) against dessert's extended.run and against the frozen reference outputs.

tests/golden/fastrun.json holds the outputs of the numpy reference path (written by analysis/golden_fastrun.py before
any optimisation); every optimisation must reproduce them bit for bit. tests/golden/extended_run.json holds
dessert's extended.run at the engine commit of I-0001; AVED_SLOW=1 recomputes it."""
import json
import os
import sys
import unittest
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# These tests need numpy, scipy, pytest and the local clone of the engine (related/dessert, not in the repository);
# without them they are skipped, by name, rather than failing the validator's suite (which runs on the standard library).
try:
    import numpy as np
    import pytest
    import scipy  # noqa: F401
except ImportError as e:
    raise unittest.SkipTest(f"analyses need numpy, scipy and pytest: {e}")
if not (ROOT / "related" / "dessert" / "src" / "dessert").is_dir():
    raise unittest.SkipTest("analyses need the engine clone related/dessert")
sys.path.insert(0, str(ROOT / "analysis"))
warnings.filterwarnings("ignore")
fr = pytest.importorskip("fastrun")
import closure as cl  # noqa: E402

ROW_A = (172.60, 125.20, 0.1180, 80.3692)
SMASH = (172.38, 125.09, 0.1185, 80.385)
G = json.loads((ROOT / "tests" / "golden" / "fastrun.json").read_text(encoding="utf-8"))
E = json.loads((ROOT / "tests" / "golden" / "extended_run.json").read_text(encoding="utf-8"))
COMBOS = [(p, xi, fA) for p in ("II", "I") for xi in (0.05, 0.1, 1.0) for fA in (3e10, 7e10, 1.2e11)]


def same(a, b):
    return np.array_equal(np.asarray(a, float), np.asarray(b, float))


REFERENCE_PLATFORM = sys.platform == "win32"                   # the golden files were written on Windows
RTOL = 1e-6                                                    # the tolerance this file already uses against extended.run


def same_here(a, b, what, below=None):
    """Bit for bit on the platform that wrote the golden values; elsewhere to a relative 1e-6.

    Measured in CI on 2026-12-09 (T-0020): on Windows runners every golden comparison holds bit for bit. On Linux runners the
    compiled kernel is not reproducible to the bit from one machine to the next with the same packages: one run gave the golden
    Standard Model states exactly, the next did not, and the kernel then differed from the numpy path too; the largest
    difference seen was 1.1e-9, in a fixed-point path. `below` leaves out entries larger than it in magnitude: next to a
    blow-up of the profile a difference in the last bit is amplified without limit."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if REFERENCE_PLATFORM:
        assert np.array_equal(a, b), what + ": not bit-identical on the reference platform"
        return
    assert a.shape == b.shape, what + ": shapes differ"
    keep = np.isfinite(b) if below is None else (np.isfinite(b) & (np.abs(b) < below))
    assert np.all(np.isfinite(a[keep])), what + ": not finite where the reference is"
    worst = float(np.max(np.abs(a[keep] - b[keep]) / np.maximum(np.abs(b[keep]), 1e-300))) if keep.any() else 0.0
    assert worst <= RTOL, f"{what}: largest relative difference {worst:.3e} exceeds {RTOL:g}"


@pytest.fixture(scope="module")
def fast():
    return fr.Fast(ROW_A)


def test_profile_matches_extended_run(fast):
    """Every coupling on the grid, Standard Model and with a jump of 0.0703 at 1e6 GeV, within 1e-6 of extended.run."""
    ref = E
    if os.environ.get("AVED_SLOW"):
        import golden_extended
        ref = golden_extended.compute()
    assert np.max(np.abs(fast.profiles(1e6, 0.0703)[:, :, 0] - np.array(ref["jump_1e6_0p0703"]))) < 1e-6
    assert np.max(np.abs(fast.sm_states - np.array(ref["sm"]))) < 1e-6


def test_golden(fast):
    """Standard Model states, Lambda_I, one profile, delta0** at 3 and 40 values of m_rho, both inputs: bit for bit on the
    reference platform, to 1e-6 elsewhere (see same_here)."""
    fs = fr.Fast(SMASH)
    same_here(fast.sm_states, G["sm_rowA"], "Standard Model states, row A")
    same_here(fs.sm_states, G["sm_smash"], "Standard Model states, SMASH inputs")
    same_here(fr.lambda_I(fast.sm), G["lambda_I_rowA"], "Lambda_I, row A")
    same_here(fr.lambda_I(fs.sm), G["lambda_I_smash"], "Lambda_I, SMASH inputs")
    same_here(fast.profiles(1e6, 0.0703)[:, :, 0], G["profile_1e6_0p0703"], "profile with a jump of 0.0703 at 1e6 GeV")
    same_here(fr.v2(fast, [1e5, 1e6, 1e7]), G["v2_3"], "delta0** at 3 masses")
    same_here(fr.v2(fast, np.logspace(4, 8, 40)), G["v2_scan40"], "delta0** at 40 masses")
    same_here(fr.v2(fs, [1e6]), G["v2_smash_1e6"], "delta0** at 1e6 GeV, SMASH inputs")


def test_golden_fixed_points():
    """F1 of I-0001, all 18 points, every step of every path (batched closure.fixed_points): bit for bit on the reference
    platform, to 1e-6 elsewhere (see same_here)."""
    r = cl.fixed_points(COMBOS)
    for a, b in zip(r, G["F1"]):
        assert a["combo"] == b["combo"]
        same_here(a["m_rho"], b["m_rho"], f"m_rho of {a['combo']}")
        same_here(a["path"], b["path"], f"path of {a['combo']}")


def test_kernel_equals_numpy_path(fast):
    """The compiled kernel and the numpy reference on a batch with blow-ups (large delta): the same bits on the reference
    platform, to 1e-6 away from the blow-ups elsewhere (see same_here)."""
    if fr.KERNEL != "numba":
        pytest.skip("numba not installed: the numpy path is in use")
    m = np.repeat([1e4, 1e6, 1e8], 16)
    d = np.tile(np.linspace(0.011, 0.25, 16), 3)
    tJ = 2 * np.log(m)
    k = np.searchsorted(fr.TG, tJ)
    L = int(len(fr.TG) - k.min()) + 1
    T = np.empty((L, len(m)))
    for c in range(len(m)):
        n = len(fr.TG) - k[c]
        T[: L - n, c], T[L - n:, c] = tJ[c], fr.TG[k[c]:]
    x = np.repeat(fast.sm_states[k.min()][:, None], len(m), axis=1)
    x[4] += d
    a, b = fr._rk4_nodes(x, T, 1), fr._rk4_nodes_numpy(x, T, 1)
    fin = np.isfinite(b)
    if REFERENCE_PLATFORM:
        assert np.array_equal(fin, np.isfinite(a)) and np.array_equal(a[fin], b[fin])
    else:
        same_here(a, b, "compiled kernel against the numpy path", below=10.0)


def test_v2_matches_iteration_0_1(fast):
    """delta0** at m_rho 1e5, 1e6, 1e7 as computed with extended.run in I-0001 (analysis/gate/output.txt)."""
    assert np.allclose(fr.v2(fast, [1e5, 1e6, 1e7]), [0.05904, 0.07029, 0.08146], rtol=2e-4)


def test_lambda_I_smash_inputs():
    """G1 of I-0001: at SMASH's inputs (1610.01639 s.5.4) the engine's instability scale is 1.48e11 GeV, not 6.5e12."""
    assert fr.lambda_I(fr.Fast(SMASH).sm) == pytest.approx(1.483e11, rel=2e-3)


def test_fixed_point_one_point():
    """F1 of I-0001: prescription II, xi 0.05, f_A 7e10 GeV converges to m_rho 1.324e6 GeV, delta0** 0.0713."""
    r = cl.fixed_points([("II", 0.05, 7e10)])[0]
    assert r["converged"]
    assert r["m_rho"] == pytest.approx(1.324e6, rel=5e-3)
    assert r["path"][-1][1] == pytest.approx(0.0713, abs=2e-4)


def test_gate_rerun_matches_recorded_run():
    """analysis/gate/rerun_fast.py: every gate, reproduction and fixed point of I-0001 agrees with results.json."""
    sys.path.insert(0, str(ROOT / "analysis" / "gate"))
    import rerun_fast
    assert rerun_fast.main() == 0


def test_extended_grid_keeps_the_first_points(fast):
    """A grid continued to 300 reduced Planck masses has MUS as its first 361 points, and gives the same bits there."""
    mus = fr.extended_grid(300 * fr.MBAR)
    assert len(mus) > len(fr.MUS) and np.array_equal(mus[:len(fr.MUS)], fr.MUS) and mus[-1] >= 300 * fr.MBAR
    step = np.diff(np.log(mus))
    assert np.allclose(step, step[0], rtol=1e-12)
    ext = fr.Fast(ROW_A, mus=mus)
    assert np.array_equal(ext.sm_states[:len(fr.MUS)], fast.sm_states)
    a = ext.profiles(1e6, 0.0703)[:len(fr.MUS), :, 0]
    assert np.array_equal(a, fast.profiles(1e6, 0.0703)[:, :, 0])

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
