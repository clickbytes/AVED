# Plan of I-0007: does V2 bound the Yukawa couplings of the right-handed neutrinos?

Written and committed on 2026-12-09, before any script of this iteration exists. Question: Q-0015.

## What is known, and what was seen

Seen in I-0006 (C-0044), central inputs, portal at one loop, grid to 300 reduced Planck masses, V2 root searched for a jump between 0.02 and 0.13:
the jump rises with y4 (Jordan scale, xi = 0.1: 0.0824, 0.0893, 0.0967, 0.1047, 0.1222 at y4 = 0.001, 0.002, 0.003, 0.004, 0.006) and no root is found at 0.007 and 0.008;
the largest y4 with a root was 0.006, 0.004, 0.007, 0.004 at the four points (Jordan xi 0.1, Jordan xi 1, Einstein xi 0.1, Einstein xi 1).
Nothing was computed for a jump above 0.13.

Read on 2026-12-09 in S-0002 (LaTeX source): the Yukawa term of the singlet quartic, d(lambda_sigma)/d ln mu = ... - sum Y_ii^4/(16 pi^2) (its eq. naivestability);
the bound sum Y^4 < 16 pi^2 lambda_sigma / ln(30 M_P/(sqrt(2 lambda_sigma) f_A)) (eq. SSMY33); M_ii = Y_ii f_A/sqrt 2; with Y33 = Y22 = 3 Y11,
M_1 < 0.3 lambda_sigma^(1/4) f_A, and for nearly degenerate neutrinos M_1 < 0.8 lambda_sigma^(1/4) f_A; vanilla leptogenesis needs M_1 above 5 x 10^8 GeV
(eq. leptogenesis; "(3-5) x 10^8" in the summary); the CP source is proportional to M_1 and its enhancement by degeneracy follows
g(x) = sqrt(x) [1/(1-x) + 1 - (1+x) ln((1+x)/x)], x = M_2^2/M_1^2, with "a 50 times enhancement ... achieved for x = 0.96" from x = 9 (appendix on the CP sources);
the axion-dark-matter window 3 x 10^10 < f_A < 1.2 x 10^11 GeV (eq. farangePQrestoration).
Arithmetic already done by hand while reading, disclosed: SSMY33 at lambda_sigma = 10^-9, f_A = 10^11 gives 0.30 and 0.81; g(0.96)/g(9) is about -45.
The paper's eq. vanillaY11 prints Y11 > 3.5 x 10^-2 (10^11 GeV/f_A); sqrt 2 x 5 x 10^8/f_A is 7.1 x 10^-3 (10^11/f_A). The printed coefficient is not reproduced and is not used.

## Definitions, fixed

- y4 = sum Y_ii^4 / (16 pi^2 lambda_sigma(m_rho)), Yukawas constant; it enters only as -y4 lambda_sigma(m_rho) in the beta function of the singlet quartic, as in `analysis/v06/ingredients.py::o2`.
  Left out and stated: the terms in Y^2 times lambda_sigma or the portal (of relative size 10^-7 per e-fold of scale for Y near 3 x 10^-3), the running of Y, the KSVZ quark's Yukawa.
- The four points of I-0006: (alpha, xi) = (0, 0.1), (0, 1), (1, 0.1), (1, 1), central inputs (172.60, 125.13, 0.1180), f_A = 7 x 10^10 GeV, m_rho and lambda_sigma(m_rho) from the
  one-loop fixed point without Yukawas (`alpha_scan.point`), profile by `gates_f.profile2`.
- A jump is **admissible up to mu_max** if lambda_H and lambda_sigma are finite at every grid node from m_rho to mu_max and lambda_sigma is positive there.
  v(jump) is the least value of lambda_H - delta over those nodes. **A V2 root** is a change of sign of v between two neighbouring admissible jumps on the grid
  0.012, 0.014, ..., 0.300, refined by bisection to 10^-6.
