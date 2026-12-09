# Plan of I-0014: the running of the spectral index across the wedge (T-0023)

Frozen before any run of `analysis/v14/running.py`; the script checks the SHA-256 of this file.

## Observable

alpha_run = d n_s / d ln k at the pivot k = 0.05/Mpc, computed as -(d n_s/dx)/(dN/dx) at the pivot field x = xi phi^2/Mbar^2, with n_s(x) and dN/dx the closed slow-roll expressions of the forward model (`analysis/explore/forward.py::slow_roll`, C-0033, tested in C-0034; the factor 2 guarded by `tests/test_ns_closed_form.py`), by a central difference in x with relative step 1e-4. d ln k = -dN to the order of slow roll used here.

## Points

The grid of the seal (I-0006): alpha in 0, 0.1, ..., 1 and xi log-spaced from 0.03 to 1 (11 values), 121 points, central inputs (M_t 172.60, m_h 125.13, alpha_s 0.1180), f_A 7e10 GeV, the constant in N corrected (C-0042, the shift of `analysis/v06/efolds_grid.py` at g = 124.5), c0 = 0.0204 (the seal) and, as a reading, 0.0222.

## Gates (fixed now)

- G1, the method on a constant quartic: with the tilt term set to zero, alpha_run from the method at xi = 0.05, 0.3, 1 and at N fixed to 55 must agree with the numerical model `analysis/gate/inflation_xi.py::model` (constant quartic, so no interpolation of a running one), whose running is taken as -(n_s(60) - n_s(50))/10, within 2e-4 absolute.
- G2, the running quartic: at xi = 0.05, 0.3, 1 and alpha = 0, 1 (six points, central inputs, m_rho at the fixed point of the forward model), alpha_run of the method against the numerical running of `analysis/explore/alpha_scan.py::model_alpha` given the quartic as a cubic spline (`analysis/v03/efolds.py::lamfun_cubic`, to avoid C-0056), within 3e-4 absolute or 25 % of the numerical value, whichever is larger.

If a gate fails: stop, record it, and decide which side is wrong before any addendum is written. A repair is `PLAN_r2.md`, at most two rounds.

## Outputs, if both gates pass

- the range of alpha_run on each branch (alpha = 0 Jordan, alpha = 1 Einstein) and on the whole wedge, at c0 0.0204 and 0.0222;
- the distance in sigma from ACT P-ACT-LB 0.0062 +- 0.0052 (S-0027) and the sigma a future measurement would need to tell the two branches apart by 3 sigma;
- a second addendum to the seal, `sealed/ADDENDUM-2026-12-b.md`, written by `analysis/v14/addendum.py` from `analysis/v14/running.json` only, with its SHA-256 recorded in `sealed/README.md` and tested.
