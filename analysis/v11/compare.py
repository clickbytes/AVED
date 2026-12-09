"""I-0011 (Q-0019): the two frame branches against the data sets read in the papers, and the kill lines.

Reads analysis/v11/grid.json (written by grid.py). The rule of comparison is the one fixed in the prediction of I-0011
(committed b57b9e1); the script asserts the SHA-256 of that text. Summary-level likelihoods: a Gaussian in n_s per data set,
BICEP/Keck as a half-Gaussian at zero whose 95 % point is 0.036; the correlation between n_s and r in the data is ignored.

Run once: python analysis/v11/compare.py. Writes analysis/v11/compare_output.txt and compare.json."""
import hashlib
import json
import re

PRED_SHA = "f2e05dab0d5b03d7376c0b7abe41bd51b19cf82399daf795bca9eefa756298ad"
_t = open("iterations/I-0011.md", encoding="utf-8").read()
_m = re.search(r"## Prediction, written before the result\n(.*?)\n## Method", _t, re.S)
assert hashlib.sha256(_m.group(1).encode()).hexdigest() == PRED_SHA, "the prediction changed after it was committed"

SR = 0.036 / 1.959964          # width of the half-Gaussian whose 95 % point is 0.036 (arXiv:2110.00483, abstract)
# (label, mean, sigma, BAO, source as read)
DATA = [("Planck PR3", 0.9649, 0.0044, "none", "arXiv:2512.05108 Table 3"),
        ("P-ACT", 0.9709, 0.0038, "none", "arXiv:2503.14452 sec. VIII"),
        ("CMB-SPA", 0.9693, 0.0029, "none", "arXiv:2512.05108 Table 1"),
        ("P-ACT-LB", 0.9740, 0.0030, "DESI DR1", "arXiv:2503.14452 abstract, sec. I"),
        # added AFTER the prediction (found when the prediction's statement that 2503.14454 prints no n_s was checked): section "Fig. 59" text
        ("P-ACT-LB2 (DESI DR2) [added after the prediction]", 0.9752, 0.0030, "DESI DR2", "arXiv:2503.14454 text of Fig. 59, quoting L25"),
        ("CMB-SPA + DESI", 0.9737, 0.0025, "DESI DR2", "arXiv:2512.05108 Table 1"),
        ("CMB-SPA + lensing + DESI", 0.9730, 0.0026, "DESI DR2", "arXiv:2512.05108 Table 2")]
# values of the task prompt that were not found in the papers: a sensitivity check only, not a result
UNVERIFIED = [("prompt: 'P-ACT-LB + DESI'", 0.9743, 0.0034), ("prompt: 'CMB alone'", 0.9684, 0.0030)]


def dist(rng, m):
    return max(rng[0] - m, m - rng[1], 0.0)


