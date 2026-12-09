"""Gates of iteration I-0004 (analysis/v04): the V2 solver's refusal and the records of the frozen runs."""
import hashlib
import json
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
warnings.filterwarnings("ignore")
fr = pytest.importorskip("fastrun")
G = fr.extended_grid(300 * fr.MBAR)
V4 = ROOT / "analysis" / "v04"


def _sha(name):
    return hashlib.sha256((V4 / name).read_bytes()).hexdigest()


def test_v2_refuses_where_the_standard_model_is_nearly_stable():
    f = fr.Fast((171.83910131649992, 125.2204199762773, 0.12014779949380767, 80.3625), mus=G)
    with pytest.raises(fr.V2NoRoot):
        fr.v2(f, [1e6])
    ok = fr.Fast((172.60, 125.13, 0.1180, 80.3625), mus=G)
    assert 0.06 < float(fr.v2(ok, [1e6])[0]) < 0.08


def test_share_of_refusals_is_recorded():
    t = (V4 / "v2_domain_output.txt").read_text(encoding="utf-8")
    assert "refused at m_rho 1e6: 13 (0.65%)" in t and "at 1e7: 11 (0.55%)" in t


def test_old_scale_labels_are_qualified_everywhere():
    """Package A: a file that says "prescription I/II" also names the Jordan scale, except generated files, frozen plans and outputs, reviews, and outside code kept unchanged (analysis/outside)."""
    import re
    import subprocess
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    pat = re.compile(r"prescription (I|II)\b|prescriptions I and II", re.I)
    skip = ("related/", "external/", "reviews/", "analysis/outside/", "build/", "tests/golden")
    frozen = {"analysis/v02/PLAN.md", "analysis/v02/output.txt", "analysis/v03/PLAN_onoff.md"}
    gen = {"README.md", "OPEN_QUESTIONS.md", "TODO.md", "VERSIONS.md", "claims/README.md"}
    bad = []
    for f in files:
        if f.startswith(skip) or f.endswith(".json") or f.endswith("_output.txt") or f in frozen or f in gen:
            continue
        try:
            t = (ROOT / f).read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if pat.search(t) and not re.search(r"Jordan[ -]scale", t):
            bad.append(f)
    assert not bad, bad
    for d in ("v02", "v03"):
        assert (ROOT / "analysis" / d / "ERRATUM_names.md").is_file()


def _run(name, plan):
    d = json.loads((V4 / name).read_text(encoding="utf-8"))
    assert d["plan_sha256"] == _sha(plan), "the plan is not the one the run was made on"
    return d


def test_record_of_the_second_holdout_run():
    d = _run("holdout_r2.json", "PLAN_forward_r2.md")
    c = d["counts"]
    assert d["gates"] == dict(H0=True, H1=True, H2=True, H3=True)
    assert c["n"] == 200 and c["comparable"] == 198 and c["refused"] == 2 and c["mismatch"] == 0 and c["h1"] == c["h2"] == c["h3"] == 198
    assert d["worst"][0] <= 0.0003 + 1e-9 and d["worst"][1] < 0.025


def test_record_of_plan_d_round_one_keeps_its_two_failures():
    d = _run("gates_d.json", "PLAN_gates_d.md")
    assert d["gates"] == dict(D1=False, D2a=True, D2b=True, D2c=True, D2d=True, D3=True, D4=False)


def test_record_of_plan_d_round_two():
    d = _run("gates_d_r2.json", "PLAN_gates_d_r2.md")
    assert all(d["gates"].values()) and set(d["gates"]) == {"D1r-a", "D1r-b", "D1r-c", "D4r-a"}


def test_record_of_plans_e_and_f():
    t = (V4 / "derive_c0_output.txt").read_text(encoding="utf-8")
    assert "median 0.0222" in t and "gate E1: PASS" in t
    assert _sha("PLAN_e.md") in (V4 / "derive_c0.py").read_text(encoding="utf-8")
    f = _run("gates_f.json", "PLAN_f.md")
    assert f["gate"] is True and sum(o["ok"] for o in f["points"]) == 23


def test_forward_model_with_a_cut_explains_the_surviving_share():
    sys.path.insert(0, str(ROOT / "analysis" / "explore"))
    sys.path.insert(0, str(V4))
    import forward as fw
    import forward_cut as fc
    f = fr.Fast((172.60, 125.13, 0.1180, 80.3625), mus=G)
    xs, _, _ = fw.profile(f, 2.6e7)
    full, cut = fw.slow_roll(1.0, 0.0, xs), fc.slow_roll_cut(1.0, 0.0, xs, 1.22e19)
    assert cut["pivot_above_cut"] and 0.1 < cut["N_below"] / cut["N"] < 0.3
    assert 0.9656 < cut["n_s"] < full["n_s"] - 0.005
