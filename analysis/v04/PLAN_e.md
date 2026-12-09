# Plan E (I-0004): the offset of the hyperbola derived from the beta functions

Written and committed on 2026-12-09 before the script was written; nothing of it has been computed. `derive_c0.py` asserts the SHA-256 of this file.

## The derivation to be tested

With t = ln(mu), P = 16 pi^2, and the valley of `analysis/fastrun.py::valley`: delta' = delta (2 gamma - 8 delta / P),
gamma = (12 lambda + 6 y - 4.5 a2 - 0.9 a1) / P (a_i = g_i^2, y = y_t^2). The cancelled factor is c = 1 - delta/lambda, so
c' = (1 - c) h with h = beta_lambda/lambda - 2 gamma + 8 delta / P. At the critical scale of V2, c = 0 and c' = 0, hence h = 0, and
c'' = h', c''' = h''. Near it c = (h'/2) L^2 + (h''/6) L^3, so dln(c)/dL = 2/L + h''/(3 h') to first order. The valley factor is
f = c x (singlet quartic ratio), and dln(singlet quartic)/dL = 8 delta / P. Therefore

    dln(f)/dL = 2/L - c0,     c0 = -h''/(3 h') - 8 delta*/P,

with h' and h'' the derivatives along the flow at mu*. They are evaluated with the **one-loop** beta functions of the Standard Model in
(a1, a2, a3, y, lambda) (SU(5) normalisation of a1), starting from the engine's couplings at mu*:
da1 = 8.2 a1^2/P, da2 = -(19/3) a2^2/P, da3 = -14 a3^2/P, dy = y (9 y - 1.7 a1 - 4.5 a2 - 16 a3)/P,
dlambda = [24 lambda^2 + 12 lambda y - 6 y^2 - 3 lambda (3 a2 + 0.6 a1) + 0.375 (2 a2^2 + (a2 + 0.6 a1)^2)]/P, ddelta as above, delta* = lambda*.
The flow is integrated by RK4 over t* - 0.5 to t* + 0.5 in 200 steps and h' and h'' are read from a quartic fit of h(t) on that interval.

## Frozen

20 profiles from `numpy.random.default_rng(20261220)`: M_t ~ N(172.60, 0.54), M_h ~ N(125.13, 0.11), alpha_s ~ N(0.1180, 0.0009),
m_rho log-uniform in [5e5, 5e7] GeV; profiles refused by the V2 solver or with mu* at or above 1e16 GeV are counted and left out (the domain of
gate D4r). The value to compare with is 0.0204, read off the profiles in `shape.py` and used by the forward model.

## Gates

| gate | passes if |
| --- | --- |
| E1 | the median of the derived c0 over the profiles is within 15 % of 0.0204 |
| E2 | reported, not a gate: the range of the derived c0, its two parts (-h''/(3h') and -8 delta*/P), and the one-loop value of h at mu* (zero if the one-loop flow agreed with the engine's) |

## What each outcome means

E1 passes: the constant is derived at one loop and the forward model has no fitted number left in its tilt. E1 fails: the constant stays read off
the profiles; the difference is reported as the size of what the one-loop expansion around mu* misses (higher loops, or the range L = 4 to 12 over
which 0.0204 was read against the local expansion at L = 0). One repair round is allowed: the same expression with the engine's own derivatives.

## Reproduce

`python analysis/v04/derive_c0.py`; `derive_c0_output.txt`.
