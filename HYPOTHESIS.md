# AVED: the hypothesis

**Version:** 0.13.0

**Status:** a research programme, not a confirmed theory. Unpublished and not peer reviewed.

This file holds the current formulation and nothing else: no number that a record holds, no history. A change to the statement below is a decision (`decisions/`) with `formulation: changed`; the version that introduced it shows it in [VERSIONS.md](VERSIONS.md). A new result that leaves the statement unchanged is recorded without that field.

## Statement

**H-001 v1, "One tangency point"** (the author, 2026-12-09, D-0010).

**Thesis.** If the scalar potential of the desert satisfies FOUNDATION, its quartic form becomes degenerate (touches zero) at exactly one scale mu*. Then the inflationary observables depend on the desert only through mu* and the slope constant c0: near mu* the valley quartic has a double zero, giving the tilt d ln f/dL = 2/L - c0 with L = ln(mu/mu*). The axion scale, the portal, the singlet symmetry and the KSVZ quark reach n_s and r only through mu*; the neutrino Yukawas reach them as well, in the Jordan scale only.

**Assumptions (not claims):**

- A1. FOUNDATION (criticality) is a postulate (C-0006 for its two-field reading, V2).
- A2. Given A1 and the measured top mass, the desert is inhabited. This is a conditional consequence: the Standard Model alone needs a top mass of about 170.9 GeV, about 2 sigma below the measured one (the number is from outside, L1, T-0024; C-0011 holds the Standard Model alone unstable at the central inputs). The resident need not be sigma.
- A3. The inflaton is the valley direction, HHSI (C-0007).
- A4. How much running the inflaton feels is open (Q-0012, Q-0020). With the quartic frozen above the Planck mass, 2 to 4 % of the Jordan-scale shift of n_s survives for xi up to 0.15 and up to 24 % at xi near 1 (C-0035): the Jordan reading rests on running above the Planck mass, where the field is trans-Planckian but the energy density is not.

**Conjecture** (T-0022). The thesis holds for every smooth resident that satisfies the general condition V3: for fields with squared magnitudes a_i >= 0 and quartic form sum Lambda_ij a_i a_j, the minimum over mu of the minimum over the simplex of a^T Lambda(mu) a is zero. One field gives V1, two fields with lambda_Hsigma < 0 give det Lambda = 0, V2.

**What decides.** r. About 0.028 to 0.035 means the inflaton feels the running, which would be an indirect sign of running above the Planck scale; about 0.004 to 0.02 means the Einstein reading.

**Falsifiers.** r below about 0.012 (the Jordan reading falls, the thesis stands); n_s settling near 0.965 with r 0.004 to 0.02 (the Einstein reading, the thesis unaffected); a smooth resident satisfying V3 whose tilt exponent is not 2, or whose sky depends on more than mu* and c0 (the thesis or the conjecture is false); a run with published gravitational coefficients above the Planck mass that removes the Jordan shift (the Jordan reading needs special physics there); a top mass settling near 170.9 GeV (A2 loses its support); a haloscope signal in the window (the resident is the Peccei-Quinn field) or none over the whole window (it is not, or out of reach).

**Novelty.** None is claimed until Gildener and Weinberg (1976) and Froggatt and Nielsen (1996) are read, recorded as sources, and D-0005 is checked against them.

### The operational programme

The three meters below are how the thesis is tested; they are not a second statement. The text is the V2 draft of version 0.1, kept unchanged.

Three independent meters, the top-quark mass (through the threshold δ that makes the flattest valley of the potential just touch zero, FOUNDATION read as V2), the axion mass (through the Peccei-Quinn scale v_σ) and the cosmic microwave background (through λ_σ in HHSI inflation, given ξ_σ), pin one resident of the class "scalar with a vacuum value", the SMASH field σ, to one place on the Compton line between m_t and M_Pl. If no allowed combination closes, that resident is excluded as the filler of the desert at that axion mass (D-0004).

