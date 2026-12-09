# Plan of I-0005: the closed expressions against numbers printed in the literature

Written and committed on 2026-12-09, after the six papers were read in their LaTeX sources and before `literature.py` was run or tested.
The script asserts the SHA-256 of this file. It has no smoke mode: the quantities are single numbers, so a trial run would be the result.

## What was seen before this plan

- The papers themselves, including every printed number used below.
- By hand, from the texts: that the epsilon of this project (`closed_form.py`) and the epsilon printed in arXiv:1408.4864 (its section V B) are the
  same expression; that the plateau form reduces at first order to the two shifts printed in arXiv:2504.06002.
- Hand estimates, not computations: N = 1.5 ln^2(X) gives 52 and 67 at X = 360 and 790; with epsilon = 1/(2N) the normalisation gives
  xi = 183 and 236 (printed: 190 and 240).
- Hand estimates on Table 1 of arXiv:2305.16208: fitting N on the row alpha = 1.0 (about 60) and the tilt on the row 1.1 (about -0.26), the
  rows 0.9 and 1.2 come out at n_s = 0.9568 and 0.9794 (printed 0.9561 and 0.9794) and r = 0.0019 and 0.0086 (printed 0.0017 and 0.0080).
  Those two rows are therefore not gates.

## H. Hamada, Kawai, Oda, Park (arXiv:1408.4864), prescription II of that paper (mu = phi, the Jordan scale)

Their potential: U = lambda(phi) phi^4 / (4 (1 + X^2)^2), X = sqrt(xi) phi / M_P, lambda = lambda_min + b ln^2(X/c), b = beta_2/(16 pi^2)^2,
with beta_2 = 0.5, c = 1, lambda_min = lambda_0 (the smallest value that keeps U monotonic). Printed: lambda_0 ~ 10^-5.5; the saddle at
phi_0 = 0.73 mu_min; the end of inflation at X ~ 2; N = 50 and 65 at X = 360 and 790; xi = 190 and 240 from A_s = 2.2e-9.

Computed with this project's expressions only (g = 4/(1+x) + s, x = X^2, s = dln(lambda)/dln(phi); epsilon = xi g^2 (1+x)^2 / (2x(1+kx));
dN/dx = (1+kx)/(2 xi (1+x)^2 g); A_s = U/(24 pi^2 epsilon)), with xi solved from the normalisation at each X.

| gate | passes if | why this tolerance |
| --- | --- | --- |
| H0 | this project's epsilon and the paper's printed epsilon_V agree to 1e-10 (relative) at 20 random (X, xi, lambda_min) | an identity |
| H1 | log10(lambda_0) within 0.15 of -5.5, and the saddle within 0.02 of 0.73 | "~" and two printed digits |
| H2 | epsilon = 1 at an X between 1.5 and 2.5 | printed as "about 2" |
| H3 | N from X = 2 to 360 within 1.5 of 50, and to 790 within 1.5 of 65 | X printed to two digits (0.25 e-folds) and the end to one (1 e-fold) |
| H4 | xi within 3.5 % of 190 at X = 360 and of 240 at X = 790 | two printed digits (2.6 %) and the rounding of X |

Reported, not gates: n_s and r at the two points against the paper's words "the same as chaotic inflation" (1 - 2/N, 8/N; only a figure is printed).

## H5. Gialamas, Karam, Racioppi, Raidal (arXiv:2504.06002)

Printed (metric case): n_s - n_s(tree) = 2 xi delta/(1 + 6 xi), r - r(tree) = 4 delta/N, for lambda = lambda(M_P)(1 + delta ln(phi/M_P)).
`closed_form.exact(xi, s, N)` with s = delta = 0.001 minus the same with s = 0, at xi = 1, 10, 100 and N = 50, 60.
Gate H5: both shifts within 15 % of the printed expressions at all six points (they are leading-order expressions in delta and 1/N, written with "approximately").

## I. The family of scales of arXiv:2305.16208

By reading (no computation): its alpha-frames put Omega^(2 alpha) in the logarithm, mu_eff = phi/Omega^alpha, with alpha = 1 the Einstein-frame scale and
alpha = 0 the Jordan one. This is the family of `alpha_scan.py`, so the wedge of C-0031 is unchanged between 0 and 1 by identity. The paper also takes alpha above 1.

| gate | passes if |
| --- | --- |
| I2 | with N fitted on the row alpha = 1.0 of its Table 1 and a tilt s0 fitted on the row 1.1, the plateau form with s = s0 (1 - alpha), the xi of each row and no hyperbola term gives the rows alpha = 0.8 and 1.3 within 0.003 in n_s and 25 % in r |

Reported: every row from 0.4 to 1.7; and, on this project's valley at the central inputs, (n_s, r) at alpha = 1.0, 1.2, 1.5 for xi = 0.1 and 1 (`alpha_scan.point`).
The model of that paper is another one (a metastable Higgs with xi in the thousands, a one-loop potential with its constants, the couplings of each row different),
so I2 tests only the dependence on alpha.

## K. The portal (C-0028) with the symbols of arXiv:1505.07476

By reading: the scale is hat-Lambda_th^2 ~ 2 |m_S^2| / lambda_SH (its eq. lambdath2), with V = m_S^2 S^2/2 + lambda_S S^4/4! + lambda_SH H^dagger H S^2/2. In SMASH's symbols
|m_S^2| = m_rho^2/2 and lambda_SH = 2 lambda_Hsigma, so hat-Lambda = m_rho / sqrt(2 |lambda_Hsigma|), a factor sqrt(2) below the one of C-0028.
Gate K1: with this scale the margin in lambda_Hsigma is at least 10 at each of the eight fixed points of `analysis/v03/portal_scale_output.txt` (arithmetic on that file).
Whether the condition applies to a negative portal at all is a matter of reading, and is recorded with the claim.

## What each outcome means

H passes: the expressions are those of the literature and give its numbers; the mathematics is not new, its use on the valley is. H fails: one side errs;
nothing further is built on the closed form until it is found which. H5 or I2 fails: recorded; the claim that the plateau form covers those papers is not made.
K1 fails: C-0028 refuted and Q-0011 reopened.

## Reproduce

`python analysis/v05/literature.py` (once); `literature_output.txt`, `literature.json`.
