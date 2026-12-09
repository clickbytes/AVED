"""I-0007 (PLAN.md, frozen): the V2 root against the Yukawa term of the singlet quartic, on the whole admissible range of the jump.
Packages A (existence), C (the resident mass re-solved), B (masses of the right-handed neutrinos). Run once; --smoke checks y4 = 0 at one point."""
import hashlib
import json
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PLAN_SHA = "853ef6c819a246a2816820055244a78f673ee3c0455fd06cc0142894b9bd17a1"
sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v02")
sys.path.insert(0, "analysis/v03")
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import beta2  # noqa: E402
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
CENTRAL = (172.60, 125.13, 0.1180)
G = fr.extended_grid(300 * fr.MBAR)
CUTS = {"1": fr.MBAR, "30": 30 * fr.MBAR, "300": 300 * fr.MBAR}
Y4 = [round(0.0005 * i, 4) for i in range(25)] + [0.015, 0.020, 0.030]
POINTS = [(0.0, 0.1), (0.0, 1.0), (1.0, 0.1), (1.0, 1.0)]
SEEN = {0.001: 0.0824, 0.002: 0.0893, 0.003: 0.0967, 0.004: 0.1047, 0.006: 0.1222}
_FAST = None


def fast():
    global _FAST
    if _FAST is None:
        _FAST = fr.Fast(CENTRAL + (80.3625,), mus=G)
    return _FAST


def profile(m, jumps, loops, ls0, y4, sub=4):
    """lambda_H, delta and lambda_sigma at every grid node for every jump at once; nodes below m_rho are NaN in the last two."""
    F = fast()
    d = np.asarray(jumps, float)
    st = F.profiles(np.full(len(d), m), d)                     # (nodes, 5, n)
    mus = F.mus
    i0 = int(np.argmax(mus > m))
    lnmu = np.log(mus)
    lhs, ls = -np.sqrt(d * ls0), np.full(len(d), ls0)
    de, lsa = np.full((len(mus), len(d)), np.nan), np.full((len(mus), len(d)), np.nan)
    de[i0], lsa[i0] = d, ls0

    def f(s, a, b):
        return (beta2.beta_lam_Hsigma(s[0], s[1], s[2], s[3], s[4], a, b, loops=loops),
                beta2.beta_lam_sigma(s[0], s[1], s[2], s[3], s[4], a, b, loops=loops) - y4 * ls0)
    with np.errstate(all="ignore"):
        for i in range(i0, len(mus) - 1):
            a, b = st[i], st[i + 1]
            h = (lnmu[i + 1] - lnmu[i]) / sub
            for k in range(sub):
                s0, s1, s2 = (a + (b - a) * (k + c) / sub for c in (0.0, 0.5, 1.0))
                k1 = f(s0, lhs, ls)
                k2 = f(s1, lhs + h / 2 * k1[0], ls + h / 2 * k1[1])
                k3 = f(s1, lhs + h / 2 * k2[0], ls + h / 2 * k2[1])
                k4 = f(s2, lhs + h * k3[0], ls + h * k3[1])
                lhs = lhs + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
                ls = ls + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            de[i + 1], lsa[i + 1] = lhs ** 2 / ls, ls
    return st[:, 4, :], de, lsa, i0


def vmin(lH, de, lsa, i0, cut):
    """v, admissibility, node of the minimum, lambda_H and lambda_sigma at the cut-off, the largest lambda_H below it; one entry per jump."""
    mus = fast().mus
    k1 = int(np.searchsorted(mus, cut * (1 + 1e-12), side="right"))
    a, b, c = lH[i0:k1], de[i0:k1], lsa[i0:k1]
    adm = np.all(np.isfinite(a) & np.isfinite(b) & np.isfinite(c) & (c > 0), axis=0)
    val = np.where(adm[None, :], a - b, np.nan)
    k = np.argmin(np.where(np.isfinite(val), val, np.inf), axis=0)
    cols = np.arange(val.shape[1])
    return val[k, cols], adm, mus[i0 + k], a[-1], c[-1], np.max(np.where(np.isfinite(a), a, np.inf), axis=0)


