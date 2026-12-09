# Addendum to the sealed predictions of December 2026: the neutrino Yukawas

Written on 2026-12-09 by `analysis/v07/addendum.py` from `analysis/v07/yukawa.json` and `analysis/v07/yukawa_r2.json` (iteration I-0007, plans frozen before the runs).
`PREDICTIONS-2026-12.md` is unchanged and keeps its hash. This file says what was learnt after it about one of its stated gaps, and corrects one of its falsifiers.

## 1. The range of y4

The seal says that beyond y4 = 0.004 to 0.007 the V2 solver finds no root in its bracket. That was the bracket. On the whole range of the jump for which the Higgs quartic stays finite up to the cut-off:

| scale | xi | cut-off (reduced Planck masses) | last y4 with a root | last y4 with the Higgs quartic below 1 |
| --- | --- | --- | --- | --- |
| Jordan | 0.1 | 1 | 0.01600 | 0.01275 |
| Jordan | 0.1 | 30 | 0.01400 | 0.01150 |
| Jordan | 0.1 | 300 | 0.01300 | 0.01075 |
| Jordan | 1.0 | 1 | 0.01675 | 0.01300 |
| Jordan | 1.0 | 30 | 0.01450 | 0.01150 |
| Jordan | 1.0 | 300 | 0.01325 | 0.01050 |
| Einstein | 0.1 | 1 | 0.01625 | 0.01300 |
| Einstein | 0.1 | 30 | 0.01450 | 0.01175 |
| Einstein | 0.1 | 300 | 0.01325 | 0.01100 |
| Einstein | 1.0 | 1 | 0.01650 | 0.01300 |
| Einstein | 1.0 | 30 | 0.01450 | 0.01150 |
| Einstein | 1.0 | 300 | 0.01325 | 0.01075 |

SMASH's own bound at the same points (the singlet quartic positive up to 30 Planck masses): 0.0323, 0.0349, 0.0320, 0.0341. The roots end where the pole of the Higgs quartic comes below the cut-off.

## 2. n_s and r along y4 (central inputs, resident mass kept, cut-off 300)

| scale | xi | y4 | n_s | r | r against y4 = 0 |
| --- | --- | --- | --- | --- | --- |
| Jordan | 0.1 | 0.00000 | 0.9782 | 0.0258 | +0.0% |
| Jordan | 0.1 | 0.00200 | 0.9780 | 0.0248 | -4.0% |
| Jordan | 0.1 | 0.00400 | 0.9777 | 0.0238 | -8.1% |
| Jordan | 0.1 | 0.00600 | 0.9775 | 0.0230 | -11.0% |
| Jordan | 0.1 | 0.00800 | 0.9777 | 0.0229 | -11.4% |
| Jordan | 0.1 | 0.01000 | 0.9784 | 0.0239 | -7.3% |
| Jordan | 0.1 | 0.01075 | 0.9789 | 0.0249 | -3.8% |
| Jordan | 0.1 | 0.01200 | 0.9805 | 0.0279 | +7.9% |
| Jordan | 0.1 | 0.01300 | 0.9842 | 0.0351 | +35.9% |
| Jordan | 1.0 | 0.00000 | 0.9858 | 0.0288 | +0.0% |
| Jordan | 1.0 | 0.00200 | 0.9858 | 0.0274 | -4.9% |
| Jordan | 1.0 | 0.00400 | 0.9859 | 0.0262 | -8.9% |
| Jordan | 1.0 | 0.00600 | 0.9861 | 0.0258 | -10.5% |
| Jordan | 1.0 | 0.00800 | 0.9867 | 0.0265 | -8.1% |
| Jordan | 1.0 | 0.01000 | 0.9878 | 0.0291 | +1.2% |
| Jordan | 1.0 | 0.01050 | 0.9882 | 0.0303 | +5.3% |
| Jordan | 1.0 | 0.01200 | 0.9902 | 0.0369 | +28.1% |
| Jordan | 1.0 | 0.01325 | 0.9967 | 0.0560 | +94.5% |
| Einstein | 0.1 | 0.00000 | 0.9653 | 0.0088 | +0.0% |
| Einstein | 0.1 | 0.00200 | 0.9653 | 0.0088 | -0.0% |
| Einstein | 0.1 | 0.00400 | 0.9653 | 0.0088 | +0.1% |
| Einstein | 0.1 | 0.00600 | 0.9653 | 0.0088 | +0.2% |
| Einstein | 0.1 | 0.00800 | 0.9653 | 0.0088 | -0.0% |
| Einstein | 0.1 | 0.01000 | 0.9653 | 0.0088 | +0.1% |
| Einstein | 0.1 | 0.01100 | 0.9653 | 0.0088 | +0.0% |
| Einstein | 0.1 | 0.01200 | 0.9653 | 0.0088 | +0.1% |
| Einstein | 0.1 | 0.01325 | 0.9653 | 0.0088 | +0.2% |
| Einstein | 1.0 | 0.00000 | 0.9656 | 0.0039 | +0.0% |
| Einstein | 1.0 | 0.00200 | 0.9656 | 0.0039 | -0.0% |
| Einstein | 1.0 | 0.00400 | 0.9655 | 0.0039 | +0.1% |
| Einstein | 1.0 | 0.00600 | 0.9655 | 0.0039 | +0.1% |
| Einstein | 1.0 | 0.00800 | 0.9656 | 0.0039 | -0.0% |
| Einstein | 1.0 | 0.01000 | 0.9655 | 0.0039 | +0.2% |
| Einstein | 1.0 | 0.01075 | 0.9656 | 0.0039 | -0.0% |
| Einstein | 1.0 | 0.01200 | 0.9656 | 0.0039 | +0.0% |
| Einstein | 1.0 | 0.01325 | 0.9655 | 0.0039 | +0.1% |

