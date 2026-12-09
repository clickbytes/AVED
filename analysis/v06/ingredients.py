"""I-0006, package O (PLAN.md, frozen): which ingredient each observable needs. Rows O1 to O4."""
import hashlib
import json
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "44ce10b75c1f8c90602a477b3acef3b106cd531571b8f1779efd6b0b429f38b0"
assert hashlib.sha256(open("analysis/v06/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v02")
sys.path.insert(0, "analysis/v03")
sys.path.insert(0, "analysis/v04")
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import beta2  # noqa: E402
import derive_c0 as dc  # noqa: E402
import fastrun as fr  # noqa: E402
import gates_f as gf  # noqa: E402
import twoloop as tl  # noqa: E402

warnings.filterwarnings("ignore")
P = 16 * math.pi ** 2
CENTRAL = (172.60, 125.13, 0.1180)
EDGE = np.array([(0.9656, 0.0039), (0.9709, 0.0055), (0.9751, 0.0074), (0.9784, 0.0095), (0.9807, 0.0118), (0.9826, 0.0145), (0.9838, 0.0171),
                 (0.9848, 0.0200), (0.9853, 0.0228), (0.9857, 0.0256), (0.9858, 0.0288)])
ORIG = tl._betas


def o1():
    """dln(delta)/dln(mu) with the complex singlet of SMASH and with the real singlet of arXiv:1505.07476, one loop."""
    fast = fr.Fast(CENTRAL + (80.3625,), mus=gf.G)
    m = 2e6
    d = float(fr.v2(fast, [m])[0])
    st = fast.profiles([m], d)
    lH, de, lsr, on = fr.valley(st, [m], d, fast.mus)
    ls0 = m ** 2 / (2 * 7e10 ** 2)
    out = []
    for target in (1e8, 1e10, 1e12, 1e14, 1e16):
        i = int(np.argmin(np.abs(np.log(fast.mus / target))))
        g1, g2, g3, yt, lam = (float(st[i, j, 0]) for j in range(5))
        dl, ls = float(de[i, 0]), ls0 * float(lsr[i, 0])
        lhs = -math.sqrt(dl * ls)
        cplx = 2 * beta2.beta_lam_Hsigma(g1, g2, g3, yt, lam, lhs, ls, loops=1) / lhs - beta2.beta_lam_sigma(g1, g2, g3, yt, lam, lhs, ls, loops=1) / ls
        L2, SH, S = 2 * lam, 2 * lhs, 6 * ls                                    # lambda, lambda_SH, lambda_S of arXiv:1505.07476
        b_sh = (SH * (-0.9 * g1 - 4.5 * g2 + 6 * L2 + S + 6 * yt) + 4 * SH ** 2) / P
        b_s = (3 * S ** 2 + 12 * SH ** 2) / P
        real = 2 * b_sh / SH - b_s / S
        out.append(dict(mu=float(fast.mus[i]), complex=cplx, real=real, ratio=real / cplx))
    return out


def o2(a):
    alpha, xi, y4 = a
    try:
        _, _, q = al.point((alpha, xi))
        m = q["m_rho"]
        ls0 = m ** 2 / (2 * 7e10 ** 2)

        def betas(mode):
            f = ORIG(mode)
            return lambda *v: (f(*v)[0], f(*v)[1] - y4 * ls0)
        tl._betas = betas
        fast = fr.Fast(CENTRAL + (80.3625,), mus=gf.G)
        b = gf.both(fast, m, ls0, xi, alpha, "1-loop")
        return dict(alpha=alpha, xi=xi, y4=y4, n_s=b["num"]["n_s"], r=b["num"]["r"], delta=b["delta"], mustar=b["mustar"])
    except Exception as e:                                     # noqa: BLE001
        return dict(alpha=alpha, xi=xi, y4=y4, err=type(e).__name__ + ": " + str(e)[:70])


def o4():
    """Change of lambda_H at 1e15 GeV, one loop, from the KSVZ quark in the strong coupling, in units of one standard error of alpha_s."""
    fast = fr.Fast(CENTRAL + (80.3625,), mus=gf.G)
    st = fast.profiles([1e30], 0.05)[:, :, 0]                  # the Standard Model alone below a resident put out of reach
    i = int(np.argmin(np.abs(np.log(fast.mus / 1e5))))
    v0 = [float(st[i, j]) for j in range(5)] + [0.0]
    t0, t1 = math.log(fast.mus[i]), math.log(1e15)

    def run(v, ta, tb, b3):
        v, n = np.array(v, float), 2000
        h = (tb - ta) / n
        def rhs(u):
            k = dc.rhs(u)
            k[2] = 2 * b3 * u[2] ** 2 / P
            return k
        for _ in range(n):
            k1 = rhs(v); k2 = rhs(v + 0.5 * h * k1); k3 = rhs(v + 0.5 * h * k2); k4 = rhs(v + h * k3)
            v = v + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        return v
    base = run(v0, t0, t1, -7.0)[4]
    va = list(v0)
    va[2] = 4 * math.pi / (4 * math.pi / v0[2] - 0.0009 / 0.1180 ** 2)        # alpha_s(M_Z) up by one standard error: 1/alpha down by the same amount at every scale
    d_as = run(va, t0, t1, -7.0)[4] - base
    out = []
    for mq in (1e6, 1e8, 1e10):
        mid = run(v0, t0, math.log(mq), -7.0)
        out.append(dict(m_Q=mq, dlam=run(mid, math.log(mq), t1, -7.0 + 2.0 / 3.0)[4] - base))
    return dict(mu0=float(fast.mus[i]), lam_base=float(base), dlam_alpha_s=float(d_as), rows=[dict(m_Q=o["m_Q"], dlam=float(o["dlam"]), in_sigma=float(o["dlam"] / d_as)) for o in out])


if __name__ == "__main__":
    L, G = [], {}
    A = o1()
    G["O1"] = all(abs(o["ratio"] - 1) <= 1e-3 for o in A)
    L += ["O1  dln(delta)/dln(mu): complex singlet (SMASH) and real singlet (arXiv:1505.07476), one loop"] + [f"    mu {o['mu']:.1e}: {o['complex']:+.6f}  {o['real']:+.6f}  ratio - 1 = {o['ratio'] - 1:+.1e}" for o in A] + [f"    -> {'PASS' if G['O1'] else 'FAIL'}", ""]
    pts = [(a, x, y) for a in (0.0, 1.0) for x in (0.1, 1.0) for y in (0.0, 0.005, 0.01, 0.02, 0.03)]
    with ProcessPoolExecutor(max_workers=10) as ex:
        B = list(ex.map(o2, pts))
    ref = {(o["alpha"], o["xi"]): o for o in B if o["y4"] == 0.0 and "err" not in o}
    L.append("O2  y4 = sum Y^4/(16 pi^2 lambda_sigma(m_rho)) in the running of the singlet quartic (O3: the same with 6 y^4 of the KSVZ quark)")
    L.append("    scale     xi   y4      jump     mu*        n_s      r        dn_s      dr/r     r over the low edge")
    a_ok, c_ok, b_val = True, True, None
    for o in B:
        nm = "Jordan  " if o["alpha"] == 0.0 else "Einstein"
        if "err" in o:
            L.append(f"    {nm}  {o['xi']:.1f}  {o['y4']:.3f}   failed: {o['err']}")
            if o["alpha"] == 1.0:
                a_ok = False
            continue
        z = ref.get((o["alpha"], o["xi"]))
        dn, dr = (o["n_s"] - z["n_s"], o["r"] / z["r"] - 1) if z else (float("nan"), float("nan"))
        inside = EDGE[0, 0] <= o["n_s"] <= EDGE[-1, 0]
        ratio = o["r"] / float(np.interp(o["n_s"], EDGE[:, 0], EDGE[:, 1])) if inside else float("nan")
        if o["alpha"] == 1.0 and o["y4"] > 0:
            a_ok &= abs(dn) <= 0.0005 and abs(dr) <= 0.03
        if o["alpha"] == 0.0 and o["xi"] == 0.1 and o["y4"] == 0.02:
            b_val = dr
        if o["y4"] > 0 and inside:
            c_ok &= ratio >= 0.85
        o.update(dn=dn, dr=dr, over_edge=ratio)
        L.append(f"    {nm}  {o['xi']:.1f}  {o['y4']:.3f}   {o['delta']:.4f}   {o['mustar']:.2e}   {o['n_s']:.4f}   {o['r']:.4f}   {dn:+.4f}   {dr:+.1%}   " + (f"{ratio:.2f}" if inside else "n_s outside the table"))
    G["O2a"], G["O2b"], G["O2c"] = bool(a_ok), bool(b_val is not None and abs(b_val) >= 0.05), bool(c_ok)
    L += [f"    O2a (Einstein scale unchanged) -> {'PASS' if G['O2a'] else 'FAIL'};  O2b (Jordan, xi 0.1, y4 0.02 moves r by 5 % or more: {('%+.1f%%' % (100 * b_val)) if b_val is not None else 'not computed'}) -> {'PASS' if G['O2b'] else 'FAIL'};  O2c (above 0.85 of the low edge) -> {'PASS' if G['O2c'] else 'FAIL'}",
          "    note: n_s and r here use SMASH's constant in N, as the numerical model of I-0004 does; the differences between rows do not depend on it at this precision", ""]
    D = o4()
    L += [f"O4  KSVZ quark in the strong coupling, one loop from {D['mu0']:.1e} GeV: lambda_H at 1e15 GeV is {D['lam_base']:+.5f}; one standard error of alpha_s (+0.0009) changes it by {D['dlam_alpha_s']:+.5f}"]
    L += [f"    quark mass {o['m_Q']:.0e} GeV: {o['dlam']:+.5f}, that is {o['in_sigma']:+.2f} standard errors of alpha_s" for o in D["rows"]]
    L += ["    (the top Yukawa at the starting scale is not re-matched for the shifted alpha_s; estimate only)", "", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in G.items())]
    print("\n".join(L))
    open("analysis/v06/ingredients_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, gates=G, o1=A, o2=B, o4=D), open("analysis/v06/ingredients.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
