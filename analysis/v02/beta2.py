"""Two-loop beta functions of the scalar couplings of SMASH, transcribed from LaTeX.

Source: appendix "Two-loop beta functions" of the SMASH paper (arXiv:1610.01639),
external/arxiv/1610.01639/SMASHJCAP_re3vised.tex, section at l.2361.  Transcribed:
  beta_{lambda_H} (extra terms only, i.e. without beta^SM)   l.2432-2440
  beta_{lambda_sigma}                                         l.2466-2472
  beta_{lambda_{H sigma}}                                     l.2478-2499

CONVENTION (from the source)
  The paper states, in the main text, l.962:
      "\\frac{d \\lambda_\\sigma}{d \\ln \\mu} = \\frac{1}{16\\pi^2}\\(-\\sum_iY_{ii}^4- 6 y^4+ 20\\lambda_\\sigma^2 +8\\lambda_{H\\sigma}^2 + ... \\)"
  and l.1140:
      "\\frac{d \\lambda_H}{d\\ln \\mu}=\\frac{1}{16\\pi^2}\\(12 y_t^2 \\lambda_H+24 \\lambda_H^2-6 y_t^4 \\) + ..."
  so beta_g = d g / d ln(mu).  This module returns d/d ln(mu), NOT d/d ln(mu^2).
  The normalisation of g_1 is NOT stated in the appendix.  It is inferred, not quoted:
  l.2409 has "-\\frac{9}{20} F g_1^2" and l.2478 "-\\frac{9 g_1^2}{10}" for the
  lepton and Higgs couplings, which is the SU(5)/GUT normalisation
  g_1^2 = (5/3) g'^2 (the SM beta of y_t has -17/20 g_1^2 there).  g1sq below is
  g_1^2 in the paper's normalisation, ytsq = y_t^2.  Inputs may be floats or numpy
  arrays (only arithmetic is used).

NOTATION (main text l.276-282, Lagrangian "L contains -[ ... ]")
  Y_u, Y_d  quark Yukawas (y_t, y_b are the third-family entries)
  G_ij      L_i H^dagger E_j : charged-lepton Yukawa matrix
  F_ij      L_i eps H N_j    : neutrino Yukawa matrix (lepton doublet - Higgs - N)
  Y_ij      (1/2) Y_ij sigma N_i N_j : Majorana-type Yukawa of sigma to the N
  y         y Qtilde sigma Q : Yukawa of sigma to the extra (KSVZ) quarks
  y_{Q_d}   sigma Q d_i      : neglected in the paper already
  The extra quarks Q, Qtilde have hypercharges +-q (l.2365); q = -1/3 by default.

REDUCTIONS APPLIED (each dropped term contains one of these)
  F = 0, G = 0, Y = 0 (all traces Tr[...] vanish), y = 0, y_b = 0.
  Everything else is kept: in particular the terms with q^2 that do not contain y
  (e.g. 18/125 g_1^4 q^2 (25 lam_H - 6 g_1^2 - 10 g_2^2) in beta_{lam_H},
  and +9/5 g_1^4 q^2 lam_Hs from -9/25 g_1^2 q^2 [g_1^2 (18 y^2 - 5 lam_Hs) - ...]).
  Dropped terms are listed in place as comment lines "# dropped (...)".

AMBIGUITIES OF THE LaTeX and their resolution
  * l.2470 "\\text{Tr}{FF}^{\\dagger }]" lacks "[": a typo, irrelevant (dropped, F = 0).
  * l.2491-2495: "\\left[" ... closed by "\\bigg]" : mismatched sizing commands, the
    bracket is the trace bracket lam_Hs [ g1^2(...) + ... - 8 Tr[Y^dag Y] lam_sigma ],
    every term of it contains a trace, so the whole bracket is dropped.
  * l.2483-2485 "\\left[ lam_H \\left[ lam_Hs \\left( ... \\bigg) - 144 lam_Hs^2 \\bigg]":
    lam_H [ lam_Hs ( ... ) - 144 lam_Hs^2 ].
  * l.2499 the final "\\bigg]" closes the whole two-loop bracket opened at l.2483.
  * l.2491 "- 9/25 g1^2 q^2 [ ... ]" is taken as a term of the outer two-loop bracket
    (not inside the lam_Hs [ ... ] bracket of l.2487-2489, which is closed at 2489).
"""

