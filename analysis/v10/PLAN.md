# Plan of I-0010: the instability scale, lambda = 0 against lambda_eff = 0 (Q-0018)

> Renumbered on 2026-12-09 when it entered version 0.10: it was written as I-0009, Q-0017, C-0050 and `analysis/v09/` on `research/instability-scale`, and those identifiers had been taken by another iteration in the meantime. Only identifiers and paths were changed; no number, tolerance or gate.

Written and committed on 2026-12-09 before any script of this plan exists. Branch `research/instability-scale` (the
`--open 0.9` of the release tool was refused: a new question cannot be committed on `main`, and no open question fits).

## What was read before the plan (readings, not computations)

- **Buttazzo et al., arXiv 1307.3536v4, section 4.3** (S-0011, read from the arXiv PDF on 2026-12-09):
  - eq. (67): log10(Lambda_V/GeV) = 9.5 + 0.7 (M_h/GeV - 125.15) - 1.0 (M_t/GeV - 173.34) + 0.3 (alpha_3(M_Z) - 0.1184)/0.0007,
    with Lambda_V = (max_h V_eff)^(1/4), the top of the barrier (gauge and scheme independent);
  - "the scale Lambda_lambda at which the running coupling lambda vanishes ... In the MS-bar scheme we find
    Lambda_lambda ~ 2 Lambda_V";
  - "the scale Lambda_I at which lambda_eff vanishes, is gauge dependent. In the Landau gauge we find
    Lambda_I ~ 13 Lambda_V around the observed values of the SM parameters".
  - So at their reference point (M_t 173.34, M_h 125.15, alpha_3 0.1184): log10 Lambda_V = 9.5, log10 Lambda_lambda
    ~ 9.8, log10 Lambda_I(lambda_eff) ~ 10.6. The definitions differ by log10(13/2) = 0.81 decades.
- **SMASH, arXiv 1610.01639v2, section 5 and figure 5** (S-0002, the arXiv PDF on 2026-12-09): "We show in Figure 5 the
  instability scale Lambda_I at which the SM Higgs quartic coupling crosses zero"; caption: "The curves have been
  obtained using the tree-level potential, improved by two-loop RGEs." Section 5.4: "m_t was fixed at 172.38 GeV, which
  corresponds to Lambda_I ~ 6.5 x 10^12 GeV". SMASH's definition is therefore **lambda = 0**, the engine's own.

## Gates (fixed before the run)

- **G1** (reproduce Buttazzo et al.): the engine's lambda = 0 crossing (`fastrun.lambda_I`, three loops) at
  M_t 173.34, M_h 125.15, alpha_s 0.1184, M_W 80.384 is within **+-0.3 in log10** of 2 x 10^9.5 GeV (log10 9.80).
  The tolerance covers the rounding of eq. (67) to 0.1 and of "~ 2".
- **G2** (the one-loop lambda_eff of this plan): at the same point the zero of lambda_eff (one loop, Landau gauge,
  mu = h, defined below) is within **+-0.3 in log10** of 13 x 10^9.5 GeV (log10 10.61).
- If G1 fails, the engine is suspected and nothing below is read as a result.

lambda_eff here: lambda_eff(h) = lambda(mu) + (1/16 pi^2) sum_i n_i k_i^2 (ln k_i - c_i) at mu = h, with
k_W = g2^2/4 (n 6, c 5/6), k_Z = (g2^2 + g'^2)/4 (n 3, c 5/6), k_t = y_t^2/2 (n -12, c 3/2); the Higgs and Goldstone
terms (order lambda^2) and the wave-function factor e^(4 Gamma) (positive, does not move a zero) are dropped. Buttazzo
et al. use two loops in V_eff; that is why G2 has a tolerance.

## Prediction

1. At SMASH's inputs (M_t 172.38, M_h 125.09, alpha_s 0.1185, M_W 80.385) the engine's lambda = 0 crossing stays at
   1.48e11 GeV (C-0011), and its lambda_eff = 0 crossing lies **0.6 to 1.0 decades higher**, near 10^12.0 GeV.
2. So a change of definition would close **about half** (0.6 to 1.0 of the 1.64 decades), and in any case **not**
   the gap with SMASH, because SMASH states it uses lambda = 0 (read above): the gap is **not a difference of
   definition**. The barrier scale Lambda_V lies *below* lambda = 0 and would widen the gap.
3. Running the engine with two-loop beta functions (SMASH's order) instead of three moves lambda = 0 by less than
   0.2 decades. Expected reading: the gap lies in SMASH's matching or inputs at m_t (eq. 67 gives about one decade
   per GeV of M_t, so 1.64 decades is about 1.6 GeV of top mass), not in the definition.

What each outcome means: if the lambda_eff crossing at SMASH's inputs is within 0.5 decades of 6.5e12, the gap is
*numerically* a matter of definition even though SMASH's text says lambda = 0 (their figure would then not match
their words); if it stays more than 0.5 decades below, the definition is excluded as the explanation and the
engine's seal stands, the gap being on SMASH's side.

## Method

One script, `analysis/v10/instability.py`, run once: three-loop and two-loop running from `dessert.matching.start`
via `dessert.sm.beta` (RK4 on `fastrun.extended_grid`), lambda = 0 by `fastrun.lambda_I`, lambda_eff = 0 by linear
interpolation on the same grid. Output `analysis/v10/output.txt`. No random numbers. `related/dessert` is not changed.
