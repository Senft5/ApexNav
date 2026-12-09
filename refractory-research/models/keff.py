"""Effective conductivity of an opacified nanoporous body:  k = k_solid + k_gas + k_rad.

The additive split is an effective-medium approximation.  Gas-solid coupling (gas
bridging the contact resistance between particles) is not resolved separately: it is
lumped into the calibrated solid amplitude A and an optional multiplier chi on the gas
term, so fitted parameters are effective values, valid near the calibration density.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Sequence

import numpy as np

from . import gas, radiation, solid


@dataclass
class Body:
    rho: float                       # bulk density kg/m3
    rho_solid: float                 # mass-weighted true density kg/m3
    pore_D: Sequence[float]          # pore diameters, m
    pore_frac: Sequence[float]       # pore-volume fractions
    e_R: Callable[[float], float]    # Rosseland specific extinction m2/kg as f(T)
    A_solid: float = 0.008           # W/mK at rho_ref and 300 K
    alpha_solid: float = 1.8
    rho_ref: float = 300.0
    s_T: float = 0.45
    accommodation: float = 1.0
    chi: float = 0.0                 # gas-solid coupling multiplier on gas term
    n_eff: float = 1.0
    gas_mode: str = "parallel"
    extra: dict = field(default_factory=dict)

    @property
    def porosity(self):
        return 1.0 - self.rho / self.rho_solid

    def k_gas(self, T):
        return self.porosity * (1 + self.chi) * gas.k_gas_distribution(
            T, self.pore_D, self.pore_frac, self.accommodation, self.gas_mode)

    def k_solid(self, T):
        return solid.k_solid_powerlaw(self.rho, T, self.A_solid, self.alpha_solid, self.rho_ref, self.s_T)

    def k_rad(self, T):
        return float(radiation.k_rad_rosseland(T, self.e_R(T), self.rho, self.n_eff))

    def k(self, T):
        return self.k_solid(T) + self.k_gas(T) + self.k_rad(T)

    def parts(self, T):
        return {"solid": self.k_solid(T), "gas": self.k_gas(T), "rad": self.k_rad(T), "total": self.k(T)}
