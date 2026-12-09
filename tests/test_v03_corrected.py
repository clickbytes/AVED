"""Corrected inflation setup (analysis/v03/efolds.py): plateau end of inflation, smooth quartic, N from SMASH's expression."""
import sys
import unittest
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
try:
    import numpy as np  # noqa: F401
    import pytest
    import scipy  # noqa: F401
except ImportError as e:
    raise unittest.SkipTest(f"analyses need numpy, scipy and pytest: {e}")
if not (ROOT / "related" / "dessert" / "src" / "dessert").is_dir():
    raise unittest.SkipTest("analyses need the engine clone related/dessert")
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "v03"))
warnings.filterwarnings("ignore")
ef = pytest.importorskip("efolds")
import fastrun as fr  # noqa: E402

G = fr.extended_grid(300 * fr.MBAR)


def _fast(mt=172.60, mh=125.13, als=0.1180):
    return fr.Fast((mt, mh, als, 80.3625), mus=G)


def test_parent_end_of_inflation_is_spurious_at_the_corner():
    f = _fast(172.06, als=0.1189)
    a = ef.fixed_point(f, "II", 0.1, smooth=True, end="parent")
    b = ef.fixed_point(f, "II", 0.1, smooth=True)
    assert a["phi_end"] < 0.1 and 2.0 < b["phi_end"] < 2.6
    assert a["n_s"] - b["n_s"] > 0.002


def test_prescription_II_does_not_depend_on_inputs_portal_or_fa():
    ref = ef.fixed_point(_fast(), "II", 0.1, smooth=True)
    for q in (ef.fixed_point(_fast(172.06, als=0.1189), "II", 0.1, smooth=True),
              ef.fixed_point(_fast(), "II", 0.1, s=1.4, smooth=True),
              ef.fixed_point(_fast(), "II", 0.1, fa=1.2e11, smooth=True)):
        assert q["n_s"] == pytest.approx(ref["n_s"], abs=2e-4) and q["r"] == pytest.approx(ref["r"], rel=0.01)
    assert ref["n_s"] == pytest.approx(0.9653, abs=5e-4) and ref["r"] == pytest.approx(0.0088, abs=3e-4)


def test_N_from_smash_expression():
    assert ef.C == pytest.approx(61.5, abs=0.1)
    q = ef.fixed_point(_fast(), "I", 0.1, smooth=True)
    n55 = ef.fixed_point(_fast(), "I", 0.1, mode="n55")
    assert 56.5 < q["N"] < 57.3
    assert 0.0005 < q["n_s"] - n55["n_s"] < 0.003


def test_smooth_quartic_removes_the_isolated_jump():
    f = _fast()
    lin = ef.fixed_point(f, "I", 0.1, s=1.4, mode="n55")
    smo = ef.fixed_point(f, "I", 0.1, s=1.4, mode="n55", smooth=True)
    nb = ef.fixed_point(f, "I", 0.1, s=1.43, mode="n55")
    assert lin["n_s"] - nb["n_s"] > 0.01 and abs(smo["n_s"] - nb["n_s"]) < 0.002


def test_prescription_I_depends_on_the_inputs():
    lo, hi = ef.fixed_point(_fast(172.33), "I", 0.1, smooth=True), ef.fixed_point(_fast(172.87), "I", 0.1, smooth=True)
    assert lo["r"] - hi["r"] > 0.003
    a, b = ef.fixed_point(_fast(als=0.1189), "I", 0.1, smooth=True), ef.fixed_point(_fast(als=0.1171), "I", 0.1, smooth=True)
    assert a["r"] - b["r"] > 0.005


def test_one_number_carries_the_inputs():
    import collapse
    A = collapse.run(10, seed=7)
    res = collapse.residuals(A)
    s, e, sd = res[("n_s", "log10 mu*")]
    assert e < 0.1 * sd and sd > 0.0004
    s, e, sd = res[("r", "delta0**")]
    assert e < 0.35 * sd and sd > 0.002 and s < 0


