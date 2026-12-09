# Second addendum to the sealed predictions of December 2026: the running of the spectral index

Written on 2026-12-09 by `analysis/v14/addendum.py` from `analysis/v14/running.json` (iteration I-0014, plan `analysis/v14/PLAN.md` frozen before the run, both gates passed). `PREDICTIONS-2026-12.md` and `ADDENDUM-2026-12.md` are unchanged. This file adds one observable they do not state: alpha_run = d n_s / d ln k at k = 0.05/Mpc.

## 1. The prediction

Over the whole wedge of the seal (121 points: alpha from 0 to 1, xi from 0.03 to 1, central inputs, the corrected constant in N, c0 = 0.0204): **alpha_run from -0.00064 to -0.00037**. With c0 = 0.0222 the range is the same to five decimals.

| xi | Jordan scale (alpha 0): n_s | alpha_run | Einstein scale (alpha 1): n_s | alpha_run |
| --- | --- | --- | --- | --- |
| 0.030 | 0.9702 | -0.00064 | 0.9644 | -0.00064 |
| 0.043 | 0.9724 | -0.00062 | 0.9646 | -0.00063 |
| 0.060 | 0.9747 | -0.00059 | 0.9648 | -0.00062 |
| 0.086 | 0.9770 | -0.00056 | 0.9650 | -0.00062 |
| 0.122 | 0.9791 | -0.00053 | 0.9651 | -0.00062 |
| 0.173 | 0.9810 | -0.00050 | 0.9651 | -0.00061 |
| 0.246 | 0.9825 | -0.00046 | 0.9652 | -0.00061 |
| 0.349 | 0.9837 | -0.00043 | 0.9652 | -0.00061 |
| 0.496 | 0.9845 | -0.00041 | 0.9652 | -0.00061 |
| 0.704 | 0.9851 | -0.00038 | 0.9652 | -0.00061 |
| 1.000 | 0.9855 | -0.00037 | 0.9653 | -0.00061 |

## 2. What it decides

It does not decide between the two readings: the branches differ by at most 0.00024 at the same xi, so telling them apart by 3 sigma would need an error on alpha_run below 0.00008. It tests the whole chain: against ACT DR6 (0.0062 +- 0.0052, the abstract of arXiv:2503.14454; the data combination, P-ACT-LB, is from its section IV.1 as summarised, not read verbatim) every point sits -1.26 to -1.32 sigma from the measured value.

## 3. Falsifier

A measurement of alpha_run that excludes the interval [-0.00064, -0.00037] at 3 sigma excludes every point of the wedge, both readings at once. With the error of ACT (0.0052) that needs a central value above +0.0152 or below -0.0162.
