"""Running of the SMASH couplings above the threshold m_rho, on top of dessert's Standard Model integrator.
lambda_H: dessert.extended with a tree-level jump delta0 at m_rho (three-loop SM running above).
lambda_Hsigma: one loop, 16 pi^2 dln lambda_Hsigma/dln mu = 12 lambda_H + 6 yt^2 - 9/2 g2^2 - 3/2 g'^2 (g'^2 = 3/5 g1^2).
lambda_sigma: one loop, portal part only, 16 pi^2 dlambda_sigma/dln mu = 8 lambda_Hsigma^2. Right-handed neutrinos left out."""
import math
import numpy as np
from scipy.optimize import brentq

MBAR = 2.435e18
P16 = 16 * math.pi ** 2
IN = (172.60, 125.20, 0.1180, 80.3692)          # dessert P7 row A


class Flow:
    def __init__(self, extended, matching, steps=2000, npts=361, mu_top=30 * MBAR, inputs=IN):
        self.ext, self.steps, self.IN = extended, steps, inputs
        self.X0 = matching.start(*inputs)
        self.MUS = np.logspace(math.log10(300), math.log10(mu_top), npts)
        self.x0 = np.repeat(np.atleast_2d(self.X0[0]), len(self.MUS), axis=0)

    def profile(self, mrho, d0, lam_s0=1e-10):
        x = self.ext.run(self.x0, self.IN[0], self.MUS, steps=self.steps, M_J=mrho, dlam=d0)["x"]
        g1, g2, yt, lH = x[:, 0], x[:, 1], x[:, 3], x[:, 4]
        on = self.MUS > mrho; lnmu = np.log(self.MUS)
        gam = (12 * lH + 6 * yt - 4.5 * g2 - 0.9 * g1) / P16
        I = np.concatenate([[0], np.cumsum(0.5 * (gam[1:] + gam[:-1]) * np.diff(lnmu))]); i0 = np.argmax(on); I -= I[i0]
        lHs = math.sqrt(d0 * lam_s0) * np.exp(I)
        dls = 8 * lHs ** 2 / P16
        ls = np.concatenate([[0], np.cumsum(0.5 * (dls[1:] + dls[:-1]) * np.diff(lnmu))]); ls = ls - ls[i0] + lam_s0
        return {"lH": lH, "delta": lHs ** 2 / ls, "ls_rel": ls / lam_s0, "on": on}

    def valley_min(self, mrho, d0):
        p = self.profile(mrho, d0)
        v = np.where(p["on"], p["lH"] - p["delta"], np.nan)
        k = int(np.nanargmin(v))
        return float(v[k]), float(self.MUS[k])

    def higgs_min(self, mrho, d0):
        p = self.profile(mrho, d0)
        return float(np.nanmin(np.where(p["on"], p["lH"], np.nan)))

    def delta_V2(self, mrho):
        return brentq(lambda d: self.valley_min(mrho, d)[0], 0.011, 0.25, xtol=1e-6)

    def f_inflaton(self, mrho, d0):
        """lambda_tilde_sigma / lambda_sigma0 = (1 - delta/lambda_H) * lambda_sigma/lambda_sigma0, as a function of mu."""
        p = self.profile(mrho, d0)
        f = np.where(p["on"], (1 - p["delta"] / p["lH"]) * p["ls_rel"], np.nan)
        MUS = self.MUS
        return lambda mu: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), np.log(MUS), np.nan_to_num(f, nan=1.0))
