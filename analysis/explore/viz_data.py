"""EXPLORATORY: data for the explainer chart. Higgs quartic against energy, Standard Model alone and with the V2
scalar at m_rho = 1e6 GeV; median and 16-84 % band over 300 draws of (M_t, M_h, alpha_s), L0 uncertainties."""
import json, math, sys, warnings
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); warnings.filterwarnings("ignore")
import fastrun as fr

if __name__ == "__main__":
    rng = np.random.default_rng(20261209)
    sm, v2, LI, mus = [], [], [], []
    M = 1e6
    for _ in range(300):
        f = fr.Fast((rng.normal(172.57, 0.29), rng.normal(125.20, 0.11), rng.normal(0.1180, 0.0009), 80.3692))
        d = float(fr.v2(f, [M])[0])
        lH, de, _, on = fr.valley(f.profiles(M, d), M, d)
        val = np.where(on[:, 0], lH[:, 0] - de[:, 0], f.sm)
        sm.append(f.sm); v2.append(val); LI.append(fr.lambda_I(f.sm))
        k = int(np.argmin(np.where(on[:, 0], val, np.inf))); mus.append(fr.MUS[k])
    sm, v2 = np.array(sm), np.array(v2)
    idx = np.arange(0, 361, 3)
    pc = lambda a, q: np.percentile(a, q, axis=0)[idx].round(5).tolist()
    out = dict(log10_mu=np.log10(fr.MUS[idx]).round(3).tolist(),
               sm=dict(p16=pc(sm, 16), p50=pc(sm, 50), p84=pc(sm, 84)),
               v2=dict(p16=pc(v2, 16), p50=pc(v2, 50), p84=pc(v2, 84)),
               m_rho=M, lambda_I=[float(np.percentile(LI, q)) for q in (16, 50, 84)],
               mu_star=[float(np.percentile(mus, q)) for q in (16, 50, 84)],
               note="exploratory; 300 draws, seed 20261209; inputs M_t 172.57+-0.29, M_h 125.20+-0.11, alpha_s 0.1180+-0.0009 (L0)")
    Path(__file__).with_name("viz_data.json").write_text(json.dumps(out), encoding="utf-8")
    print(len(idx), out["lambda_I"], out["mu_star"])