import math

_K = 16.0 * math.pi ** 2


# --------------------------------------------------------------------------
# beta_{lambda_H}, extra terms only (l.2432-2440)
# --------------------------------------------------------------------------
def _lam_H_extra_1(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q):
    """One-loop bracket (to be divided by 16 pi^2), l.2432."""
    t = 0.0
    t = t + 4 * lam_Hs ** 2                                  # l.2432: 4 \lambda_{H\sigma}^2
    # dropped (F): +4 Tr[FF^dag] lam_H                       l.2432
    # dropped (F): -2 Tr[FF^dag FF^dag]                      l.2432
    return t


def _lam_H_extra_2(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q):
    """Two-loop bracket (to be divided by (16 pi^2)^2), l.2432-2440.

    Structure: [ 18/125 g1^4 q^2 (25 lam_H - 6 g1^2 - 10 g2^2) - 40 ... ]
    """
    t = 0.0
    t = t + (18.0 / 125.0) * g1sq ** 2 * q ** 2 * (25 * lam_H - 6 * g1sq - 10 * g2sq)  # l.2432-2434: \frac{18}{125} g_1^4 q^2 (25\lambda_H - 6 g_1^2 - 10 g_2^2)
    t = t - 40 * lam_H * lam_Hs ** 2                         # l.2434: -40 \lambda_H \lambda_{H\sigma}^2
    t = t - 32 * lam_Hs ** 3                                 # l.2434: -32 \lambda_{H\sigma}^3
    # dropped (y): -24 y^2 lam_Hs^2                          l.2434
    # dropped (F): g1^2 (3/2 Tr[FF^dag] lam_H - 3/10 g2^2 Tr[FF^dag])   l.2434
    # dropped (F): +15/2 g2^2 Tr[FF^dag] lam_H               l.2436
    # dropped (F): -9/100 g1^4 Tr[FF^dag]                    l.2436
    # dropped (F): -3/4 g2^4 Tr[FF^dag]                      l.2436
    # dropped (G,F): -14 Tr[GG^dag FF^dag] lam_H             l.2436
    # dropped (F): -48 Tr[FF^dag] lam_H^2                    l.2436
    # dropped (F): -Tr[FF^dag FF^dag] lam_H                  l.2438
    # dropped (F,G): -2 Tr[FF^dag GG^dag GG^dag]             l.2438
    # dropped (F,G): -2 Tr[FF^dag FF^dag GG^dag]             l.2438
    # dropped (F): +10 Tr[FF^dag FF^dag FF^dag]              l.2438
    # dropped (Y,F): -3 Tr[Y^dag Y F^dag F] lam_H            l.2440
    # dropped (Y): -4 Tr[Y^dag Y] lam_Hs^2                   l.2440
    # dropped (Y,F): +2 Tr[Y^dag F^t F^* Y F^dag F]          l.2440
    # dropped (Y,F): +2 Tr[Y^dag Y F^dag F F^dag F]          l.2440
    return t


# --------------------------------------------------------------------------
# beta_{lambda_sigma} (l.2466-2472)
# --------------------------------------------------------------------------
def _lam_sigma_1(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q):
    """One-loop bracket, l.2466."""
    t = 0.0
    t = t + 8 * lam_Hs ** 2                                  # l.2466: 8 \lambda_{H\sigma}^2
    t = t + 20 * lam_s ** 2                                  # l.2466: 20 \lambda_\sigma^2
    # dropped (y): -6 y^4                                    l.2466
    # dropped (y): +12 y^2 lam_s                             l.2466
    # dropped (Y): +2 Tr[Y^dag Y] lam_s                      l.2466
    # dropped (Y): -Tr[YY^dag YY^dag]                        l.2466
    return t


