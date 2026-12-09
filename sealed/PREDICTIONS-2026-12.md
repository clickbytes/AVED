# Sealed predictions of the V2 valley for the spectral index and the tensor ratio (December 2026)

Written by `analysis/v06/seal.py` from result files of this repository; the file behind each number is named. Sealed on 2026-12-09, before any measurement of r
below the present limit. The SHA-256 of this file and the commit that added it are in `sealed/README.md`. Not published outside the repository.

## What is assumed

SMASH with inflation along the mixed Higgs-singlet valley (negative portal); the criterion V2 (the valley quartic lambda_H - delta has a zero minimum above the
resident's mass), which fixes the portal jump; the single-field slow-roll description of the valley; a non-minimal coupling xi between 0.03 and 1; the number of
e-folds from radiation domination after inflation with the constant corrected by -0.525 (`analysis/v06/grid.json`); central inputs M_t = 172.60, M_h = 125.13,
alpha_s = 0.1180 unless said otherwise. One quantity is not fixed by any calculation in the model: the share of the running of the quartic that the inflaton
feels, written as the scale mu = phi/Omega^alpha with alpha = 1 (none, the Einstein scale) to alpha = 0 (all, the Jordan scale).

## 1. The Einstein scale (alpha = 1)

n_s between 0.9644 and 0.9653 for every xi; r from 0.0209 at xi = 0.03 to 0.0040 at xi = 1 (`analysis/v06/grid.json`).
The running does not reach the sky: the inputs, the portal and the axion scale leave these numbers unchanged (claim C-0022), and so do the neutrino Yukawas
(largest change with the Yukawas: 0.0000 in n_s, 0.2% in r; `analysis/v06/ingredients_r2.json`).

## 2. The Jordan scale (alpha = 0), central inputs, no Yukawas

| xi | n_s | r |
| --- | --- | --- |
| 0.030 | 0.9702 | 0.0345 |
| 0.043 | 0.9724 | 0.0304 |
| 0.060 | 0.9747 | 0.0280 |
| 0.086 | 0.9770 | 0.0264 |
| 0.122 | 0.9791 | 0.0259 |
| 0.173 | 0.9810 | 0.0260 |
| 0.246 | 0.9825 | 0.0264 |
| 0.349 | 0.9837 | 0.0270 |
| 0.496 | 0.9845 | 0.0276 |
| 0.704 | 0.9851 | 0.0285 |
| 1.000 | 0.9855 | 0.0289 |

(`analysis/v06/grid.json`.)

## 3. Between the two: the wedge

Every share between none and all, and every xi from 0.03 to 1, gives a point between the Einstein line, the Jordan line and the low edge, which is the line xi = 1:

| alpha at xi = 1 | n_s | r |
| --- | --- | --- |
| 1.0 | 0.9653 | 0.0040 |
| 0.9 | 0.9706 | 0.0056 |
| 0.8 | 0.9748 | 0.0075 |
| 0.7 | 0.9781 | 0.0097 |
| 0.6 | 0.9805 | 0.0119 |
| 0.5 | 0.9823 | 0.0146 |
| 0.4 | 0.9836 | 0.0172 |
| 0.3 | 0.9845 | 0.0202 |
| 0.2 | 0.9851 | 0.0229 |
| 0.1 | 0.9854 | 0.0257 |
| 0.0 | 0.9855 | 0.0289 |

Largest n_s on the grid: 0.9855. The whole grid (11 shares by 11 values of xi) is `analysis/v06/grid.json`, key `new`.

## 4. What widens it

- The measured inputs. On 297 points with M_t, M_h and alpha_s drawn from their errors, xi log-uniform in 0.03 to 1 and any share (`analysis/v04/gates_d.json`, computed with
  the uncorrected constant, which puts n_s about 0.0003 higher): n_s from 0.9648 to 0.9857; r from 0.0043 to 0.0617;
  11 points (3.7%) have r above 0.036. The upper side of the wedge in r is therefore not a limit. The low edge holds: the smallest r over the edge is 0.996
  (edge as tabulated in `analysis/v04/gates_d.py`, uncorrected constant).
- The Yukawa couplings of the right-handed neutrinos (and of the KSVZ quark) in the running of the singlet quartic, y4 = sum Y^4/(16 pi^2 lambda_sigma): at the Jordan
  scale r falls by 1.9% at y4 = 0.001 up to 11.0% at y4 = 0.006, and n_s moves by at most 0.0007; the points stay at or above
  0.97 of the low edge. Beyond y4 = 0.004, 0.006, 0.007 (by point) the V2 solver finds no root in its bracket (`analysis/v06/ingredients_r2.json`).
- The KSVZ quark in the running of the strong coupling: a one-loop estimate equal to +0.4 standard errors of alpha_s for a quark at 1e+10 GeV and +4.3 for
  1e+06 GeV (`analysis/v06/ingredients.json`). It is not propagated to n_s and r here; for a light quark the spread from the inputs above understates the true one.
- Not included: the valley in two fields, corrections beyond slow roll, running of xi, gravity in the running above the Planck mass.

## 5. What would refute it

1. A measured point below the low edge of section 3 by more than its errors, for example r below 0.0124 together with n_s at or above 0.9823:
   then no share and no xi up to 1 gives it (xi above 1 would, and is outside what is sealed).
2. n_s above 0.986: no point of the grid or of the 297-point sample reaches it (largest 0.9857).
3. For the Einstein-scale version alone: n_s outside 0.9634 to 0.9663 (its range widened by 0.001), or r outside 0.0036 to 0.0230.
4. V2 itself does not depend on the share: it is refuted by inputs for which no jump gives a zero minimum, or by a measured portal or resident mass off the fixed point.

## 6. Against the data of today (summary level)

n_s as a Gaussian per data set; r from BICEP/Keck in two constructions that bracket the published likelihood (`analysis/v06/data.json`, `data_r2.json`). Statements that hold under both:

| data set | n_s | Einstein end, n_s alone | Einstein end beyond Delta chi2 = 4 | Jordan scale: window of xi |
| --- | --- | --- | --- | --- |
| Planck 2018 | 0.9649 +- 0.0042 | 0.0 to 0.1 sigma | no | none |
| P-ACT | 0.9709 +- 0.0038 | 1.5 to 1.7 sigma | no | 0.030 to 0.060 |
| P-ACT-LB | 0.974 +- 0.003 | 2.9 to 3.2 sigma | yes | 0.043 to 0.086 |
| P-ACT-LB, DESI DR2 | 0.9752 +- 0.003 | 3.3 to 3.6 sigma | yes | 0.043 to 0.122 |
| CMB-SPA + DESI | 0.9726 +- 0.0028 | 2.6 to 2.9 sigma | yes | 0.043 to 0.060 |

## 7. Which measurement decides what

At xi = 0.060 the two ends differ in r by 0.0156 (Jordan 0.0280, Einstein 0.0124); the Einstein end at xi = 1 has 0.0040.

| experiment | error on r | source | what it decides |
| --- | --- | --- | --- |
| BICEP/Keck 2018 | 0.009 | arXiv:2110.00483 | nothing yet: at equal xi the two ends are 1.7 of its errors apart |
| Simons Observatory | 0.003 (target) | arXiv:1808.07445 | a full share against none at xi near 0.06: 5.2 errors; with n_s, r then measures the share and xi (section 3) |
| LiteBIRD | below 0.001 (as quoted in arXiv:2305.16208; not read in its own source) | secondary | the low edge itself: r of 0.004 to 0.008 at xi = 1 |
| a tighter n_s (ACT, SPT, Simons Observatory) | 0.003 today | arXiv:2503.14452, 2506.20707 | the Einstein end, which needs n_s near 0.965 |

A measured pair (n_s, r) inside the wedge gives the share and xi by the grid; it does not test V2 against other models with a running quartic.
