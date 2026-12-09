# Plan of I-0007, round 2: where the roots end, the sky up to there, and a consistent neutrino spectrum

Written and committed on 2026-12-09 after `yukawa.py` was run and before `yukawa_r2.py` exists.

## What round 1 showed

All seven gates passed. The end found in I-0006 (y4 = 0.004 to 0.007) was the solver's bracket: on the whole admissible range of the jump the roots go on to y4 = 0.012 at every point for the
cut-offs 30 and 300 reduced Planck masses, and to 0.015 for the reduced Planck mass, and stop before the next point of the grid (0.015 and 0.020). **That is a flaw of the grid I froze:
its fine part ended at 0.012, so y4_max is known only as "0.012 or more, below 0.015" (and "0.015 or more, below 0.020"), and gate A1 could not have failed.**
Where the roots end, v is negative at every admissible jump and still rising at the largest (A2): the end is the pole of the Higgs quartic. At the last root the Higgs quartic at the cut-off is 1.1 to 2.4.
Two more things round 1 did not give: n_s and r between y4 = 0.006 and the end; and the "degeneracy needed" column, which solved g(x) for the nearly degenerate bound (three equal masses)
and returned x near 2.5 to 3, a spectrum that is not nearly degenerate, so the column is not consistent with the bound it was computed from.

## Frozen for round 2

Same definitions, points, inputs and code path as round 1 (`yukawa.scan`, `yukawa.sky`, imported unchanged); one loop for the portal; f_A = 7 x 10^10 GeV unless said.

1. **The end.** y4 from 0.01200 to 0.02000 in steps of 0.00025 at the four points, three cut-offs. y4_end is the largest of these with a root, every smaller one having one.
   The same with the rule that the Higgs quartic stays below 1 up to the cut-off (y4_pert), searched on 0.0080 to 0.0200 in the same steps together with the round-1 grid.
2. **The sky.** n_s and r (numerical model, resident mass kept, 300 reduced Planck masses) at y4 = 0, 0.002, 0.004, 0.006, 0.008, 0.010, 0.012 and at y4_end, at the four points.
3. **A consistent spectrum.** M_2 = M_3 = sqrt(x) M_1, so sum M^4 = (1 + 2 x^2) M_1^4 and M_1(x) = (2 pi^2 y4 m_rho^2 f_A^2/(1 + 2 x^2))^(1/4). By the paper's estimate the CP source scales as M_1 |g(x)|,
   and vanilla leptogenesis is M_1 = 5 x 10^8 GeV at x = 9. The spectrum is **enough** if M_1(x) |g(x)| >= 5 x 10^8 GeV |g(9)|. Reported: whether x = 9 is enough; the largest x that is enough, searched on 1 < x <= 9;
   M_1 there. For y4 = y4_end and y4_pert at the headline cut-off, at the four points and at f_A = 3 x 10^10 and 1.2 x 10^11 GeV for (0, 0.1) and (1, 1) (fixed points of round 1, y4_end taken from the f_A = 7 x 10^10 point of the same scale and xi
   after checking on the round-1 grid that y4_max was the same at all three f_A).

| gate | passes if |
| --- | --- |
| R1, the grid now resolves the end | at every point and cut-off y4_end is at least 0.012, below 0.020, and the next y4 of the grid has no root |
| R2, consistency with round 1 | the roots at y4 = 0.012 agree with round 1 to 10^-5, and the fall of r at y4 = 0.004 (Jordan scale) agrees with the "kept" column of package C to 0.1 % of r |
| R3, r goes on falling | at the Jordan scale r falls monotonically with y4 up to y4_end at both xi; at the Einstein scale n_s stays within 0.0005 and r within 3 % of y4 = 0 up to y4 = 0.006 |

R3's second half repeats O2a-r of I-0006 on the same range; beyond 0.006 the Einstein scale is reported without a gate, because there the jump has grown by half and I do not know that the Einstein-scale numbers stay put.

## What it decides

The bound of V2 on y4 is y4_end at the headline cut-off, quoted with y4_pert beside it: above y4_pert the last roots exist only with a Higgs quartic above 1 below the cut-off, where three-loop running is not to be trusted.
The answer on leptogenesis uses item 3 and replaces the column of round 1. The widening of the Jordan-scale prediction in r is the fall at y4_pert. The sealed file is not edited; a note is added to `sealed/README.md` that C-0044's range is superseded.

## Reproduce

`python analysis/v07/yukawa_r2.py` (once); `yukawa_r2_output.txt`, `yukawa_r2.json`.