def test_two_loop_portal_barely_moves_the_cmb():
    import importlib
    sys.path.insert(0, str(ROOT / "analysis" / "v02"))
    ts = importlib.import_module("twoloop_shape")
    out = []
    for presc in ("I", "II"):
        q = [ts.model(ts.shape(2.7e6, mode)[1], presc) for mode in ("1-loop", "2-loop")]
        out.append((q[1]["n_s"] - q[0]["n_s"], q[1]["r"] - q[0]["r"]))
    assert abs(out[0][0]) < 0.0005 and -0.001 < out[0][1] < -0.0002
    assert abs(out[1][0]) < 0.0002 and abs(out[1][1]) < 0.0001


def test_valley_quartic_is_a_near_cancellation_at_inflationary_scales():
    f = _fast()
    m = 2.70e6
    d = float(fr.v2(f, [m])[0])
    lH, de, lsr, on = fr.valley(f.profiles([m], d), [m], d, f.mus)
    def amp(x):
        i = int(np.argmin(abs(f.mus - x * fr.MBAR)))
        r = de[i, 0] / lH[i, 0]
        return r / (1 - r)
    assert 30 < amp(2.9) < 45 and 20 < amp(19.2) < 32 and amp(0.01) > 200


def test_xi_window_of_prescription_I():
    f = _fast()
    a, b, c = (ef.fixed_point(f, "I", x, smooth=True) for x in (0.03, 0.05, 0.1))
    assert a["r"] > 0.032 > b["r"] and a["n_s"] < 0.9712
    assert 0.9738 - 5e-4 < b["n_s"] < 0.9738 + 5e-4 and c["n_s"] > b["n_s"]
    ii = ef.fixed_point(f, "II", 0.05, smooth=True)
    assert ii["n_s"] < 0.966


def test_slope_of_the_v2_quartic_against_the_published_family():
    f = _fast()
    q = ef.fixed_point(f, "I", 0.1, smooth=True)
    m = q["m_rho"]
    d = float(fr.v2(f, [m])[0])
    lH, de, lsr, on = fr.valley(f.profiles([m], d), [m], d, f.mus)
    lf = ef.lamfun_cubic(lH, de, lsr, on, 0, f.mus)
    mu, h = 5 * ef.M, 1e-3
    slope = (np.log(lf(mu * (1 + h))) - np.log(lf(mu * (1 - h)))) / (np.log(1 + h) - np.log(1 - h))
    assert 0.17 < slope < 0.22
    t0 = ef.model_smash(0.1, lambda x: 1 + 0.0 * x, "I")
    t3 = ef.model_smash(0.1, lambda x: 1 + 0.03 * np.log(x / ef.M), "I")
    assert t3["n_s"] > t0["n_s"] and t3["r"] > t0["r"] and 0.9675 < t3["n_s"] < 0.9695
    assert q["n_s"] > ef.model_smash(0.1, lambda x: 1 + 0.2 * np.log(x / ef.M), "I")["n_s"]


def test_portal_is_far_above_the_scale_where_the_threshold_fails():
    f = _fast()
    LI = float(fr.lambda_I(f.sm, f.mus))
    q = ef.fixed_point(f, "II", 0.1, smooth=True)
    m = q["m_rho"]
    d = float(fr.v2(f, [m])[0])
    lhs = (d / 2) ** 0.5 * m / 7e10
    assert 2e10 < LI < 6e10
    assert m / lhs ** 0.5 < 0.1 * LI and lhs / (m / LI) ** 2 > 100


def test_freezing_the_quartic_above_the_planck_mass_removes_the_jordan_scale_shift():
    import numpy as np
    f = _fast()
    q = ef.fixed_point(f, "I", 0.1, smooth=True)
    m = q["m_rho"]
    d = float(fr.v2(f, [m])[0])
    lH, de, lsr, on = fr.valley(f.profiles([m], d), [m], d, f.mus)
    lf = ef.lamfun_cubic(lH, de, lsr, on, 0, f.mus)
    full = ef.model_smash(0.1, lf, "I")
    cut = ef.model_smash(0.1, lambda mu: lf(np.minimum(mu, 1.22e19)), "I")
    ein = ef.model_smash(0.1, lf, "II")
    assert full["n_s"] - ein["n_s"] > 0.010
    assert abs(cut["n_s"] - ein["n_s"]) < 0.001 and abs(cut["r"] / ein["r"] - 1) < 0.05
    assert full["phi_end"] > 2 and full["phi"] / ef.M > 20


