"""Composition -> properties for dry-compacted opacified silica bodies.

Inputs: dry mass fractions of ingredients (data/precursors.csv) and bulk density.
Outputs: true density, porosity, mixture BET, hydraulic and effective pore size,
Rosseland extinction from Mie theory, and k(T) split into solid / gas / radiation.

Calibrated constants (models/calibrate.py, Promat fumed-silica boards):
    A_SOLID = 0.0057 W/mK (300 kg/m3, 300 K, exponent 1.8)
    C_D     = 3.86  (effective gas pore size = C_D * hydraulic diameter; this multiplier
              absorbs gas-solid coupling and is NOT a literal pore size)
The alternative, equally well-fitting parameterisation (true hydraulic pore size with a
coupling multiplier chi = 1.37 on the gas term, A = 0.0069) is available as variant "B".
The spread between A and B is reported as model-form uncertainty.

Radiation: spectral mass-weighted sum of Mie transport extinction of each opacifier and of
the silica-fume spheres, plus a grey matrix floor E_FLOOR (m2/kg) for nano-silica
aggregates/fibres (ASSUMED 4 m2/kg; consistent with under-opacified lab data) and a
derating factor OPACIFIER_EFFICIENCY for agglomeration/non-spherical shape (ASSUMED 0.75;
bracketed 0.5-1.0 in sensitivity runs).
"""
from __future__ import annotations

import csv
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import numpy as np

from . import gas, radiation, solid
from . import opacifier_study as ops

ROOT = Path(__file__).resolve().parents[1]
A_SOLID = {"A": 0.0057, "B": 0.0069}
C_D = {"A": 3.86, "B": 1.0}
CHI = {"A": 0.0, "B": 1.37}
ALPHA_S = 1.8
E_FLOOR = 4.0
E_FIBRE = 20.0   # m2/kg grey extinction of ~3-12 um fibres (ASSUMED; tuned on Jo 2016 fibre series)
OPACIFIER_EFFICIENCY = 0.75
# Precipitated silica (PS) structure penalty relative to fumed silica.  ASSUMED, anchored on
# room-temperature pressure-dependent measurements: half-pressure 198 hPa (PS) vs 630-686 hPa
# (fumed) => effective pore ~3.4x larger (D06 Table 17); gas-solid coupling factor f = 0.96-3.91
# (PS) vs 0.53 (fumed) (D09, D10) => gas-term multiplier (1+f_PS)/(1+f_FS) = 1.28-3.2.
# No high-temperature coupling data exist; applying these at 816 C is an assumption.
PS_PORE_FACTOR = 3.4
PS_COUPLING = {"low": 1.28, "mid": 2.0, "high": 3.2}
SILICAS = ("FS", "SF", "PS")
OPTICS = {  # precursor id -> (optical model name, default d50 um)
    "ZR": ("zircon_assumed", 1.5), "RU": ("TiO2", 5.0), "TI": ("TiO2", 0.25),
    "FE": ("Fe2O3_k0", 1.0), "SC": ("SiC_crystal", 5.0), "FB": ("Fe2O3_k0", 0.3),
}


@lru_cache(maxsize=None)
def precursors():
    with open(ROOT / "data" / "precursors.csv", newline="") as fh:
        return {r["id"]: r for r in csv.DictReader(fh)}


@lru_cache(maxsize=None)
def _spectrum(model: str, d50_um: float):
    return ops.spectrum(model, d50_um)


@lru_cache(maxsize=None)
def _sf_spectrum(d_um: float):
    return ops.silica_matrix_spectrum(d_um)


