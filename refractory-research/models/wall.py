"""Steady 1-D multilayer wall with temperature-dependent conductivities.

For each layer  q * L = integral_{T_cold}^{T_hot} k(T) dT  (Kirchhoff), interfaces are
continuous (perfect contact unless a contact resistance is given), and the exterior
surface loses heat by natural convection plus grey-body radiation to ambient.
Reports heat flux, interface temperatures, cold-face temperature, U-value and the
system-level effective conductivity k_eff = q * L_total / (T_hot - T_cold_face).
A system-level k_eff is NOT a material-level conductivity at 816 C mean temperature.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Sequence

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

SIGMA = 5.670374419e-8


@dataclass
class Layer:
    name: str
    thickness_m: float
    k_of_T: Callable[[float], float]  # T in kelvin -> W/(m K)
    contact_resistance_m2K_W: float = 0.0  # on the cold side of the layer


def _cold_side_temperature(layer: Layer, t_hot: float, q: float, t_floor: float) -> float:
    target = q * layer.thickness_m

    def f(t_cold):
        return quad(layer.k_of_T, t_cold, t_hot, limit=200)[0] - target

    if f(t_floor) < 0:  # layer cannot carry q even down to the floor temperature
        return float("nan")
    return brentq(f, t_floor, t_hot, xtol=1e-6)


def h_natural_vertical(t_surf: float, t_amb: float) -> float:
    """Simplified natural-convection coefficient for a vertical plate in air, W/(m2 K).

    h = 1.31 * dT^(1/3) (turbulent-range engineering correlation; +-30 % is typical and is
    explored through h_scale in solve_wall).
    """
    return 1.31 * max(t_surf - t_amb, 1e-9) ** (1.0 / 3.0)


def exterior_flux(t_surf: float, t_amb: float, emissivity: float, h_scale: float = 1.0) -> float:
    return (h_scale * h_natural_vertical(t_surf, t_amb) * (t_surf - t_amb)
            + emissivity * SIGMA * (t_surf ** 4 - t_amb ** 4))


def solve_wall(layers: Sequence[Layer], t_hot_face: float, t_amb: float = 298.15,
               emissivity: float = 0.9, h_scale: float = 1.0):
    """Return dict with q (W/m2), interface temperatures (K), cold-face T, U and k_eff."""

    def profile(q):
        temps = [t_hot_face]
        t = t_hot_face
        for layer in layers:
            t = _cold_side_temperature(layer, t, q, t_amb)
            if np.isnan(t):
                return None
            t -= q * layer.contact_resistance_m2K_W
            temps.append(t)
        return temps

    def residual(q):
        temps = profile(q)
        if temps is None or temps[-1] <= t_amb:
            return -1.0  # q too large
        return exterior_flux(temps[-1], t_amb, emissivity, h_scale) - q

    q_hi = exterior_flux(t_hot_face, t_amb, emissivity, h_scale)
    q = brentq(residual, 1e-3, q_hi, xtol=1e-6)
    temps = profile(q)
    total_l = sum(l.thickness_m for l in layers)
    return {
        "q_W_m2": q,
        "interface_T_K": temps,
        "cold_face_T_K": temps[-1],
        "U_W_m2K": q / (t_hot_face - t_amb),
        "k_eff_system_W_mK": q * total_l / (t_hot_face - temps[-1]),
        "mean_T_K_per_layer": [(a + b) / 2 for a, b in zip(temps[:-1], temps[1:])],
    }
