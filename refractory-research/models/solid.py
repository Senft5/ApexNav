"""Solid-skeleton conduction of particulate nanoporous bodies (screening models).

Two independent descriptions are provided so one can be checked against the other:

1. Empirical power law (to be calibrated on measured boards):
       k_s(rho, T) = A * (rho / rho_ref)^alpha * f_T(T)
2. Contact-mechanics estimate for sphere packings (Batchelor-O'Brien / Chan-Tien form,
   exact for a simple-cubic array of spheres joined by small circular contacts):
       k_s = k_bulk(T) * (1 - porosity) * N_c * (a/R) / pi * xi * tau
   a from JKR adhesion (zero load) optionally plus residual Hertz load, xi = 1/(1 + l_ph/a)
   a phonon constriction factor, tau <= 1 a dead-end/tortuosity factor for open
   agglomerate networks (assumed range, not fitted).

f_T: the phonon conductivity of vitreous silica rises slowly with temperature.  Published
"apparent" fused-silica conductivities above ~700 K contain radiation, so f_T is treated
as an ASSUMED linear rise f_T = 1 + s*(T-300 K)/800 K with s in [0.3, 0.6] (default 0.45).
"""
from __future__ import annotations

import math

K_GLASS_300 = 1.38  # W/mK vitreous silica near 300 K (widely tabulated; +-5 %)


def f_T(T, s: float = 0.45):
    return 1.0 + s * (T - 300.0) / 800.0


def k_solid_powerlaw(rho, T, A, alpha, rho_ref=300.0, s=0.45):
    return A * (rho / rho_ref) ** alpha * f_T(T, s)


def jkr_contact_radius(R, work_adhesion=0.1, E=72e9, nu=0.17):
    """Zero-load JKR contact radius of two equal spheres of radius R (m)."""
    r_star = R / 2.0
    e_star = E / (2.0 * (1.0 - nu ** 2))
    k = 4.0 / 3.0 * e_star
    return (6.0 * math.pi * work_adhesion * r_star ** 2 / k) ** (1.0 / 3.0)


def hertz_contact_radius(R, force, E=72e9, nu=0.17):
    r_star = R / 2.0
    e_star = E / (2.0 * (1.0 - nu ** 2))
    return (3.0 * force * r_star / (4.0 * e_star)) ** (1.0 / 3.0)


def k_solid_contact(porosity, T, R, n_c=3.0, a_over_R=None, work_adhesion=0.1,
                    tau=0.5, l_phonon=0.6e-9, s=0.45):
    a = jkr_contact_radius(R, work_adhesion) if a_over_R is None else a_over_R * R
    xi = 1.0 / (1.0 + l_phonon / a)
    return K_GLASS_300 * f_T(T, s) * (1.0 - porosity) * n_c * (a / R) / math.pi * xi * tau