def _lam_sigma_2(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q):
    """Two-loop bracket, l.2466-2472.

    Structure: [ lam_Hs^2 (48 g2^2 + 48/5 g1^2 - 48 y_b^2 - 80 lam_s - 48 y_t^2) + ... ]
    """
    t = 0.0
    t = t + lam_Hs ** 2 * (48 * g2sq                         # l.2466-2468: \lambda_{H\sigma}^2 (48 g_2^2
                           + (48.0 / 5.0) * g1sq             # l.2468: + \frac{48 g_1^2}{5}
                           # dropped (y_b): -48 y_b^2        l.2468
                           - 80 * lam_s                      # l.2468: - 80 \lambda_\sigma
                           - 48 * ytsq)                      # l.2468: - 48 y_t^2 )
    # dropped (y): +y^4 (6 lam_s - 32 g3^2)                  l.2468
    # dropped (y): +y^2 (80 g3^2 lam_s - 120 lam_s^2)        l.2468
    t = t - 64 * lam_Hs ** 3                                 # l.2468: -64 \lambda_{H\sigma}^3
    t = t - 240 * lam_s ** 3                                 # l.2468: -240 \lambda_\sigma^3
    # dropped (y): +24 y^6                                   l.2470
    # dropped (y): +36/5 g1^2 q^2 y^2 (5 lam_s - 2 y^2)      l.2470
    # dropped (G): -16 Tr[GG^dag] lam_Hs^2                   l.2470
    # dropped (F): -16 Tr[FF^dag] lam_Hs^2                   l.2470
    # dropped (Y,F): +4 Tr[F^dag F Y^dag Y Y^dag Y]          l.2470
    # dropped (Y,F): +lam_s (Tr[YY^dag YY^dag] - 6 Tr[Y^dag Y F^dag F])   l.2472
    # dropped (Y): +4 Tr[Y^dag Y Y^dag Y Y^dag Y]            l.2472
    # dropped (Y): -20 Tr[Y^dag Y] lam_s^2                   l.2472
    return t


# --------------------------------------------------------------------------
# beta_{lambda_{H sigma}} (l.2478-2499)
# --------------------------------------------------------------------------
def _lam_Hsigma_1(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q):
    """One-loop bracket, l.2478-2482."""
    t = 0.0
    t = t + lam_Hs * (                                       # l.2478: \lambda_{H\sigma} (
        # dropped (y_b): +6 y_b^2                            l.2478
        - 4.5 * g2sq                                         # l.2478: - \frac{9 g_2^2}{2}
        - 0.9 * g1sq                                         # l.2478: - \frac{9 g_1^2}{10}
        + 12 * lam_H                                         # l.2478: + 12 \lambda_H
        + 8 * lam_s                                          # l.2478: + 8 \lambda_\sigma
        + 6 * ytsq)                                          # l.2478: + 6 y_t^2   [ + 6 y^2 dropped (y) ]
    t = t + 8 * lam_Hs ** 2                                  # l.2479: +8 \lambda_{H\sigma}^2
    # dropped (G,F): +lam_Hs (2 Tr[GG^dag] + 2 Tr[FF^dag])   l.2479-2482
    # dropped (Y): +Tr[Y^dag Y] lam_Hs                       l.2482
    # dropped (Y,F): -2 Tr[Y^dag Y F^dag F]                  l.2482
    return t


