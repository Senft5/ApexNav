"""Air transport properties at ~1 atm from NIST WebBook data for N2, O2, Ar.

Provenance: data/raw/nist_webbook_{N2,O2,Ar}_isobar_0p101325MPa.tsv were downloaded
unchanged from https://webbook.nist.gov/cgi/fluid.cgi (isobaric, 0.101325 MPa,
300-1400 K, 50 K steps) on 2026-12-08.  Dry air is treated as
0.7812 N2 + 0.2095 O2 + 0.0093 Ar (mole fractions; CO2 and humidity neglected).
Mixture rules: Wilke (viscosity) and Wassiljewa with Mason-Saxena coefficients
(thermal conductivity).  SI units throughout; T in kelvin.
"""
from __future__ import annotations

import csv
import math
from functools import lru_cache
from pathlib import Path

import numpy as np

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
R_UNIVERSAL = 8.314462618  # J/(mol K)
P_ATM = 101325.0  # Pa
SPECIES = {  # mole fraction, molar mass kg/mol
    "N2": (0.7812, 28.0134e-3),
    "O2": (0.2095, 31.9988e-3),
    "Ar": (0.0093, 39.948e-3),
}
M_AIR = sum(x * m for x, m in SPECIES.values())  # kg/mol
T_MIN, T_MAX = 300.0, 1400.0


@lru_cache(maxsize=None)
def _table(species: str):
    path = RAW / f"nist_webbook_{species}_isobar_0p101325MPa.tsv"
    with open(path, newline="") as fh:
        rows = list(csv.reader(fh, delimiter="\t"))
    head = rows[0]
    i_t = head.index("Temperature (K)")
    i_k = head.index("Therm. Cond. (W/m*K)")
    i_mu = head.index("Viscosity (uPa*s)")
    i_cp = head.index("Cp (J/g*K)")
    i_cv = head.index("Cv (J/g*K)")
    arr = np.array([[float(r[i]) for i in (i_t, i_k, i_mu, i_cp, i_cv)] for r in rows[1:]])
    arr[:, 2] *= 1e-6  # uPa s -> Pa s
    arr[:, 3:] *= 1e3  # J/gK -> J/kgK
    return arr


def _interp(species: str, col: int, T):
    tab = _table(species)
    T = np.asarray(T, dtype=float)
    if np.any(T < T_MIN - 1e-9) or np.any(T > T_MAX + 1e-9):
        raise ValueError(f"T outside tabulated range {T_MIN}-{T_MAX} K (no silent extrapolation)")
    return np.interp(T, tab[:, 0], tab[:, col])


def _phi(mu_i, mu_j, m_i, m_j):
    return (1 + np.sqrt(mu_i / mu_j) * (m_j / m_i) ** 0.25) ** 2 / np.sqrt(8 * (1 + m_i / m_j))


def viscosity(T):
    """Dynamic viscosity of dry air, Pa s (Wilke mixing rule)."""
    names = list(SPECIES)
    mus = {n: _interp(n, 2, T) for n in names}
    out = 0.0
    for i in names:
        xi, mi = SPECIES[i]
        den = sum(SPECIES[j][0] * _phi(mus[i], mus[j], mi, SPECIES[j][1]) for j in names)
        out = out + xi * mus[i] / den
    return out


def conductivity(T):
    """Thermal conductivity of dry air at 1 atm, W/(m K) (Wassiljewa/Mason-Saxena)."""
    names = list(SPECIES)
    mus = {n: _interp(n, 2, T) for n in names}
    ks = {n: _interp(n, 1, T) for n in names}
    out = 0.0
    for i in names:
        xi, mi = SPECIES[i]
        den = sum(SPECIES[j][0] * _phi(mus[i], mus[j], mi, SPECIES[j][1]) for j in names)
        out = out + xi * ks[i] / den
    return out


def gamma(T):
    """Heat capacity ratio cp/cv of dry air (mass-weighted cp and cv)."""
    cp = cv = 0.0
    for n, (x, m) in SPECIES.items():
        w = x * m / M_AIR
        cp = cp + w * _interp(n, 3, T)
        cv = cv + w * _interp(n, 4, T)
    return cp / cv


def mean_free_path(T, p=P_ATM):
    """Viscosity-based mean free path, m:  l = (mu/p) * sqrt(pi R T / (2 M))."""
    T = np.asarray(T, dtype=float)
    return viscosity(T) / p * np.sqrt(math.pi * R_UNIVERSAL * T / (2 * M_AIR))


if __name__ == "__main__":
    for t in (300, 473.15, 673.15, 873.15, 973.15, 1089.15, 1273.15):
        print(f"T={t:8.2f} K  k={float(conductivity(t)):.5f} W/mK  mu={float(viscosity(t)):.3e} Pa s  "
              f"mfp={float(mean_free_path(t))*1e9:.1f} nm  gamma={float(gamma(t)):.3f}")
