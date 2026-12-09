# Plan of I-0008: the KSVZ quark in the running of the gauge couplings

Written and committed on 2026-12-09, before any script of this iteration exists. Task T-0019; question Q-0016.

## What is known, and what was seen

C-0045 (I-0006), a one-loop estimate started at 10^5 GeV: the quark's +2/3 in the coefficient of the strong coupling changes the Higgs quartic at 10^15 GeV by +0.00118, +0.00039, +0.00011
for a quark mass of 10^6, 10^8, 10^10 GeV, the same as raising alpha_s(M_Z) by 4.28, 1.42, 0.39 of its standard errors (0.0009). Nothing was propagated to mu*, n_s or r.
Seen elsewhere: the spread of the Jordan-scale numbers over the measured inputs (C-0031, the 297-point sample of the seal); near inputs where the Standard Model is almost stable V2 has no solution with a small jump (T-0018).

## Method, fixed

`related/dessert` is not changed. A wrapper (`analysis/v08/ksvz.py`) integrates dessert's `sm.beta` (three loops, variables g1^2, g2^2, g3^2, y_t^2, lambda_H in t = ln mu^2) with one-loop terms added above the quark mass m_Q:
d(g3^2)/dt += (2/3) g3^4/(16 pi^2) (one Dirac colour triplet), and, when the hypercharge is switched on, d(g1^2)/dt += (4/15) g1^4/(16 pi^2) (charge -1/3, as `beta2.py` assumes, GUT normalisation).
No matching correction at m_Q; the quark's two-loop terms and its Yukawa are left out (the Yukawa is the y4 of I-0007). The wrapper replaces the class `fastrun.Fast` for the calls of
`alpha_scan.point`, so the V2 root, the fixed point of the resident mass and the numerical model of n_s and r are the unchanged code of I-0004. Central inputs, f_A = 7 x 10^10 GeV.

Points: Jordan scale xi = 0.1 and 1; Einstein scale xi = 1. Quark masses 10^6, 10^8, 10^10 GeV, each with the strong term alone and with the hypercharge term too.
For the unit of comparison: the same three points with the unmodified engine at alpha_s = 0.1180 + 0.0009 and 0.1180 - 0.0009.

| gate | passes if |
| --- | --- |
| K0, the wrapper is the engine | with no quark the wrapper gives the jump within 10^-6, mu* within 0.1 % and n_s, r within 10^-5 and 0.01 % of `alpha_scan.point` at the three points |
| K1, normalisation | at the top mass, dessert's d(g3^2)/dt over g3^4/(16 pi^2) lies in [-7.6, -6.9] and d(g1^2)/dt over g1^4/(16 pi^2) in [4.0, 4.4], so that the added terms are in the units of the engine |
| K2, the estimate of C-0045 in the engine | the change of the Standard Model's Higgs quartic at 10^15 GeV (no resident) from the strong term is within a factor 1.5 of +0.00118, +0.00039, +0.00011 |
| K3, the Einstein scale | at the Einstein scale, xi = 1, no quark moves n_s by more than 0.0005 or r by more than 3 % |
| K4, the equivalence in alpha_s | at the Jordan scale, xi = 0.1, the change of r from the strong term divided by the change of r per standard error of alpha_s (half the difference of the two shifted runs) is within a factor 2 of 4.28, 1.42, 0.39 |

K4 is a prediction that can fail in two ways I can name: the map from alpha_s to r is not linear over four standard errors, or V2 has no small-jump solution once the quartic is raised that far (then the point is reported as such and K4 fails for it).

Reported, no gate: the jump, mu*, m_rho, n_s, r at every point; the hypercharge term's share; the changes set against the full range of the 297-point sample of the seal.

## What it decides

Q-0016, fixed now: the KSVZ quark is **an ingredient the Jordan-scale prediction needs** if for a quark at 10^8 GeV the change of r exceeds the change from one standard error of alpha_s; otherwise it is recorded as below the input errors.
If V2 loses its solution for the lighter quarks, that is recorded as a bound on the quark mass under V2, with the cut-off and inputs it holds for. The sealed file is not edited; a line is added to "Known after sealing".

## Rules

The script checks the SHA-256 of this file and is run once. A failed gate is recorded; a repair is a new plan file; at most two rounds.

## Reproduce

`python analysis/v08/ksvz.py`; `ksvz_output.txt`, `ksvz.json`.
