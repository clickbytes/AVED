# Plan of I-0006: the number of e-folds, the data, the ingredients, and what is sealed

Written and committed on 2026-12-09 before any script of this iteration was run. Each script asserts the SHA-256 of this file.

## What was seen before this plan

- Every result of I-0004 and I-0005. The data values below, read today in the papers (abstracts and HTML full text): Planck 2018 n_s = 0.9649 +- 0.0042
  (arXiv:1807.06211); P-ACT 0.9709 +- 0.0038 and P-ACT-LB 0.974 +- 0.003 (arXiv:2503.14452); P-ACT-LB with DESI DR2 0.9752 +- 0.0030 and r < 0.038, and the
  sentence that the P-ACT-LB value disfavours the Starobinsky model at more than about 2 sigma for 50 to 60 e-folds (arXiv:2503.14454); CMB-SPA + DESI
  0.9726 +- 0.0028 (arXiv:2506.20707); BICEP/Keck r < 0.036 at 95 %, sigma(r) = 0.009 (arXiv:2110.00483); Simons Observatory target sigma(r) = 0.003 (arXiv:1808.07445).
- Hand estimates: the three corrections to the constant in N sum to about -0.52 e-folds, so n_s should move by about -0.0003; the Starobinsky value at N = 60
  is 2.4 sigma below P-ACT-LB and 0.4 sigma above Planck; the Yukawa term of the singlet quartic adds up to about 0.03 to the offset 0.0204 of the tilt, so it
  should lower r at the Jordan scale by tens of per cent at its largest; the running of delta is the same for a real and a complex singlet at leading order.
- No script of this iteration was run in any form.

## L. The number of e-folds

SMASH's expression (its eq. Reheatquart, used through `efolds.C`) takes radiation domination from the end of inflation to equality with the total density at
equality, the potential at the end, and no change in the number of relativistic species. Three corrections, all to the constant:
-(1/4) ln 2 (radiation is half of the density at equality); -(1/4) ln(3/2) (the energy density at the end of inflation is 3/2 of the potential when epsilon = 1);
-[(1/3) ln(g_s,reh/g_s,0) - (1/4) ln(g_reh/g_0)] with g_reh = g_s,reh = 124.5 (all SMASH species, the value its paper uses), g_s,0 = 3.909, g_0 = 3.363.
Reported with g_reh = 106.75 as well. Cosmological constants as in `efolds.py` (h = 0.674, Omega_m = 0.315 from arXiv:1807.06209; z_eq = 3402 is from that
paper's table and was not re-read).

Computed with the forward model (`analysis/explore/forward.py`, tested in I-0004) at the central inputs on a grid of alpha = 0, 0.1, ..., 1 and eleven values
of xi log-spaced from 0.03 to 1, with the old and the corrected constant.

| gate | passes if |
| --- | --- |
| L1 | at the eight points alpha = 0, 1 and xi = 0.03, 0.095, 0.3, 1 (grid values nearest to 0.03, 0.1, 0.3, 1) n_s moves by at most 0.002 |

If L1 fails the predictions are those with the corrected constant and the wedge is restated; in either case the grid with the corrected constant is what M and the seal use.

## M. The data

n_s enters as a Gaussian for each data set. r enters through BICEP/Keck as a Gaussian of width 0.009 truncated at zero, centred so that its 95 % point is 0.036
(the two numbers of the abstract; the centre is solved, not taken from memory). The correlation between n_s and r in the data is ignored. These are summary-level
likelihoods and the results are quoted to one decimal in sigma.

| gate | passes if |
| --- | --- |
| M0 | the Starobinsky value 1 - 2/N at N = 60 lies between 2 and 3 sigma below P-ACT-LB (0.974 +- 0.003) and within 1 sigma of Planck 2018, as published |

If M0 fails no chi-squared of this project is quoted and the comparison stays at "central value over error", named as such.
Reported for each data set: chi-squared of the Einstein end and of the Jordan end over xi, the best point of the grid, and the window of xi at the Jordan scale within
Delta chi-squared = 4 of the best.

## O. Which ingredient each observable needs (Q-0013). Rows fixed here, before any run

| row | switch | how it is computed |
| --- | --- | --- |
| O1 | the symmetry of the singlet: complex with U(1) (SMASH) or real with Z2 (the potential of arXiv:1505.07476) | the running of delta from each set of one-loop beta functions, at five scales of the central profile |
| O2 | the Yukawa couplings of the right-handed neutrinos in the running of the singlet quartic: beta(lambda_sigma) gains -sum Y^4/(16 pi^2) (SMASH, its eq. for d lambda_sigma/d ln mu), Y not running | y4 = sum Y^4/(16 pi^2 lambda_sigma(m_rho)) = 0, 0.005, 0.01, 0.02, 0.03; the V2 jump re-solved and the profile rebuilt with the one-loop portal (`analysis/v02/twoloop.py`), then n_s and r numerically, at alpha = 0 and 1, xi = 0.1 and 1, central inputs, m_rho from the fixed point without Yukawas |
| O3 | the Yukawa of the KSVZ quark, -6 y^4/(16 pi^2) in the same beta function | the same computation with y4 read as 6 y^4/(16 pi^2 lambda_sigma): no separate run |
| O4 | the KSVZ quark in the running of the strong coupling above its mass (one-loop coefficient -7 to -7 + 2/3) | one-loop estimate: the change of lambda_H at 10^15 GeV for a quark mass of 10^6, 10^8, 10^10 GeV, in units of the change made by one standard error of alpha_s (0.0009), with the one-loop system of `analysis/v04/derive_c0.py` |
| O5 | the axion scale f_A | already computed: no effect on n_s and r (C-0022); not rerun |

| gate | passes if |
| --- | --- |
| O1 | the two runnings of delta agree to 1 part in 1000 at the five scales |
| O2a | at alpha = 1 (Einstein scale) every y4 leaves n_s within 0.0005 and r within 3 % of y4 = 0 |
| O2b | at alpha = 0 (Jordan scale), xi = 0.1, y4 = 0.02 changes r by at least 5 % |
| O2c | every computed point with y4 > 0 has r at or above 0.85 of the low edge of the wedge at its n_s (the table of `gates_d.py`), for n_s inside the table |

O2b passing means the neutrino Yukawas are an ingredient the Jordan-scale prediction needs, and the seal carries them as a parameter. O2c failing means the wedge of C-0031
does not survive the Yukawas and is restated.

## N. The seal

`sealed/PREDICTIONS-2026-12.md` is written only from files of this repository and names the file behind each number. It is committed, and its SHA-256 and commit are
recorded in the repository. Nothing is published outside the repository.

## Reproduce

`python analysis/v06/efolds_grid.py`, `python analysis/v06/data.py`, `python analysis/v06/ingredients.py`, each once.
