"""Gate A1 of I-0002: the mixing angle of C-0013 against the diagonalisation of the tree-level mass matrix.

Standard library only, so it runs in the validator's suite as well."""
import math
import unittest

V = 246.22
M_H = 125.20


def mixing_angle(m_rho, f_a, delta):
    """Exact angle of the 2x2 mass matrix of (h, rho) for SMASH's tree-level potential, with lam_sigma and lam_Hsigma
    set by m_rho, f_A and delta (C-0004), and lam_H set by the light eigenvalue being m_h^2."""
    lam_s = m_rho ** 2 / (2 * f_a ** 2)
    lam_hs = -math.sqrt(delta * lam_s)
    m_rr = 2 * lam_s * f_a ** 2
    m_hr = 2 * lam_hs * V * f_a
    # light eigenvalue = m_h^2 fixes M_hh: (M_hh - m_h^2)(M_rr - m_h^2) = M_hr^2
    m_hh = M_H ** 2 + m_hr ** 2 / (m_rr - M_H ** 2)
    return 0.5 * math.atan2(2 * m_hr, m_rr - m_hh), lam_hs


class Mixing(unittest.TestCase):
    def test_angle_matches_c0013_within_one_percent(self):
        # the fixed points of C-0012 span m_rho 6e5 to 4.5e7 GeV, delta 0.067 to 0.089, f_A 3e10 to 1.2e11 GeV
        for m_rho, f_a, delta in ((5.96e5, 3e10, 0.0674), (1.324e6, 7e10, 0.0713), (4.467e7, 1.2e11, 0.0890),
                                  (1e4, 3e10, 0.048), (1e8, 1.2e11, 0.093)):
            with self.subTest(m_rho=m_rho):
                theta, lam_hs = mixing_angle(m_rho, f_a, delta)
                formula = -math.sqrt(2 * delta) * V / m_rho
                self.assertAlmostEqual(theta / formula, 1.0, delta=0.01)
                self.assertAlmostEqual(lam_hs / (-math.sqrt(delta / 2) * m_rho / f_a), 1.0, places=12)

    def test_angle_does_not_depend_on_f_a(self):
        a = mixing_angle(1.324e6, 3e10, 0.0713)[0]
        b = mixing_angle(1.324e6, 1.2e11, 0.0713)[0]
        self.assertAlmostEqual(a / b, 1.0, places=9)


if __name__ == "__main__":
    unittest.main()