def scan(m, ls0, loops, y4, step=0.002, sub=4):
    """For each cut-off: the root if any, and what v does where there is none."""
    jumps = np.arange(0.012, 0.300 + 1e-9, step)
    P = profile(m, jumps, loops, ls0, y4, sub)
    out = {}
    for name, cut in CUTS.items():
        v, adm, *_ = vmin(*P, cut)
        s = [j for j in range(len(jumps) - 1) if adm[j] and adm[j + 1] and np.sign(v[j]) != np.sign(v[j + 1])]
        na = int(adm.sum())
        o = dict(admissible=na, largest_admissible=float(jumps[adm][-1]) if na else None)
        if s:
            lo, hi = jumps[s[0]], jumps[s[0] + 1]
            for _ in range(5):
                jj = np.linspace(lo, hi, 21)
                vv, aa, mk, lt, lst, lmx = vmin(*profile(m, jj, loops, ls0, y4, sub), cut)
                t = [j for j in range(20) if aa[j] and aa[j + 1] and np.sign(vv[j]) != np.sign(vv[j + 1])][0]
                lo, hi = jj[t], jj[t + 1]
            w = vv[t] / (vv[t] - vv[t + 1])
            o.update(root=float(lo + w * (hi - lo)), mustar=float(mk[t]), lamH_cut=float(lt[t]), lamH_max=float(lmx[t]), ls_ratio_cut=float(lst[t] / ls0),
                     rising=bool(v[s[0]] < v[s[0] + 1]), roots=len(s))
        elif na:
            va = v[adm]
            i = int(np.argmax(va))
            o.update(root=None, vmax=float(va[i]), vmax_at=float(jumps[adm][i]), rank_from_top=int(na - 1 - i), all_negative=bool(np.all(va < 0)),
                     v_first=float(va[0]))
        else:
            o.update(root=None, vmax=None)
        out[name] = o
    return out


def task(a):
    kind, alpha, xi, m, ls0, loops, y4, step, sub = a
    return dict(kind=kind, alpha=alpha, xi=xi, loops=loops, y4=y4, cuts=scan(m, ls0, loops, y4, step, sub))


def sky(m, ls0, xi, alpha, y4, fa=7e10):
    """n_s, r and the singlet quartic the amplitude asks for, on the one-loop profile at the V2 root (headline cut-off)."""
    o = scan(m, ls0, 1, y4)["300"]
    if o["root"] is None:
        return None
    lH, de, lsa, i0 = profile(m, [o["root"]], 1, ls0, y4)
    mus = fast().mus
    x = np.log(mus)
    crit, lsr = 1 - de[:, 0] / lH[:, 0], lsa[:, 0] / ls0
    val = np.where(np.isfinite(crit * lsr), crit * lsr, 1.0)
    val[:i0] = 1.0
    cs = CubicSpline(x, val)
    q = al.model_alpha(xi, lambda mu: cs(np.clip(np.log(mu), x[0], x[-1])), alpha)
    return None if q is None else dict(n_s=q["n_s"], r=q["r"], lam0=q["lam0"], jump=o["root"], m_new=math.sqrt(2 * q["lam0"]) * fa)


def resolve(a):
    """Package C: the fixed point m_rho = sqrt(2 lambda_0) f_A with the Yukawa term in the profile."""
    xi, y4, m0 = a
    kept = sky(m0, m0 ** 2 / (2 * 7e10 ** 2), xi, 0.0, y4)
    base = sky(m0, m0 ** 2 / (2 * 7e10 ** 2), xi, 0.0, 0.0)
    m, q, steps = m0, None, 0
    for steps in range(1, 41):
        q = sky(m, m ** 2 / (2 * 7e10 ** 2), xi, 0.0, y4)
        if q is None:
            break
        if abs(math.log(q["m_new"] / m)) < 1e-3:
            break
        m = q["m_new"]
    return dict(xi=xi, y4=y4, m0=m0, base=base, kept=kept, solved=q, m_solved=m, steps=steps)


def fixed(a):
    alpha, xi, fa = a
    _, _, q = al.point((alpha, xi), fa=fa)
    return dict(alpha=alpha, xi=xi, fa=fa, m_rho=q["m_rho"], ls0=q["m_rho"] ** 2 / (2 * fa ** 2), n_s=q["n_s"], r=q["r"])