- Three cut-offs mu_max: the reduced Planck mass, 30 times it (SMASH's field range), 300 times it (the grid on which every earlier result of this project was made; **the headline**).
- y4 on the grid 0, 0.0005, ..., 0.0120, then 0.015, 0.020, 0.030. **y4_max** is the largest y4 of the grid with a root, provided every smaller y4 of the grid has one.
- Two runnings of the portal and singlet quartic: one loop (headline, as I-0006) and two loops (sensitivity).

## Package A: is the end at y4 = 0.004 to 0.007 the solver's bracket, or the end of V2's solutions?

| gate | passes if |
| --- | --- |
| A0, the method reproduces I-0006 | at 300 reduced Planck masses and one loop, Jordan scale, xi = 0.1: the roots at y4 = 0.001, 0.002, 0.003, 0.004, 0.006 are within 0.0002 of the five jumps listed above |
| A1, resolution | with the jump grid twice as fine and `twoloop.SUB` doubled, no y4_max of the headline (four points, 300, one loop) moves by more than one step of the y4 grid (0.0005), and the root at y4_max moves by less than 0.001 |
| A2, my reading of the mechanism | in every one of the 24 cases (4 points, 3 cut-offs, 2 loop orders) with y4_max below 0.030: at the first y4 of the grid without a root, v is negative at every admissible jump and its largest value is at one of the two largest admissible jumps |
| A3, direction with the cut-off | in every case y4_max at the reduced Planck mass is at least y4_max at 30 times it, which is at least y4_max at 300 times it |

A2 is a prediction that can fail: I expect the jump that V2 needs to rise with y4 until the Higgs quartic's pole comes below the cut-off, so that the solutions end where the perturbative range ends,
and not because the valley's minimum turns over. If v has an interior maximum below zero, the end is of another kind, and the record says so.

Reported, no gate: y4_max in all 24 cases; the root jump and mu* at y4_max; lambda_H at mu_max there; the same y4_max with the stricter rule that lambda_H stays below 1 up to mu_max;
lambda_sigma(mu_max)/lambda_sigma(m_rho) at y4_max.

**Answer to the first half of Q-0015, fixed now:** if y4_max at the headline exceeds the I-0006 values at any point, the old end was the bracket at that point, and the new y4_max replaces it.
V2 "bounds the Yukawas" means: y4_max at the headline is below SMASH's own bound 1/ln(30 M_P/m_rho) at the same point by more than one step of the grid. The bound is then stated with its dependence on the cut-off;
a bound that moves by more than a factor 2 between 30 and 300 reduced Planck masses is recorded as cut-off dependent, and not as a prediction of V2.

## Package C: the resident mass solved with the Yukawas

C-0044 names what would end it: a computation with the fixed point re-solved. Here: iterate m_rho -> sqrt(2 lambda_0) f_A with the y4 profile until ln m_rho moves by less than 10^-3 (at most 40 steps),
at the Jordan scale, xi = 0.1 and 1, y4 = 0.002 and 0.004, one loop, 300 reduced Planck masses.

| gate | passes if |
| --- | --- |
| C1 | the fall of r from y4 = 0 with the mass re-solved is between 1/1.5 and 1.5 times the fall with the mass kept, at all four (xi, y4), and n_s differs by at most 0.0005 |

If C1 fails, C-0044's numbers for r are refuted and replaced by these. Constant Yukawas remain.

## Package B: what the bound means for leptogenesis

Identity (from the definitions, v_sigma = f_A): sum M_i^4 = 2 pi^2 y4 m_rho^2 f_A^2. With M_2 = M_3 = 3 M_1: M_1 = (2 pi^2 y4 m_rho^2 f_A^2 / 163)^(1/4); nearly degenerate: 163 -> 3.

| gate | passes if |
| --- | --- |
| B0 | the identity with y4 = 1/ln(30 M_P/m_rho), lambda_sigma = 10^-9, f_A = 10^11 GeV gives SMASH's printed coefficients 0.3 and 0.8 within 10 % |
| B1 | g(0.96)/g(9) is within 20 % of the 50 the paper prints, in absolute value |

Reported: the largest M_1 that V2 allows at the four points (headline cut-off and the other two), in both spectra, and the same from SMASH's own bound at the same point; the ratio to 5 x 10^8 GeV;
for the nearly degenerate case the x at which |g(x)/g(9)| equals that ratio (the degeneracy vanilla leptogenesis would need, by the paper's own estimate).
For the dependence on the axion scale: the fixed point and y4_max recomputed at f_A = 3 x 10^10 and 1.2 x 10^11 GeV for (0, 0.1) and (1, 1), headline only.

**Answer to the second half, fixed now:** "compatible with vanilla leptogenesis" means the hierarchical M_1 allowed is at or above 5 x 10^8 GeV somewhere in the window of f_A; "compatible with a mild enhancement" means the degenerate case needs
|x - 1| of 1 % or more; below 1 % it is recorded as needing resonant leptogenesis. No leptogenesis is computed: the conversion from mass to asymmetry is the paper's estimate.

## Rules

Each script checks the SHA-256 of this file and is run once. A failed gate is recorded; a repair is a new plan file; at most two rounds. The sealed file of December 2026 is not edited.
The share of the running (Q-0012) is not addressed.

## Reproduce

`python analysis/v07/yukawa.py` (packages A, B, C); `yukawa_output.txt`, `yukawa.json`.
