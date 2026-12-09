# Test "V2 on / off" (step 1 of the list after I-0002)

Written 2026-12-09, before any run, on `research/v2-onoff` (from `version/0.2`, add7e40).

**Question.** Does the V2 condition (min over mu of the valley quartic = 0) change the inflationary observables n_s and r compared with the same
model without it? If not, V2 only fixes a parameter (delta) that cannot be observed and the map of 0.3 draws SMASH, not V2.

**Method.** Same engine, inputs M_t 172.60, M_h 125.13, alpha_s 0.1180, M_W 80.3625, extended grid to 300 M_P, f_A = 7e10 GeV, N = 55,
xi in {0.05, 0.1, 0.3, 1}, both prescriptions. The valley factor is lam_sigma(mu)/lam_sigma(m_rho) * (1 - delta(mu)/lam_H(mu)). For each case the
fixed point m_rho = sqrt(2 lam0) f_A is re-solved with delta = s * delta0**(m_rho), s in {0, 0.5, 0.8, 1.0, 1.2}. s = 1 is V2; s = 0 is the
reference with no portal (constant quartic); s > 1 makes the valley quartic negative near mu* (unstable): reported if the potential has no inflation
and not used as a comparison otherwise. Command: `python analysis/v03/onoff.py`.

**Prediction.**
- Prescription II: V2 on against off (s = 1 vs s = 0) changes n_s by less than 0.002 and r by less than 20 % for xi >= 0.1; the pivot is at 1 to 3 M_P where
  delta(mu)/lam_H still varies slowly. A change of m_rho (not of the observables) of a factor 2 to 5 is possible.
- Prescription I: the pivot is at 18 to 24 M_P, after lam_H has turned back up and delta(mu) has run; there V2 on against off changes n_s by more than 0.002.
- Reading: if both prescriptions stay below 0.002 in n_s and 20 % in r, V2 has no observable content beyond the choice of m_rho, and the map must say so.
  If prescription II changes by more than that, V2 is a prediction there.
- The gate is the tolerance above, fixed now. Outputs: `analysis/v03/onoff_output.txt`, `onoff.json`.

## Amendment 1 (2026-12-09, after the first run, which is kept as it was: `onoff_output.txt` of commit with this amendment's parent)

The plan said that s > 1 makes the valley quartic negative. It is the other way round, as the first run showed (no inflation at s = 0.5 and 0.8): below
the V2 threshold the portal does not lift the Standard Model's negative quartic, so the valley quartic is negative near mu* and there is no inflation along
the valley; above it the quartic is positive everywhere. The allowed family is s >= 1 and V2 is its lower edge. "V2 off" therefore means s > 1, and the
reference s = 0 is a constant quartic (no portal, no Higgs instability), not a physical competitor. The gate and the tolerances are unchanged
(0.002 in n_s, 20 % in r); the comparison added is s = 1 against s in {1.1, 1.2, 1.3, 1.4, 1.5}, with delta0**(1.0) <= 0.1 as the upper end SMASH names
(delta of order 1e-3 to 1e-1).
