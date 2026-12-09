# Plan of I-0009: why r responds as it does to the quark, to alpha_s and to the Yukawas

Written and committed on 2026-12-09, before any script of this iteration exists. Question Q-0017.

## What is known, and what was seen

Two predictions of mine failed: that r goes on falling along y4 (R3 of I-0007: it falls by 11 % and then rises), and that the KSVZ quark acts on r like a rise of alpha_s (K4 of I-0008:
the quark lowers r by 1.4 % to 4.3 %, a rise of alpha_s by one standard error raises it by 15 % to 23 %). Seen in those runs, at grid nodes only: mu* rises with alpha_s (1.1 x 10^15 to 4.1 x 10^15 GeV at xi = 0.1),
falls with the quark (to 8.7 x 10^14) and falls along y4 (to 1.2 x 10^12 at the last root), while the jump grows from 0.076 to 0.195 along y4.
The forward model of I-0004 (C-0034, C-0036) says the profile enters the sky through two numbers only: mu*, and the constant c0 of the tilt d ln f/dL = 2/L - c0 (0.0204 read off, 0.0222 derived at y4 = 0).
It was confirmed on samples of the measured inputs, where c0 hardly moves. It has not been tried on a profile changed by the quark or by the Yukawas.

## The account to be tested

**r follows mu* at fixed c0 when only the gauge running changes (alpha_s, the quark); along y4 the constant c0 itself moves, and that is what turns r.**

## Method, fixed

Jordan scale (alpha = 0), xi = 0.1 and 1, central inputs unless said. For each case the profile is rebuilt from the recorded solution (resident mass and jump from `analysis/v08/ksvz.json` and `analysis/v07/yukawa_r2.json`), with the code that made it
(`ksvz.FastQ`, `yukawa.profile`). From the profile: mu* as the minimum of 1 - delta/lambda_H on a cubic spline (as `forward.profile`), and the local constant c0 = 2/L - d ln f/dL averaged over L = 8 and 10 (as the tilt ratio of `gates_f.both`).
The sky from `forward.slow_roll(xi, 0, ln mu*, c0)` is compared with the numerical n_s and r recorded in those files. Tolerances are those of I-0004: 0.0005 in n_s, 3 % in r.

Cases G (gauge running): no change; alpha_s plus and minus one standard error; the quark at 10^6, 10^8, 10^10 GeV, strong term only. Cases Y (Yukawas): y4 = 0, 0.002, 0.004, 0.006, 0.008, 0.010, 0.012.

| gate | passes if |
| --- | --- |
| E1 | in the 12 cases G the forward model with c0 = 0.0204 and the case's own mu* is within tolerance of the numerical values |
| E2 | in the 10 changed cases G the sign of the change of r is the sign of the change of ln mu* |
| E3 | in the cases G the local c0 stays within 0.002 of its value with no change |
| E4 | in the cases Y with fixed c0 = 0.0204 the forward model is within tolerance up to y4 = 0.004 at both xi and outside it in r at y4 = 0.010 and 0.012 at both xi |
| E5 | in the cases Y with the local c0 the forward model is within tolerance at every y4, at both xi |

E4 and E5 together are the account for the Yukawas; E1 to E3 for the quark. If E5 fails where E4 fails, the form 2/L - c0 itself does not hold on those profiles and the record says that the forward model's two numbers are not enough there.

## What it decides

Q-0017: answered "mu* alone" for a class of changes if E1 to E3 pass for it; "mu* and c0" if E4 and E5 pass. C-0036's statement of the offset gets a note on where c0 moves. No prediction and no falsifier changes.

## Also in this version

The branch `research/ci-analyses` (T-0020) enters here: the pipeline runs the numerical tests. It carries no result.

## Reproduce

`python analysis/v09/account.py` (once); `account_output.txt`, `account.json`.
