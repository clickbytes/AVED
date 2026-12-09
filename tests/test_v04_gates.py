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
    """Package A: a file that says "prescription I/II" also names the Jordan scale, except generated files, frozen plans and outputs, and reviews."""
    import re
    import subprocess
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    pat = re.compile(r"prescription (I|II)\b|prescriptions I and II", re.I)
    skip = ("related/", "external/", "reviews/", "build/", "tests/golden")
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