def _lam_Hsigma_2(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q):
    """Two-loop bracket, l.2483-2499.

    Bracket structure as read:
      [ lam_H [ lam_Hs (72/5 g1^2 - 72 y_b^2 + 72 g2^2 - 72 y_t^2) - 144 lam_Hs^2 ]      l.2483-2485
        + lam_Hs^2 (6/5 g1^2 - 24 y_b^2 + 6 g2^2 - 96 lam_s - 24 y_t^2 - 24 y^2)         l.2485
        + lam_Hs [ g3^2 (...) + g1^2 (...) + g2^2 (...) + quartic terms ... ]            l.2487-2489
        - 60 lam_H^2 lam_Hs - 44 lam_Hs^3                                                l.2489-2491
        - 9/25 g1^2 q^2 [ g1^2 (18 y^2 - 5 lam_Hs) - 50 y^2 lam_Hs ]                     l.2491
        + lam_Hs [ g1^2 (...Tr) + g2^2 (...Tr) + ... all traces ]                        l.2491-2495
        - lam_Hs^2 [ 4 Tr[Y^dag Y] + 8 Tr[GG^dag] + 8 Tr[FF^dag] ]                       l.2497
        + trace terms ... ]                                                              l.2497-2499
    """
    t = 0.0
    # --- lam_H [ lam_Hs (...) - 144 lam_Hs^2 ]  (l.2483-2485)
    t = t + lam_H * (
        lam_Hs * ((72.0 / 5.0) * g1sq                        # l.2483: \lambda_{H\sigma} (\frac{72 g_1^2}{5}
                  # dropped (y_b): -72 y_b^2                 l.2483
                  + 72 * g2sq                                # l.2485: + 72 g_2^2
                  - 72 * ytsq)                               # l.2485: - 72 y_t^2 )
        - 144 * lam_Hs ** 2)                                 # l.2485: - 144 \lambda_{H\sigma}^2 ]
    # --- lam_Hs^2 (...)  (l.2485)
    t = t + lam_Hs ** 2 * ((6.0 / 5.0) * g1sq                # l.2485: \lambda_{H\sigma}^2 (\frac{6 g_1^2}{5}
                           # dropped (y_b): -24 y_b^2        l.2485
                           + 6 * g2sq                        # l.2485: + 6 g_2^2
                           - 96 * lam_s                      # l.2485: - 96 \lambda_\sigma
                           - 24 * ytsq)                      # l.2485: - 24 y_t^2   [ - 24 y^2 dropped (y) ]
    # --- lam_Hs [ ... ]  (l.2487-2489)
    # dropped (y_b,y): lam_Hs g3^2 (40 y_b^2 + 40 y_t^2 + 40 y^2): only 40 y_t^2 g3^2 survives, below
    t = t + lam_Hs * (
        g3sq * (40 * ytsq)                                   # l.2487: g_3^2 (40 y_b^2 + 40 y_t^2 + 40 y^2) -> 40 y_t^2 only
        # g1^2 (5 y_b^2/4 + 9 g2^2/8 + 17 y_t^2/4):
        + g1sq * ((9.0 / 8.0) * g2sq + (17.0 / 4.0) * ytsq)  # l.2487: g_1^2 (\frac{5 y_b^2}{4}[dropped] + \frac{9 g_2^2}{8} + \frac{17 y_t^2}{4})
        + g2sq * ((45.0 / 4.0) * ytsq)                       # l.2487: g_2^2 (\frac{45 y_b^2}{4}[dropped] + \frac{45 y_t^2}{4})
        # dropped (y_b): -21 y_b^2 y_t^2                     l.2489
        # dropped (y_b): -27/2 y_b^4                         l.2489
        + (1671.0 / 400.0) * g1sq ** 2                       # l.2489: + \frac{1671 g_1^4}{400}
        - (145.0 / 16.0) * g2sq ** 2                         # l.2489: - \frac{145 g_2^4}{16}
        - 40 * lam_s ** 2                                    # l.2489: - 40 \lambda_\sigma^2
        - (27.0 / 2.0) * ytsq ** 2)                          # l.2489: - \frac{27 y_t^4}{2}
    # dropped (y): -9 y^4 and -48 y^2 lam_s inside the same bracket   l.2489
    t = t - 60 * lam_H ** 2 * lam_Hs                         # l.2489: -60 \lambda_H^2 \lambda_{H\sigma}
    t = t - 44 * lam_Hs ** 3                                 # l.2491: -44 \lambda_{H\sigma}^3
    # -(9/25) g1^2 q^2 [ g1^2 (18 y^2 - 5 lam_Hs) - 50 y^2 lam_Hs ] at y = 0 (does NOT vanish):
    t = t - (9.0 / 25.0) * g1sq * q ** 2 * (g1sq * (-5 * lam_Hs))   # l.2491: -\frac{9}{25} g_1^2 q^2 [g_1^2 (18 y^2 [dropped] - 5\lambda_{H\sigma}) - 50 y^2 \lambda_{H\sigma} [dropped]]
    # dropped (G,F,Y): lam_Hs [ g1^2 (15/4 Tr[GG^dag] + 3/4 Tr[FF^dag]) + g2^2 (15/4 Tr[GG^dag] + 15/4 Tr[FF^dag])
    #                          - 9/2 Tr[GG^dag GG^dag] - 7 Tr[GG^dag FF^dag] - 9/2 Tr[FF^dag FF^dag]   l.2491-2493
    #                          - lam_H (24 Tr[GG^dag] + 24 Tr[FF^dag]) + 7/2 Tr[Y^dag Y F^dag F]       l.2495
    #                          - 3/2 Tr[YY^dag YY^dag] - 8 Tr[Y^dag Y] lam_s ]                         l.2495
    # dropped (Y,G,F): -lam_Hs^2 [ 4 Tr[Y^dag Y] + 8 Tr[GG^dag] + 8 Tr[FF^dag] ]   l.2497
    # dropped (Y,F): +5 Tr[F^dag F Y^dag Y Y^dag Y]          l.2497
    # dropped (Y,F): +4 Tr[Y^dag F^t F^* Y F^dag F]          l.2497
    # dropped (Y,F): +7 Tr[Y^dag Y F^dag F F^dag F]          l.2499
    # dropped (Y,F,G): -Tr[Y^dag Y F^dag G G^dag F]          l.2499
    return t


