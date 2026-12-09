"""Non-minimally coupled quartic inflation (metric formulation), single field: U = lam phi^4 / (4 Omega^4), Omega^2 = 1 + xi phi^2/M^2.
Optional running quartic lam(mu) with mu = phi/Omega (prescription II) or mu = phi (prescription I).
Returns, for each xi: lam fixed by A_s, n_s, r, H at the pivot, field value. Units: reduced Planck mass M = 2.435e18 GeV."""
import math
import numpy as np
from scipy.optimize import brentq

M = 2.435e18
A_S = 2.1e-9            # from memory (Planck), L0


def model(xi, lamfun=None, presc="II"):
    """lamfun(mu) -> relative quartic factor f(mu) (lam = lam0 * f); None means constant."""
    phi = np.geomspace(1e-3 * M, 200 * M, 20000)
    Om2 = 1 + xi * phi ** 2 / M ** 2
    if lamfun is None:
        f = np.ones_like(phi)
    else:
        mu = phi / np.sqrt(Om2) if presc == "II" else phi
        f = lamfun(mu)
    U = f * phi ** 4 / (4 * Om2 ** 2)                      # per unit lam0
    dchi = np.sqrt(Om2 + 6 * xi ** 2 * phi ** 2 / M ** 2) / Om2  # dchi/dphi
    lnU = np.log(np.maximum(U, 1e-300))
    dlnU = np.gradient(lnU, phi)
    eps = 0.5 * M ** 2 * (dlnU / dchi) ** 2
    # eta = M^2 U_chichi / U
    Uc = np.gradient(U, phi) / dchi
    Ucc = np.gradient(Uc, phi) / dchi
    eta = M ** 2 * Ucc / U
    ok = np.isfinite(eps) & (U > 0)
    # end of inflation: largest phi with eps >= 1 below the plateau region, scanning from small phi
    small = ok & (eps < 1)
    iend = int(np.argmax(small))            # first field value (from small phi) where slow roll holds
    # e-folds N(phi) = int_{phi_end}^{phi} U dchi^2 / (M^2 U_phi) dphi = int dchi * dchi /(M^2 dlnU) dphi
    integrand = np.where(ok, dchi ** 2 / (M ** 2 * dlnU), 0.0)
    N = np.concatenate([[0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(phi))])
    N = N - N[iend]
    out = {}
    for Nst in (50, 55, 60):
        k = int(np.argmax(N >= Nst))
        if k == 0:
            out[Nst] = None
            continue
        e, et = eps[k], eta[k]
        lam0 = A_S * 24 * math.pi ** 2 * M ** 4 * e / U[k]
        H = math.sqrt(lam0 * U[k] / 3) / M
        out[Nst] = {"n_s": 1 - 6 * e + 2 * et, "r": 16 * e, "lam0": lam0, "H": H, "phi": phi[k], "mu": phi[k] / math.sqrt(Om2[k])}
    return out

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