@dataclass
class Mix:
    fractions: dict          # precursor id -> dry mass fraction (sums to 1)
    rho: float               # bulk density, kg/m3
    opacifier_d50: dict = None   # optional override of opacifier d50 (um)
    sf_d_um: float = 0.15
    bet_override: dict = None    # optional precursor id -> BET m2/g
    neck_factor: float = 1.0     # multiplier on solid term (bonding / sinter necks)
    fibre_penalty: float = 1.5   # k_solid *= 1 + fibre_penalty * w_fibre (ASSUMED; tuned on Jo 2016)
    pressure: float = 101325.0   # Pa
    e_override: float = None     # if set, grey Rosseland extinction (m2/kg) replaces the Mie model
    ps_coupling: str = "mid"     # which PS_COUPLING value to use

    def __post_init__(self):
        s = sum(self.fractions.values())
        if abs(s - 1.0) > 1e-6:
            raise ValueError(f"mass fractions sum to {s}")

    # ---- mass / volume bookkeeping
    @property
    def rho_solid(self):
        p = precursors()
        return 1.0 / sum(w / float(p[i]["true_density_kg_m3"]) for i, w in self.fractions.items())

    @property
    def porosity(self):
        return 1.0 - self.rho / self.rho_solid

    @property
    def bet(self):  # m2/kg
        p = precursors()
        ov = self.bet_override or {}
        return 1e3 * sum(w * float(ov.get(i, p[i]["bet_m2_per_g"])) for i, w in self.fractions.items())

    @property
    def d_hydraulic(self):
        return gas.hydraulic_pore_diameter(self.rho, self.rho_solid, self.bet)

    def cost_per_L(self, scale="project"):
        p = precursors()
        col = "price_usd_per_kg_project" if scale == "project" else "price_usd_per_kg_trial"
        return self.rho / 1000.0 * sum(w * float(p[i][col]) for i, w in self.fractions.items())

    # ---- radiation
    @property
    def x_ps(self):
        sil = sum(self.fractions.get(i, 0.0) for i in SILICAS)
        return self.fractions.get("PS", 0.0) / sil if sil > 0 else 0.0

    def e_rosseland(self, T, efficiency=OPACIFIER_EFFICIENCY, floor=E_FLOOR):
        if self.e_override is not None:
            return self.e_override
        spec = np.full(ops.LAM_UM.shape, floor)
        ov = self.opacifier_d50 or {}
        for i, w in self.fractions.items():
            if i in OPTICS:
                model, d = OPTICS[i]
                spec = spec + efficiency * w * _spectrum(model, float(ov.get(i, d)))
            elif i == "SF":
                spec = spec + w * _sf_spectrum(self.sf_d_um)
            elif i == "GF":
                spec = spec + w * E_FIBRE
        e, _ = radiation.rosseland_mean(ops.LAM_UM * 1e-6, spec, T)
        return e

    # ---- conductivity
    def parts(self, T, variant="A", accommodation=1.0, efficiency=OPACIFIER_EFFICIENCY):
        x = self.x_ps
        D = C_D[variant] * self.d_hydraulic * (1 + (PS_PORE_FACTOR - 1) * x)
        kg = (self.porosity * (1 + CHI[variant]) * (1 + (PS_COUPLING[self.ps_coupling] - 1) * x)
              * float(gas.k_gas_pore(T, D, accommodation, self.pressure)))
        wf = self.fractions.get("GF", 0.0)
        ks = (solid.k_solid_powerlaw(self.rho, T, A_SOLID[variant], ALPHA_S)
              * self.neck_factor * (1 + self.fibre_penalty * wf))
        kr = float(radiation.k_rad_rosseland(T, self.e_rosseland(T, efficiency), self.rho))
        return {"solid": ks, "gas": kg, "rad": kr, "total": ks + kg + kr}

    def k(self, T, variant="A", **kw):
        return self.parts(T, variant, **kw)["total"]

    def k_range(self, T):
        """Model-form + assumption envelope: variants A/B x opacifier efficiency 0.5/1.0."""
        vals = [self.k(T, v, efficiency=e) for v in ("A", "B") for e in (0.5, 0.75, 1.0)]
        if self.x_ps > 0:
            keep = self.ps_coupling
            for c in ("low", "high"):
                self.ps_coupling = c
                vals += [self.k(T, "A", efficiency=e) for e in (0.5, 1.0)]  # variant A only: B already carries a coupling multiplier
            self.ps_coupling = keep
        return min(vals), self.k(T, "A"), max(vals)
