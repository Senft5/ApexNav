"""Water inventory and steam-pressure screening for first heating (NOT a safety proof).

Quasi-steady Darcy flow of an ideal gas (steam) generated uniformly in a slab drained
through one face (the other face sealed - worst case for a lining against a shell):

    d2(p^2)/dx2 = - 2 mu R T mdot / (M K)   ->   p_max^2 = p_0^2 + mu R T mdot L^2 / (M K)

mdot = water release rate per unit volume (kg m-3 s-1) = w_release * rho_dry * (dT/dt) / dT_window.
Permeability K from a capillary-bundle estimate  K = porosity * D^2 / (32 * tortuosity),
with a Klinkenberg slip correction factor (1 + 8 Kn) for sub-micron pores (optional).
All of these are order-of-magnitude screening relations; measured permeability, TGA
and a qualified dry-out schedule are required before any real firing.
"""
from __future__ import annotations

import math

R_GAS = 8.314462618
M_H2O = 18.015e-3


def steam_viscosity(T):
    """Dilute steam viscosity, Pa s (linear fit to IAPWS dilute-gas values 373-773 K, +-3 %)."""
    return 1.23e-5 + 4.07e-8 * (T - 373.15)


def permeability_capillary(porosity, D_m, tortuosity=3.0):
    return porosity * D_m ** 2 / (32.0 * tortuosity)


def steam_mean_free_path(T, p=101325.0):
    return steam_viscosity(T) / p * math.sqrt(math.pi * R_GAS * T / (2 * M_H2O))


def peak_pressure(rho_dry, w_release, heating_K_per_h, dT_window_K, L_m, porosity, D_m,
                  T_release=423.15, tortuosity=3.0, slip=True, p0=101325.0):
    """Peak absolute steam pressure (Pa) at the sealed face of a slab of thickness L."""
    mdot = w_release * rho_dry * (heating_K_per_h / 3600.0) / dT_window_K
    K = permeability_capillary(porosity, D_m, tortuosity)
    if slip:
        K *= 1.0 + 8.0 * steam_mean_free_path(T_release, p0) / D_m
    term = steam_viscosity(T_release) * R_GAS * T_release * mdot * L_m ** 2 / (M_H2O * K)
    return math.sqrt(p0 ** 2 + term), K


if __name__ == "__main__":
    print("case                         K(m2)      p_max-p0 (kPa)")
    cases = [
        ("dry-pressed SF, 2 % adsorbed", dict(rho_dry=400, w_release=0.02, D_m=0.4e-6, porosity=0.82)),
        ("vapour-cured SF, 12 % water", dict(rho_dry=400, w_release=0.12, D_m=0.4e-6, porosity=0.82)),
        ("mist-bonded SF, 30 % water", dict(rho_dry=400, w_release=0.30, D_m=0.4e-6, porosity=0.82)),
        ("fumed-silica board, 4 %", dict(rho_dry=320, w_release=0.04, D_m=0.06e-6, porosity=0.85)),
        ("dense castable ref, 6 %", dict(rho_dry=2300, w_release=0.06, D_m=0.05e-6, porosity=0.15)),
    ]
    for name, kw in cases:
        for rate in (50, 150):
            for L in (0.025, 0.075):
                p, K = peak_pressure(heating_K_per_h=rate, dT_window_K=100.0, L_m=L, **kw)
                print(f"{name:30s} {rate:4d} K/h L={L*1000:4.0f} mm  K={K:.2e}  dp={1e-3*(p-101325):8.2f} kPa")
