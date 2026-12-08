"""Rosseland-mean extinction and radiative conductivity of an optically thick medium."""
from __future__ import annotations

import math

import numpy as np

SIGMA = 5.670374419e-8  # W/(m2 K4)
C2 = 1.438776877e-2  # m K (second radiation constant)


def dplanck_dT_shape(wavelength_m, T):
    """Shape of d e_b,lambda / dT (unnormalised) - the Rosseland weighting function."""
    lam = np.asarray(wavelength_m, dtype=float)
    u = C2 / (lam * T)
    eu = np.exp(np.clip(u, None, 700.0))
    return u * eu / (lam ** 5 * (eu - 1.0) ** 2)


def rosseland_mean(wavelength_m, e_lambda, T):
    """Rosseland mean of a spectral specific extinction (any units, e.g. m2/kg).

    1/e_R = int (1/e_lambda) w dlambda / int w dlambda,  w = d e_b,lambda/dT.
    The mean is taken over the supplied wavelength window only; the fraction of
    the weighting function covered is returned so the caller can judge truncation.
    """
    lam = np.asarray(wavelength_m, dtype=float)
    e = np.asarray(e_lambda, dtype=float)
    if np.any(e <= 0):
        raise ValueError("spectral extinction must be positive everywhere in the window")
    w = dplanck_dT_shape(lam, T)
    num = np.trapezoid(w, lam)
    den = np.trapezoid(w / e, lam)
    lam_full = np.geomspace(0.2e-6, 500e-6, 4000)
    covered = num / np.trapezoid(dplanck_dT_shape(lam_full, T), lam_full)
    return num / den, covered


def k_rad_rosseland(T, e_r_m2_kg, rho_kg_m3, n_eff: float = 1.0):
    """k_rad = 16 n^2 sigma T^3 / (3 e_R rho), W/(m K)."""
    return 16.0 * n_eff ** 2 * SIGMA * np.asarray(T, dtype=float) ** 3 / (3.0 * e_r_m2_kg * rho_kg_m3)


def rayleigh_specific_absorption(wavelength_m, n_complex, rho_particle):
    """Mass-specific absorption of particles much smaller than the wavelength, m2/kg.

    sigma_abs/m = (6 pi / (rho lambda)) Im[(m^2-1)/(m^2+2)]; scattering neglected.
    """
    m2 = np.asarray(n_complex, dtype=complex) ** 2
    return 6.0 * math.pi / (rho_particle * np.asarray(wavelength_m)) * ((m2 - 1) / (m2 + 2)).imag
