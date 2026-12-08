"""Gas-phase conduction in small pores (Knudsen regime) - Kaganer relation.

k_g(D) = k_g0 / (1 + 2 beta Kn),  Kn = mean free path / D,
beta = (5 pi / 32) * (9 gamma - 5)/(gamma + 1) * (2 - alpha)/alpha
(Kaganer 1969; alpha = thermal accommodation coefficient, an uncertain input:
values 0.3-1.0 are explored as sensitivity, never fitted silently).
"""
from __future__ import annotations

import math

import numpy as np

from . import air


def beta(T, alpha: float = 1.0):
    g = air.gamma(T)
    return (5.0 * math.pi / 32.0) * (9.0 * g - 5.0) / (g + 1.0) * (2.0 - alpha) / alpha


def k_gas_pore(T, D_m, alpha: float = 1.0, p=air.P_ATM):
    """Conductivity of air confined in a pore of characteristic size D (m)."""
    kn = air.mean_free_path(T, p) / np.asarray(D_m, dtype=float)
    return air.conductivity(T) / (1.0 + 2.0 * beta(T, alpha) * kn)


def k_gas_distribution(T, D_m, vol_frac, alpha: float = 1.0, mode: str = "parallel"):
    """Pore-volume-weighted gas conductivity over a discrete pore-size distribution.

    mode="parallel" (arithmetic, upper bound: every pore class spans the wall) or
    "series" (harmonic, lower bound).  Real media lie between; large pores that
    percolate behave like the parallel bound.
    """
    D = np.asarray(D_m, dtype=float)
    f = np.asarray(vol_frac, dtype=float)
    f = f / f.sum()
    kg = k_gas_pore(T, D, alpha)
    if mode == "parallel":
        return float(np.sum(f * kg))
    if mode == "series":
        return float(1.0 / np.sum(f / kg))
    raise ValueError(mode)


def hydraulic_pore_diameter(rho_bulk, rho_solid, bet_m2_per_kg):
    """D_h = 4 V_pore / S = 4 (1/rho_bulk - 1/rho_solid) / BET  (m).

    A mean pore size from bulk density and specific surface; it under-weights large
    inter-agglomerate voids, so it is an optimistic (small) estimate for badly packed
    or cracked bodies.
    """
    return 4.0 * (1.0 / rho_bulk - 1.0 / rho_solid) / bet_m2_per_kg


def lognormal_pores(d50_m, gsd, n: int = 21):
    """Discrete volume-weighted lognormal pore distribution (diameters, fractions)."""
    if gsd <= 1.0 + 1e-9:
        return np.array([d50_m]), np.array([1.0])
    z = np.linspace(-3, 3, n)
    d = d50_m * np.exp(z * math.log(gsd))
    w = np.exp(-0.5 * z ** 2)
    return d, w / w.sum()