def g(x):
    return math.sqrt(x) * (1 / (1 - x) + 1 - (1 + x) * math.log((1 + x) / x))


def m1(y4, m, fa, weight):
    return (2 * math.pi ** 2 * y4 * m ** 2 * fa ** 2 / weight) ** 0.25


def ymax(rows, cut):
    """Largest y4 of the grid with a root such that every smaller one has a root."""
    best = None
    for o in sorted(rows, key=lambda o: o["y4"]):
        if o["cuts"][cut]["root"] is None:
            break
        best = o
    return best


if __name__ == "__main__":
    if "--smoke" in sys.argv:
        f0 = fixed((0.0, 0.1, 7e10))
        print(f0, scan(f0["m_rho"], f0["ls0"], 1, 0.0)["300"])
        sys.exit(0)
    assert hashlib.sha256(open("analysis/v07/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
    with ProcessPoolExecutor(max_workers=12) as ex:
        FP = list(ex.map(fixed, [(a, x, 7e10) for a, x in POINTS] + [(a, x, fa) for a, x in ((0.0, 0.1), (1.0, 1.0)) for fa in (3e10, 1.2e11)]))
        fp = {(o["alpha"], o["xi"], o["fa"]): o for o in FP}
        T = [("main", a, x, fp[(a, x, 7e10)]["m_rho"], fp[(a, x, 7e10)]["ls0"], lp, y, 0.002, 4) for a, x in POINTS for lp in (1, 2) for y in Y4]
        T += [("fine", a, x, fp[(a, x, 7e10)]["m_rho"], fp[(a, x, 7e10)]["ls0"], 1, y, 0.001, 8) for a, x in POINTS for y in Y4]
        T += [(f"fa{fa:.1e}", a, x, fp[(a, x, fa)]["m_rho"], fp[(a, x, fa)]["ls0"], 1, y, 0.002, 4) for a, x in ((0.0, 0.1), (1.0, 1.0)) for fa in (3e10, 1.2e11) for y in Y4]
        R = list(ex.map(task, T, chunksize=4))
        CR = list(ex.map(resolve, [(x, y, fp[(0.0, x, 7e10)]["m_rho"]) for x in (0.1, 1.0) for y in (0.002, 0.004)]))
    sel = lambda kind, a, x, lp: [o for o in R if o["kind"] == kind and o["alpha"] == a and o["xi"] == x and o["loops"] == lp]  # noqa: E731
    nm = lambda a: "Jordan  " if a == 0.0 else "Einstein"  # noqa: E731
    L, GATE = [], {}

    # --- A
    L.append("A   y4_max: the largest y4 with a V2 root on the whole admissible range of the jump (grid step 0.0005 to 0.012, then 0.015, 0.02, 0.03)")
    L.append("    scale     xi   loops  cut-off  y4_max  jump     mu*       lamH(cut)  lamH max  ls(cut)/ls  | first y4 without a root: admissible jumps up to, max v, at jump, rank from the top, all v < 0")
    A2, A3, table = True, True, {}
    for a, x in POINTS:
        for lp in (1, 2):
            rows = sel("main", a, x, lp)
            ys = {}
            for cut in CUTS:
                b = ymax(rows, cut)
                ys[cut] = b["y4"] if b else None
                table[(a, x, lp, cut)] = b
                nxt = [o for o in sorted(rows, key=lambda o: o["y4"]) if b is None or o["y4"] > b["y4"]]
                tail = "none on the grid"
                if nxt:
                    c = nxt[0]["cuts"][cut]
                    if c.get("vmax") is None:
                        tail = f"y4 {nxt[0]['y4']:.4f}: no admissible jump"
                        A2 = False
                    else:
                        tail = f"y4 {nxt[0]['y4']:.4f}: {c['largest_admissible']:.3f}, {c['vmax']:+.4f}, {c['vmax_at']:.3f}, {c['rank_from_top']}, {c['all_negative']}"
                        A2 &= c["all_negative"] and c["rank_from_top"] <= 1
                if b:
                    c = b["cuts"][cut]
                    L.append(f"    {nm(a)}  {x:.1f}  {lp}      {cut:>3}      {b['y4']:.4f}  {c['root']:.4f}   {c['mustar']:.2e}  {c['lamH_cut']:8.3f}  {c['lamH_max']:8.3f}  {c['ls_ratio_cut']:8.3f}    | {tail}")
                else:
                    L.append(f"    {nm(a)}  {x:.1f}  {lp}      {cut:>3}      none                                                          | {tail}")
            A3 &= all(v is not None for v in ys.values()) and ys["1"] >= ys["30"] >= ys["300"]
    j = {o["y4"]: o["cuts"]["300"]["root"] for o in sel("main", 0.0, 0.1, 1)}
    GATE["A0"] = bool(all(j.get(y) is not None and abs(j[y] - d) <= 2e-4 for y, d in SEEN.items()))
    L.append("    A0  roots at Jordan, xi 0.1, one loop, 300: " + ", ".join(f"y4 {y}: {j[y]:.4f} (seen {d:.4f})" if j.get(y) is not None else f"y4 {y}: none" for y, d in SEEN.items()) + f" -> {'PASS' if GATE['A0'] else 'FAIL'}")
    a1, rows1 = True, []
    for a, x in POINTS:
        b, c = table[(a, x, 1, "300")], ymax(sel("fine", a, x, 1), "300")
        same = [o for o in sel("fine", a, x, 1) if b and o["y4"] == b["y4"]]
        dj = abs(same[0]["cuts"]["300"]["root"] - b["cuts"]["300"]["root"]) if same and same[0]["cuts"]["300"]["root"] is not None else float("nan")
        ok = bool(b and c and abs(b["y4"] - c["y4"]) <= 0.0005 + 1e-12 and dj < 1e-3)
        a1 &= ok
        rows1.append(f"{nm(a).strip()} {x}: {b['y4'] if b else None} / {c['y4'] if c else None}, root moves {dj:.1e}")
    GATE["A1"], GATE["A2"], GATE["A3"] = bool(a1), bool(A2), bool(A3)
    L.append("    A1  y4_max coarse / fine (jump step 0.001, twice the substeps): " + "; ".join(rows1) + f" -> {'PASS' if a1 else 'FAIL'}")
    L.append(f"    A2  where the roots end, v is negative at every admissible jump and largest at one of the two largest -> {'PASS' if A2 else 'FAIL'}")
    L.append(f"    A3  y4_max does not rise with the cut-off -> {'PASS' if A3 else 'FAIL'}")
    L.append("    y4_max with lambda_H below 1 up to the cut-off at the root (one loop): " + "; ".join(
        f"{nm(a).strip()} {x} at {cut}: " + str(max([o["y4"] for o in sel("main", a, x, 1) if o["cuts"][cut]["root"] is not None and o["cuts"][cut]["lamH_max"] < 1 and o["y4"] <= (table[(a, x, 1, cut)] or {"y4": -1})["y4"]], default=None))
        for a, x in POINTS for cut in CUTS))
    L.append("    the root against y4 (one loop, 300): " + "; ".join(f"{nm(a).strip()} {x}: " + " ".join(f"{o['cuts']['300']['root']:.3f}" for o in sorted(sel("main", a, x, 1), key=lambda o: o["y4"]) if o["cuts"]["300"]["root"] is not None) for a, x in POINTS))
    L.append("")

    # --- C
    L.append("C   the resident mass re-solved with the Yukawa term (Jordan scale, one loop, 300)")
    c1 = True
    for o in CR:
        b, k, s = o["base"], o["kept"], o["solved"]
        if not (b and k and s):
            L.append(f"    xi {o['xi']:.1f}  y4 {o['y4']:.3f}: not computed"); c1 = False; continue
        fk, fs = k["r"] / b["r"] - 1, s["r"] / b["r"] - 1
        ok = (1 / 1.5 <= fs / fk <= 1.5) and abs(s["n_s"] - k["n_s"]) <= 0.0005
        c1 &= bool(ok)
        o.update(fall_kept=fk, fall_solved=fs)
        L.append(f"    xi {o['xi']:.1f}  y4 {o['y4']:.3f}: m_rho {o['m0']:.3e} -> {o['m_solved']:.3e} ({o['steps']} steps); r falls {fk:+.1%} kept, {fs:+.1%} solved (ratio {fs / fk:.2f}); n_s {k['n_s']:.4f} kept, {s['n_s']:.4f} solved; jump {k['jump']:.4f} -> {s['jump']:.4f}")
    GATE["C1"] = bool(c1)
    L += [f"    C1 -> {'PASS' if c1 else 'FAIL'}", ""]

    # --- B
    MP = fr.MBAR
    ls, fa = 1e-9, 1e11
    mr = math.sqrt(2 * ls) * fa
    ys = 1 / math.log(30 * MP / mr)
    ch, cd = (m1(ys, mr, fa, w) / (ls ** 0.25 * fa) for w in (163, 3))
    GATE["B0"] = bool(abs(ch / 0.3 - 1) <= 0.1 and abs(cd / 0.8 - 1) <= 0.1)
    gr = g(0.96) / g(9)
    GATE["B1"] = bool(abs(abs(gr) / 50 - 1) <= 0.2)
    L.append(f"B   B0  SMASH's coefficients from the identity: {ch:.3f} (printed 0.3), {cd:.3f} (printed 0.8) -> {'PASS' if GATE['B0'] else 'FAIL'};  B1  g(0.96)/g(9) = {gr:.1f} (printed: 50 times) -> {'PASS' if GATE['B1'] else 'FAIL'}")
    L.append("    scale     xi   f_A       m_rho      lambda_sigma  cut-off  y4_max (V2)  y4 (SMASH)  | M_1 max, GeV: V2 hier.  V2 degen.  SMASH hier.  SMASH degen. | 5e8 over V2: hier.  degen.  x needed")
    B = []

    def degeneracy(E):
        if E <= 1:
            return None
        return brentq(lambda x: abs(g(x)) - E * abs(g(9)), 1.0 + 1e-9, 9.0)
    for kind, pts, cuts in [("main", [(a, x, 7e10) for a, x in POINTS], list(CUTS))] + [(f"fa{f:.1e}", [(a, x, f) for a, x in ((0.0, 0.1), (1.0, 1.0))], ["300"]) for f in (3e10, 1.2e11)]:
        for a, x, f in pts:
            p = fp[(a, x, f)]
            for cut in cuts:
                b = ymax(sel(kind, a, x, 1), cut)
                if b is None:
                    L.append(f"    {nm(a)}  {x:.1f}  {f:.1e}  no root at any y4"); continue
                ysm = 1 / math.log(30 * MP / p["m_rho"])
                mh, md, sh, sd = m1(b["y4"], p["m_rho"], f, 163), m1(b["y4"], p["m_rho"], f, 3), m1(ysm, p["m_rho"], f, 163), m1(ysm, p["m_rho"], f, 3)
                xd = degeneracy(5e8 / md)
                B.append(dict(alpha=a, xi=x, fa=f, cut=cut, m_rho=p["m_rho"], ls0=p["ls0"], y4_max=b["y4"], y4_smash=ysm, M1_hier=mh, M1_degen=md, M1_smash_hier=sh, M1_smash_degen=sd, x_needed=xd))
                L.append(f"    {nm(a)}  {x:.1f}  {f:.1e}  {p['m_rho']:.3e}  {p['ls0']:.2e}      {cut:>3}      {b['y4']:.4f}       {ysm:.4f}      | {mh:.2e}  {md:.2e}  {sh:.2e}  {sd:.2e} | {5e8 / mh:6.1f}  {5e8 / md:6.1f}  " + (f"{xd:.3f}" if xd else "none needed"))
    L += ["", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in GATE.items())]
    open("analysis/v07/yukawa_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, gates=GATE, fixed_points=FP, scans=R, resolved=CR, masses=B, smash=dict(hier=ch, degen=cd, g_ratio=gr)),
              open("analysis/v07/yukawa.json", "w", encoding="utf-8", newline="\n"), indent=1)
    print("\n".join(L))