if __name__ == "__main__":
    G = json.load(open("analysis/v11/grid.json", encoding="utf-8"))
    P = [o for o in G["points"] if "err" not in o]
    assert len(P) == 44 and G["method_check"], "grid.py did not pass its own check"
    B = {"Jordan": 0.0, "Einstein": 1.0}
    sub = lambda a, c=None: [o for o in P if o["alpha"] == a and (c is None or o["c0"] == c)]          # noqa: E731
    rng = lambda pts, k: (min(o[k] for o in pts), max(o[k] for o in pts))                              # noqa: E731
    R = {n: dict(n_s=rng(sub(a), "n_s"), r=rng(sub(a), "r"), by_c0={c: dict(n_s=rng(sub(a, c), "n_s"), r=rng(sub(a, c), "r")) for c in G["c0"]}) for n, a in B.items()}
    L = ["Ranges over xi = 0.03 to 1 (11 values), central inputs", ""]
    for n in B:
        L.append(f"{n:9s} union of both c0: n_s {R[n]['n_s'][0]:.4f} to {R[n]['n_s'][1]:.4f}, r {R[n]['r'][0]:.4f} to {R[n]['r'][1]:.4f}")
        for c in G["c0"]:
            b = R[n]["by_c0"][c]
            L.append(f"          c0 = {c}: n_s {b['n_s'][0]:.4f} to {b['n_s'][1]:.4f}, r {b['r'][0]:.4f} to {b['r'][1]:.4f}")
    dn = max(abs(a["n_s"] - b["n_s"]) for a in sub(0.0, 0.0204) + sub(1.0, 0.0204) for b in sub(a["alpha"], 0.0222) if b["xi"] == a["xi"])
    dr = {n: [b["r"] / a["r"] - 1 for a in sub(B[n], 0.0204) for b in sub(B[n], 0.0222) if b["xi"] == a["xi"]] for n in B}
    L += ["", f"c0 band, pointwise (0.0222 against 0.0204): largest |dn_s| {dn:.5f}; r changes by " + "; ".join(f"{n} {min(v):+.2%} to {max(v):+.2%}" for n, v in dr.items()), ""]

    # 1. n_s alone, sigma to the nearest point of each branch's range
    L += ["n_s alone: distance from the data mean to the nearest point of the branch's n_s range, in data sigma (0.0 = inside)",
          "data set                     n_s +- sigma       BAO       Jordan   Einstein   (c0 = 0.0204: J, E | c0 = 0.0222: J, E)"]
    T = []
    for lab, m, s, bao, src in DATA:
        row = dict(label=lab, mean=m, sigma=s, bao=bao, source=src)
        for n in B:
            row[n] = dist(R[n]["n_s"], m) / s
            for c in G["c0"]:
                row[f"{n}_{c}"] = dist(R[n]["by_c0"][c]["n_s"], m) / s
        T.append(row)
        L.append(f"{lab:28s} {m:.4f} +- {s:.4f}  {bao:9s} {row['Jordan']:5.2f}    {row['Einstein']:5.2f}      ({row['Jordan_0.0204']:.2f}, {row['Einstein_0.0204']:.2f} | {row['Jordan_0.0222']:.2f}, {row['Einstein_0.0222']:.2f})")

    # 2. joint reading: chi2 = ((n_s - m)/s)^2 + (r / SR)^2, best point over xi (and over c0, the theory band)
    L += ["", f"joint reading (n_s Gaussian + BICEP/Keck half-Gaussian, width {SR:.5f}): best chi2 over xi, for each c0; Delta = Einstein best - Jordan best",
          "data set                     c0      Jordan best (xi, n_s, r, chi2)        Einstein best (xi, n_s, r, chi2)       Delta"]
    J = []
    for lab, m, s, bao, src in DATA:
        for c in G["c0"]:
            ch = lambda o: ((o["n_s"] - m) / s) ** 2 + (o["r"] / SR) ** 2                               # noqa: E731
            bj, be = min(sub(0.0, c), key=ch), min(sub(1.0, c), key=ch)
            d = ch(be) - ch(bj)
            J.append(dict(label=lab, c0=c, jordan=dict(xi=bj["xi"], n_s=bj["n_s"], r=bj["r"], chi2=ch(bj)), einstein=dict(xi=be["xi"], n_s=be["n_s"], r=be["r"], chi2=ch(be)), delta=d))
            L.append(f"{lab:28s} {c}  {bj['xi']:.3f} {bj['n_s']:.4f} {bj['r']:.4f} {ch(bj):6.2f}    {be['xi']:.3f} {be['n_s']:.4f} {be['r']:.4f} {ch(be):6.2f}   {d:+6.2f}")
    L.append("beyond (|Delta| > 4): " + "; ".join(f"{j['label']} c0={j['c0']}: " + ("Einstein beyond Jordan" if j["delta"] > 4 else "Jordan beyond Einstein" if j["delta"] < -4 else "neither") for j in J))

    # 3. kill lines
    nE, nJ = R["Einstein"]["n_s"], R["Jordan"]["n_s"]
    rE, rJ = R["Einstein"]["r"], R["Jordan"]["r"]
    K = []
    L += ["", "kill lines in n_s (measured n_s with error sigma, k sigma from the nearest point of the branch's range)",
          "sigma    k   Einstein killed above   Jordan killed below   Jordan killed above"]
    for s in (0.0025, 0.0030):
        for k in (2, 3):
            row = dict(sigma=s, k=k, einstein_above=nE[1] + k * s, jordan_below=nJ[0] - k * s, jordan_above=nJ[1] + k * s)
            K.append(row)
            L.append(f"{s:.4f}  {k}   {row['einstein_above']:.4f}                {row['jordan_below']:.4f}              {row['jordan_above']:.4f}")
    L += ["", "kill lines in r",
          f"Jordan: smallest r of the branch {rJ[0]:.4f} (c0 = 0.0204: {R['Jordan']['by_c0'][0.0204]['r'][0]:.4f}; c0 = 0.0222: {R['Jordan']['by_c0'][0.0222]['r'][0]:.4f}); largest {rJ[1]:.4f}. Killed by a 95 % upper limit below {rJ[0]:.4f}.",
          f"          The present limit r < 0.036 (arXiv:2110.00483) is above the largest Jordan r ({rJ[1]:.4f}): it kills nothing.",
          f"Einstein: largest r {rE[1]:.4f}, smallest {rE[0]:.4f}. Killed by a measured r whose lower k-sigma edge is above {rE[1]:.4f}: r_hat > {rE[1]:.4f} + k sigma_r;"]
    for sr in (0.003, 0.002):
        L.append(f"          sigma(r) = {sr}: r_hat above {rE[1] + 2 * sr:.4f} (k = 2), {rE[1] + 3 * sr:.4f} (k = 3). (0.003 is the Simons Observatory target as quoted in the seal, source not read here.)")
    L.append("          A null result in r never kills Einstein: its smallest r is %.4f." % rE[0])

    # 4. does a set cross the Einstein line, with and without DESI
    L += ["", "the Einstein n_s line at k = 3 for each data set's own sigma, and whether the data mean is above it (killed) or not:"]
    X = []
    for lab, m, s, bao, src in DATA:
        line = nE[1] + 3 * s
        X.append(dict(label=lab, bao=bao, line_k3=line, mean=m, killed_k3=bool(m > line), sigma_distance=dist(nE, m) / s))
        L.append(f"{lab:28s} BAO {bao:9s} line {line:.4f}, mean {m:.4f}: {'KILLED (' if m > line else 'not killed ('}{dist(nE, m) / s:.2f} sigma)")
    pair = [t for t in T if t["label"] in ("CMB-SPA", "CMB-SPA + DESI")]
    L.append(f"the pair of one paper (arXiv:2512.05108, Table 1): adding DESI DR2 moves n_s by {pair[1]['mean'] - pair[0]['mean']:+.4f} and the Einstein distance from {pair[0]['Einstein']:.2f} to {pair[1]['Einstein']:.2f} sigma")

    # 5. sensitivity: the two values of the task prompt that were not found in the papers
    L += ["", "sensitivity only (values of the task prompt, NOT found in the papers; no result rests on them): Einstein / Jordan distance in sigma"]
    for lab, m, s in UNVERIFIED:
        L.append(f"{lab:28s} {m:.4f} +- {s:.4f}   Einstein {dist(nE, m) / s:.2f}   Jordan {dist(nJ, m) / s:.2f}")
    print("\n".join(L))
    open("analysis/v11/compare_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(prediction_sha256=PRED_SHA, sr=SR, ranges=R, c0_band=dict(max_dn=dn, dr=dr), n_s_alone=T, joint=J, kill_lines_n_s=K, einstein_line_by_set=X), open("analysis/v11/compare.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