# --------------------------------------------------------------------------
# public interface
# --------------------------------------------------------------------------
def one_loop_parts(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q=-1.0 / 3.0):
    """(lam_H_extra, lam_sigma, lam_Hsigma) one-loop parts of d/d ln mu, including 1/(16 pi^2)."""
    a = (g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q)
    return (_lam_H_extra_1(*a) / _K, _lam_sigma_1(*a) / _K, _lam_Hsigma_1(*a) / _K)


def two_loop_parts(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q=-1.0 / 3.0):
    """(lam_H_extra, lam_sigma, lam_Hsigma) two-loop parts of d/d ln mu, including 1/(16 pi^2)^2."""
    a = (g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q)
    return (_lam_H_extra_2(*a) / _K ** 2, _lam_sigma_2(*a) / _K ** 2, _lam_Hsigma_2(*a) / _K ** 2)


def _total(i, args, q, loops):
    r = one_loop_parts(*args, q=q)[i]
    if loops >= 2:
        r = r + two_loop_parts(*args, q=q)[i]
    return r


def beta_lam_H_extra(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q=-1.0 / 3.0, loops=2):
    """Extra (beyond SM) part of d lam_H / d ln mu."""
    return _total(0, (g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s), q, loops)


def beta_lam_sigma(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q=-1.0 / 3.0, loops=2):
    """d lam_sigma / d ln mu."""
    return _total(1, (g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s), q, loops)


def beta_lam_Hsigma(g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s, q=-1.0 / 3.0, loops=2):
    """d lam_Hsigma / d ln mu."""
    return _total(2, (g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s), q, loops)
