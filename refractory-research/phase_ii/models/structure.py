"""Two-phase conduction: rigorous bounds and structural models.

All functions take phase conductivities (W/mK) and the volume fraction f2 of phase 2.
Wiener bounds hold for ANY microstructure; Hashin-Shtrikman bounds for any ISOTROPIC one.
These bounds are the independent check that the candidate evaluator may never violate.
"""
from __future__ import annotations

import math


def series(k1, k2, f2):
    return 1.0 / ((1 - f2) / k1 + f2 / k2)


def parallel(k1, k2, f2):
    return (1 - f2) * k1 + f2 * k2


def maxwell(k_cont, k_disp, f_disp):
    """Maxwell-Eucken, continuous phase k_cont with dispersed spheres (= one HS bound)."""
    return k_cont * (2 * k_cont + k_disp - 2 * f_disp * (k_cont - k_disp)) / (
        2 * k_cont + k_disp + f_disp * (k_cont - k_disp))


def hs_bounds(k1, k2, f2):
    a, b = maxwell(k1, k2, f2), maxwell(k2, k1, 1 - f2)
    return min(a, b), max(a, b)


def emt(k1, k2, f2):
    """Landauer/Bruggeman symmetric effective-medium theory (spherical grains)."""
    b = (3 * (1 - f2) - 1) * k1 + (3 * f2 - 1) * k2
    return (b + math.sqrt(b * b + 8 * k1 * k2)) / 4.0


def zbs(k_gas, k_solid, porosity, shape=1.25, contact=0.0):
    """Zehner-Bauer-Schluender stagnant-bed conductivity without the radiation term.

    k_gas: gas conductivity in the inter-particle void (already Knudsen-corrected).
    shape: C in B = C ((1-phi)/phi)^(10/9); 1.25 spheres, 2.5 cylinders, 1.4 broken grains.
    contact: flattening (area-contact) fraction phi_c, 0 for point contacts.
    """
    phi = porosity
    kp = k_solid / k_gas
    B = shape * ((1 - phi) / phi) ** (10.0 / 9.0)
    N = 1 - B / kp
    kc = 2 / N * (B / N ** 2 * (kp - 1) / kp * math.log(kp / B) - (B + 1) / 2 - (B - 1) / N)
    s = math.sqrt(1 - phi)
    return k_gas * ((1 - s) + s * (contact * kp + (1 - contact) * kc))