def test_alpha_family_ends_equal_the_two_scales():
    sys.path.insert(0, str(ROOT / "analysis" / "explore"))
    import alpha_scan as al
    _, _, jordan = al.point((0.0, 0.1))
    _, _, einstein = al.point((1.0, 0.1))
    a = ef.fixed_point(_fast(), "I", 0.1, smooth=True)
    b = ef.fixed_point(_fast(), "II", 0.1, smooth=True)
    assert abs(jordan["n_s"] - a["n_s"]) < 5e-4 and abs(jordan["r"] / a["r"] - 1) < 0.02
    assert abs(einstein["n_s"] - b["n_s"]) < 5e-4 and abs(einstein["r"] / b["r"] - 1) < 0.02


def test_family_edge_and_running_of_the_index():
    sys.path.insert(0, str(ROOT / "analysis" / "explore"))
    import alpha_scan as al
    _, _, e = al.point((1.0, 1.0))
    _, _, m = al.point((0.8, 1.0))
    _, _, j = al.point((0.0, 0.0605))
    assert abs(e["run"] / (-2 / e["N"] ** 2) - 1) < 0.10            # the plateau value of the running
    assert abs(j["run"] - e["run"]) < 1e-4                          # the running does not tell the scales apart
    assert 0.9735 < m["n_s"] < 0.9765 and 0.0065 < m["r"] < 0.0085  # the low edge in r at the n_s of ACT
    assert 0.003 < e["r"] < 0.005 and j["s"] > 0.15 and m["s"] < 0.05


def test_tilt_is_a_hyperbola_in_the_distance_from_the_critical_scale():
    sys.path.insert(0, str(ROOT / "analysis" / "explore"))
    import hyperbola as hy
    for inp in ((172.60, 125.13, 0.1180), (173.14, 125.13, 0.1180), (172.06, 125.13, 0.1180)):
        m, mustar, mu, s, h, n, r = hy.row(inp, 0.1)
        assert 0.85 < s / h < 0.93


def test_closed_form_reproduces_the_numerical_scan():
    sys.path.insert(0, str(ROOT / "analysis" / "explore"))
    import alpha_scan as al
    import closed_form as cf
    for a, xi in ((0.0, 0.1), (0.5, 0.3), (1.0, 1.0)):
        _, _, q = al.point((a, xi))
        n, r = cf.exact(xi, q["s"], q["N"])
        assert abs(n - q["n_s"]) < 0.0012 and abs(r / q["r"] - 1) < 0.07
    n0, r0 = cf.plateau(0.5, 0.0, 57.0)
    assert abs(n0 - (1 - 2 / 57.0)) < 1e-12 and abs(r0 - 2 * 4 / (0.5 * 57.0 ** 2)) < 1e-12
    s, xi = cf.invert(0.9743, 0.027)
    assert 0.14 < s < 0.18 and 0.04 < xi < 0.08


def test_forward_model_equals_the_numerical_calculation_off_the_central_inputs():
    sys.path.insert(0, str(ROOT / "analysis" / "explore"))
    import alpha_scan as al
    import forward as fw
    inp, xi, a, fa = (173.15, 125.30, 0.1176), 0.0794, 0.652, 5.78e10
    _, _, q = al.point((a, xi), inputs=inp, fa=fa)
    f = fw.forward(inp, xi, a, fa=fa)
    assert abs(f["n_s"] - q["n_s"]) < 5e-4 and abs(f["r"] / q["r"] - 1) < 0.03 and abs(f["s"] - q["s"]) < 0.005


def test_holdout_record_of_the_forward_model():
    import hashlib
    import json
    d = json.loads((ROOT / "analysis" / "v04" / "holdout.json").read_text(encoding="utf-8"))
    assert d["plan_sha256"] == hashlib.sha256((ROOT / "analysis" / "v04" / "PLAN_forward.md").read_bytes()).hexdigest()
    c = d["counts"]
    assert c["n"] == 60 and c["both_failed"] == 1 and c["h1"] == c["h2"] == c["h3"] == 59
    assert d["worst"][0] < 0.0005 and d["worst"][1] < 0.03 and d["worst"][2] < 0.005