The gate that r goes on falling at the Jordan scale (R3 of `analysis/v07/PLAN_r2.md`) **failed**: r falls to -11.4% and then rises. The Einstein scale does not move at any y4 (largest change of r 0.2%).

## 3. The corrected falsifier

Falsifier 2 of the seal reads: n_s above 0.986. It holds as sealed only for y4 up to 0.004 (largest n_s 0.9859). With larger Yukawas, at xi = 1 and the Jordan scale, n_s reaches 0.9882 while the Higgs quartic stays below 1, and 0.9967 at the last root; r reaches 0.0303 and 0.0560.
Corrected: **n_s above 0.986 refutes V2 only together with y4 at or below 0.004. n_s above 0.9882 (central inputs, xi up to 1) leaves only roots whose Higgs quartic exceeds 1 below the cut-off,**
where this computation is not to be trusted; the largest n_s at any root found is 0.9967, on a grid of y4 with step 0.00025 near an end where n_s rises steeply, so it is not offered as a limit.
Falsifiers 1, 3 and 4 are unchanged: the Einstein-scale numbers do not move, and at the Jordan scale the smallest r along y4 is 0.0229 (xi = 0.1) and 0.0258 (xi = 1).

## 4. The right-handed neutrinos

With M_2 = M_3 = sqrt(x) M_1 and SMASH's relations (S-0002): the largest M_1 that V2 allows for the hierarchical spectrum (x = 9), at the last y4 with the Higgs quartic below 1, cut-off 300:

| scale | xi | f_A, GeV | M_1 at x = 9, GeV | vanilla leptogenesis (5e8 GeV) | M_2/M_1 at which the paper's estimate is met |
| --- | --- | --- | --- | --- | --- |
| Jordan | 0.1 | 7.0e+10 | 8.26e+07 | not met | 1.45 |
| Jordan | 1.0 | 7.0e+10 | 2.55e+08 | not met | 2.22 |
| Einstein | 0.1 | 7.0e+10 | 7.13e+07 | not met | 1.39 |
| Einstein | 1.0 | 7.0e+10 | 1.82e+08 | not met | 1.93 |
| Jordan | 0.1 | 3.0e+10 | 3.65e+07 | not met | 1.20 |
| Jordan | 0.1 | 1.2e+11 | 1.40e+08 | not met | 1.74 |
| Einstein | 1.0 | 3.0e+10 | 7.97e+07 | not met | 1.44 |
| Einstein | 1.0 | 1.2e+11 | 3.06e+08 | not met | 2.40 |

No leptogenesis was computed; the conversion from masses to an asymmetry is the estimate of SMASH's appendix on the CP sources.
