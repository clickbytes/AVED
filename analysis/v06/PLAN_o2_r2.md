# Plan O2, round 2 (I-0006): the neutrino Yukawas within the reach of the V2 solver

Written and committed on 2026-12-09 after `ingredients.py` was run and before `ingredients_r2.py` was run.

## What round 1 showed

O1 passed. O2a and O2b failed as written: for y4 = 0.01, 0.02, 0.03 the two-loop module's V2 solver finds no root in its bracket (jump 0.02 to 0.13) at any of the
four points, so those rows were not computed, and O2b names y4 = 0.02. What was computed: y4 = 0.005 raises the V2 jump from 0.076 to 0.113 (Jordan, xi = 0.1) and
lowers mu* by a factor 5; r falls by 9.8 % (xi = 0.1) and 10.1 % (xi = 1) at the Jordan scale; at the Einstein scale n_s and r move by 0.0000 and +0.1 %.
SMASH's own bound for the singlet quartic to stay positive up to 30 Planck masses is y4 below about 1/ln(30 M_P/m_rho), about 0.03.

## Frozen

y4 = 0.001, 0.002, 0.003, 0.004, 0.006, 0.007, 0.008 at the same four points (alpha = 0 and 1, xi = 0.1 and 1, central inputs), with the function `o2` of
`ingredients.py` unchanged. A point where the solver finds no root is reported as such and counts as not computed.

| gate | passes if |
| --- | --- |
| O2a-r | at the Einstein scale every computed point is within 0.0005 in n_s and 3 % in r of y4 = 0, and all points with y4 up to 0.004 are computed |
| O2c-r | every computed point with n_s inside the table of the low edge has r at or above 0.85 of the edge |
| O2d-r | at the Jordan scale r falls monotonically with y4 over the computed points, at both xi |

Reported: the largest y4 with a root at each point, and r against y4. Not a gate: whether r falls by 5 % or more (seen at y4 = 0.005).

## What each outcome means

O2a-r and O2d-r pass: the Yukawas of the right-handed neutrinos are an ingredient of the Jordan-scale prediction and not of the Einstein-scale one, and the seal carries
y4 as a parameter with its computed range. The value of y4 beyond which no root is found is a limit of this solver's bracket, where the Higgs quartic meets a pole;
whether V2 has a solution beyond it is not decided here.

## Reproduce

`python analysis/v06/ingredients_r2.py` (once); `ingredients_r2_output.txt`, `ingredients_r2.json`.
