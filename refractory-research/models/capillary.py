"""Capillary condensation at sphere-sphere contacts (pendular rings) and what a bond
grown there would do to strength and to solid conduction.  Screening geometry only.

Kelvin:  ln(RH) = -(gamma V_m / (R T)) * (1/r1 - 1/r2)   (zero contact angle, toroidal
meniscus between equal spheres of radius R; r1 meridional, r2 neck radius).
Ring volume ~ integral of the gap h(rho) = 2 (R - sqrt(R^2 - rho^2)) out to r2.
"""
from __future__ import annotations

import math

from scipy.optimize import brentq

GAMMA_W = 0.072      # N/m water, 25 C
VM_W = 1.805e-5      # m3/mol
R_GAS = 8.314462618


def ring(R, rh, T=298.15):
    """Return (filling angle rad, r1, r2, ring volume) for relative humidity rh (0-1)."""
    lam = GAMMA_W * VM_W / (R_GAS * T)
    target = -math.log(rh) / lam

    def f(beta):
        r1 = R * (1 / math.cos(beta) - 1)
        r2 = R * math.tan(beta) - r1
        return (1 / r1 - 1 / r2) - target

    hi = math.radians(52)
    if f(hi) > 0:  # Kelvin radius exceeds what a pendular ring can hold: pores fill
        raise ValueError("ring merges / pore space fills by capillary condensation at this RH")
    beta = brentq(f, 1e-4, hi)
    r1 = R * (1 / math.cos(beta) - 1)
    r2 = R * math.tan(beta) - r1
    # volume of gap out to r2 (exact integral of sphere caps)
    vol = 2 * math.pi * (R * r2 ** 2 - (2.0 / 3.0) * (R ** 3 - (R ** 2 - r2 ** 2) ** 1.5))
    return beta, r1, r2, vol


def water_uptake_wt(R, rh, n_c=3.0, rho_s=2250.0):
    """Capillary-condensed water as mass fraction of dry solid (contacts only)."""
    _, _, _, vol = ring(R, rh)
    v_p = 4.0 / 3.0 * math.pi * R ** 3
    return (n_c / 2.0) * vol / v_p * 1000.0 / rho_s


if __name__ == "__main__":
    print("R(nm)  RH    r2(nm)  r2/R   water wt% (contacts only)")
    for R in (5e-9, 20e-9, 75e-9, 150e-9):
        for rh in (0.5, 0.8, 0.95, 0.99):
            try:
                b, r1, r2, v = ring(R, rh)
            except ValueError:
                print(f"{R*1e9:5.0f}  {rh:4.2f}  pores fill (no discrete rings)")
                continue
            print(f"{R*1e9:5.0f}  {rh:4.2f}  {r2*1e9:6.1f}  {r2/R:5.2f}  {100*water_uptake_wt(R, rh):6.3f}")
