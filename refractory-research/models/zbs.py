"""Zehner-Bauer-Schluender (ZBS) model for the effective conductivity of a packed bed of
spheres in a gas, including the Smoluchowski (Knudsen) effect in the gas gap, radiation
between particles and flattened contacts (as given in the VDI Heat Atlas, section on
packed beds / Tsotsas).  Used here as an INDEPENDENT cross-check of the additive
solid+gas+radiation model for packings of discrete sub-micron spheres (silica fume).

Validated range of ZBS is porosity ~0.26-0.6; values printed for higher porosity are an
extrapolation and are labelled as such by the caller.
"""
from __future__ import annotations

import math

from . import air

SIGMA = 5.670374419e-8


def modified_mean_free_path(T, accommodation=1.0, p=air.P_ATM):
    """l = 2 (2-a)/a * sqrt(2 pi R T / M) * k_f / (p (2 cp - R/M)),  m."""
    Rs = air.R_UNIVERSAL / air.M_AIR
    k_f = float(air.conductivity(T))
    g = float(air.gamma(T))
    cp = g / (g - 1.0) * Rs
    return 2.0 * (2.0 - accommodation) / accommodation * math.sqrt(2 * math.pi * Rs * T) * k_f / (p * (2 * cp - Rs))


def zbs(T, d_p, porosity, k_p, phi_contact=0.0, emissivity=None, accommodation=1.0, C_f=1.25):
    """Effective bed conductivity W/(m K).  emissivity=None switches radiation off
    (use when radiation is handled separately by the Rosseland term)."""
    k_f = float(air.conductivity(T))
    psi = porosity
    kap_p = k_p / k_f
    kap_G = 1.0 / (1.0 + modified_mean_free_path(T, accommodation) / d_p)
    kap_r = 0.0 if emissivity is None else 4 * SIGMA / (2 / emissivity - 1) * T ** 3 * d_p / k_f
    B = C_f * ((1 - psi) / psi) ** (10.0 / 9.0)
    N = (1 / kap_G) * (1 + (kap_r - B * kap_G) / kap_p) - B * (1 / kap_G - 1) * (1 + kap_r / kap_p)
    kap_c = (2 / N) * (B * (kap_p + kap_r - 1) / (N ** 2 * kap_G * kap_p)
                       * math.log((kap_p + kap_r) / (B * (kap_G + (1 - kap_G) * (kap_p + kap_r))))
                       + (B + 1) / (2 * B) * (kap_r / kap_G - B * (1 + (1 - kap_G) / kap_G * kap_r))
                       - (B - 1) / (N * kap_G))
    s = math.sqrt(1 - psi)
    return k_f * ((1 - s) * psi * (1.0 / (psi - 1 + 1 / kap_G) + kap_r)
                  + s * (phi_contact * kap_p + (1 - phi_contact) * kap_c))


if __name__ == "__main__":
    # textbook sanity value: 1 mm glass beads (k_p ~ 1.0) in air at 300 K, porosity 0.4 -> ~0.16-0.2 W/mK
    print("glass beads 1 mm, 300 K:", round(zbs(300, 1e-3, 0.4, 1.0), 4))
    for d in (0.15e-6, 0.3e-6, 1e-6, 10e-6):
        for psi in (0.5, 0.6, 0.7, 0.8):
            for T in (300.0, 1089.15):
                kp = 1.38 * (1 + 0.45 * (T - 300) / 800)
                print(f"d={d*1e6:5.2f} um psi={psi} T={T:7.1f}  k_ZBS(no rad, phi=0)={zbs(T, d, psi, kp):.4f}"
                      f"  phi=0.005: {zbs(T, d, psi, kp, phi_contact=0.005):.4f}")