Unknowns: v_σ, λ_σ, λ_Hσ (negative), ξ_σ (Q-0006). Conditions: V2, the amplitude A_s, the axion abundance; one parameter stays free, ξ_σ, read through r. Derived: the resident's mass M_σ and the threshold δ = λ_Hσ²/λ_σ, in the forms printed by SMASH (C-0004), not in recalled ones. Every prediction is shown under both renormalisation prescriptions of inflation until Q-0008 is closed.

## What is assumed

- C-0006: FOUNDATION as V2, min over μ of λ̃_H = λ_H − λ_Hσ²/λ_σ is zero (replaces C-0001, F1, withdrawn by D-0004).
- C-0007: inflation in the HHSI branch, λ_Hσ < 0.
- C-0002: one resident, the SMASH field σ.
- C-0003: m_A(f_A) from the QCD topological susceptibility, with v_σ = f_A.
- C-0004: the forms of M_σ and δλ printed by SMASH.
- C-0005: the top-mass definition as an explicit switch.

## What would refute it

D-0002, fixed before any computation: for each axion mass, the λ_Hσ predicted from δλ and λ_σ must satisfy vacuum stability, perturbativity up to M_Pl, the constraints of the chosen inflation branch and the dark-matter abundance; if no λ_σ allowed by the CMB satisfies all of them, the class member is excluded at that m_A.

## What is meant by the words

- **The desert**: the range of energies between the top-quark mass and the reduced Planck scale, in which no particle has been observed.
- **V1 / V2**: FOUNDATION as min λ_H = 0 (V1) or as min of the flattest-valley quartic λ̃_H = 0 (V2); identical in the Standard Model.
- **Prescription I / II**: the renormalisation scale during inflation, μ = φ (I) or μ = φ/Ω (II).
- **D**: the transfer to λ(M_Pl) from everything beyond the Standard Model; "empty" means |D| < B = 0.0019 (DESSERT).
- **Meter**: a measured quantity that, through stated assumptions, fixes one unknown of the resident.
- **Compton line**: the resident's mass M_σ, read as a place between m_t and M_Pl.
- **Oasis / mirage**: a point of the map where every condition of D-0002 holds / where no allowed λ_σ closes.

## What remains

1. Q-0012: the share of the running that the inflaton feels, between the Einstein scale (none) and the Jordan scale (all). Given the share, the chain from V2 to (n_s, r) is a result, its expressions reproduce printed numbers of the literature, and the predictions are sealed (D-0006, `sealed/PREDICTIONS-2026-12.md`). The share is fixed by no calculation inside the model; a measurement of r fixes it.
2. The neutrino Yukawas are bounded by V2 (C-0046) and move the Jordan-scale numbers along the way, r down and then up (C-0047; addendum to the seal, D-0007). Open: running Yukawas, and a leptogenesis computation for the spectrum C-0048 points to.
3. The KSVZ quark in the running is below the input errors (C-0049). For the quark and alpha_s, r follows mu* (C-0050). Along the Yukawas the closed forward model fails beyond y4 near 0.004; the numerical model stands.
4. A likelihood analysis with public chains; LiteBIRD and the axion-side experiments in their own sources (Q-0005).
5. Q-0010: what the scalar is. Q-0002, Q-0007: the numbers of the master prompt against the sources.
6. T-0013 (one-loop matching), T-0014 (refit with the two-loop portal, source records), T-0007 (the valley in two fields: checks the single-field approximation, not the share).
7. The outside numbers of the H-001 prompt: sections 3.1 and 3.2 reproduced (C-0055); 3.3 to 3.5 and a node artifact of the old inflation code to re-scan (T-0024, T-0025).
8. The conjecture is a theorem under four stated assumptions, to first order in L (C-0058); its assumption that the inflaton follows the valley is T-0007. T-0022 (the triplet), T-0024 (the outside numbers and the two predecessors, which stand between the thesis and a claim of novelty), T-0021 (notation).

What is and is not new is recorded in D-0005: the mathematics of the chain is published; V2 on the valley and what it fixes are this project's.

Names: "prescription I" in this file is the Jordan scale (mu = phi) and "prescription II" the Einstein scale (mu = phi/Omega); the literature numbers them the other way (S-0024).
