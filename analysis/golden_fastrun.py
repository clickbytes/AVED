"""Write tests/golden/fastrun.json: outputs of analysis/fastrun.py that every optimisation must reproduce bit for bit.

    python analysis/golden_fastrun.py          # writes the file (only from a version of fastrun.py accepted as reference)
Floats are stored with repr, so a comparison is exact."""
from __future__ import annotations

import hashlib
import json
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
SMASH = (172.38, 125.09, 0.1185, 80.385)
COMBOS = [(p, xi, fA) for p in ("II", "I") for xi in (0.05, 0.1, 1.0) for fA in (3e10, 7e10, 1.2e11)]


def lamfun_for(fast, m, d):
    lH, de, lsr, on = fr.valley(fast.profiles(m, d), m, d)
    f = np.where(on[:, 0], (1 - de[:, 0] / lH[:, 0]) * lsr[:, 0], 1.0)
    return lambda mu: np.interp(np.log(np.clip(mu, fr.MUS[0], fr.MUS[-1])), np.log(fr.MUS), f)


def fixed_point(combo):
    presc, xi, fA = combo
    fast = fr.Fast(ROW_A)
    m, path = 1e6, []
    for _ in range(30):
        d = float(fr.v2(fast, m)[0])
        q = inf.model(xi, lamfun_for(fast, m, d), presc)[55]
        new = math.sqrt(2 * q["lam0"]) * fA
        path.append([m, d, q["lam0"], q["n_s"], q["r"]])
        step, m = abs(math.log(new / m)), new
        if step < 1e-3:
            break
    return dict(combo=list(combo), m_rho=m, path=path)


def main():
    fa = fr.Fast(ROW_A)
    fs = fr.Fast(SMASH)
    out = dict(
        sm_rowA=fa.sm_states.tolist(),
        sm_smash=fs.sm_states.tolist(),
        lambda_I_rowA=fr.lambda_I(fa.sm), lambda_I_smash=fr.lambda_I(fs.sm),
        profile_1e6_0p0703=fa.profiles(1e6, 0.0703)[:, :, 0].tolist(),
        v2_3=fr.v2(fa, [1e5, 1e6, 1e7]).tolist(),
        v2_smash_1e6=fr.v2(fs, [1e6]).tolist(),
        v2_scan40=fr.v2(fa, np.logspace(4, 8, 40)).tolist(),
    )
    with ProcessPoolExecutor(max_workers=len(COMBOS)) as ex:
        out["F1"] = list(ex.map(fixed_point, COMBOS))
    src = (HERE / "fastrun.py").read_bytes()
    out["reference_fastrun_sha256"] = hashlib.sha256(src).hexdigest()
    p = HERE.parent / "tests" / "golden" / "fastrun.json"
    p.write_text(json.dumps(out, indent=0), encoding="utf-8")
    print("written", p, "fastrun sha256", out["reference_fastrun_sha256"])


if __name__ == "__main__":
    main()
