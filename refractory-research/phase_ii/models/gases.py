"""Gas conduction in pores for several gases, pressures and Knudsen forms.

Air properties come from Phase I (models/air.py, NIST tables).  Argon uses a power-law
fit to NIST WebBook values (k = 0.0177 W/mK at 300 K, 0.0427 at 1000 K) and a Sutherland
viscosity (mu0 = 2.125e-5 Pa s at 273.15 K, S = 144 K); labelled DERIVED from textbook data.
Mean free path: lambda = (mu/p) sqrt(pi R T / (2 M)).

Knudsen forms (model-form uncertainty is reported, not hidden):
  kaganer : k = k0 / (1 + 2 beta Kn), beta from accommodation alpha (Phase I form)
  simple  : k = k0 / (1 + 2 * 1.5 Kn)  (beta = 1.5, common aerogel-literature value for air)
"""
from __future__ import annotations

import math

import numpy as np

from models import air as _air  # Phase I, read-only

R = 8.314462618
P_ATM = 101325.0
GASES = ("air", "argon")


def _clamp(T):
    """Phase I air tables cover 300-1400 K; 293 K points are evaluated at 300 K (<1 % effect)."""
    return min(max(float(T), 300.0), 1400.0)


def k0(gas: str, T):
    T = _clamp(T) if gas == "air" else T
    if gas == "air":
        return float(_air.conductivity(T))
    if gas == "argon":
        return 0.0177 * (T / 300.0) ** 0.7313
    raise ValueError(gas)


def gamma(gas: str, T):
    return float(_air.gamma(_clamp(T))) if gas == "air" else 5.0 / 3.0


def mean_free_path(gas: str, T, p=P_ATM):
    if gas == "air":
        return float(_air.mean_free_path(_clamp(T), p))
    mu = 2.125e-5 * (T / 273.15) ** 1.5 * (273.15 + 144.0) / (T + 144.0)
    return mu / p * math.sqrt(math.pi * R * T / (2 * 39.948e-3))


def beta(gas: str, T, alpha=1.0):
    g = gamma(gas, T)
    return (5 * math.pi / 32) * (9 * g - 5) / (g + 1) * (2 - alpha) / alpha


def k_pore(gas: str, T, D_m, p=P_ATM, alpha=1.0, form="kaganer"):
    """Conductivity of gas confined in a pore of size D (m).  D may be an array."""
    kn = mean_free_path(gas, T, p) / np.asarray(D_m, dtype=float)
    b = beta(gas, T, alpha) if form == "kaganer" else 1.5
    return k0(gas, T) / (1.0 + 2.0 * b * kn)


def k_pore_lognormal(gas, T, d50_m, gsd=2.0, p=P_ATM, alpha=1.0, mode="parallel"):
    """Pore-volume-weighted gas conductivity over a lognormal pore-volume distribution."""
    z = np.linspace(-3, 3, 25)
    d = d50_m * np.exp(z * math.log(max(gsd, 1.0 + 1e-9)))
    w = np.exp(-0.5 * z ** 2)
    w /= w.sum()
    kg = k_pore(gas, T, d, p, alpha)
    return float(np.sum(w * kg)) if mode == "parallel" else float(1.0 / np.sum(w / kg))
