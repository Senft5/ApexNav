"""Thermochemical screening from NIST-JANAF tables (data/raw/janaf/*.txt, unchanged
downloads from https://janaf.nist.gov/tables/<ID>.txt, 2026-12-08).

Reaction Gibbs energies are formed from tabulated delta-f G(T) (kJ/mol, 1 bar standard
state) with linear interpolation between table temperatures.  This is a restricted
pure-phase screening calculation: no solid solutions, no melts, no kinetics.  Tables
for carbonates/hydroxides stop where the JANAF table stops; no extrapolation.
Calcite and wollastonite are not in JANAF and are deliberately not included here.
"""
from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

DIR = Path(__file__).resolve().parents[1] / "data" / "raw" / "janaf"
R = 8.314462618e-3  # kJ/(mol K)
SPECIES = {
    "MgCO3": "C-079", "CO2": "C-095", "SiC_alpha": "C-100", "Ca(OH)2": "Ca-020",
    "CaO": "Ca-027", "H2O_g": "H-064", "Mg(OH)2": "H-057", "MgO": "Mg-008",
    "MgSiO3": "Mg-012", "Mg2SiO4": "Mg-028", "SiO2_quartz": "O-037", "SiO2_cr_l": "O-039",
    "ZrSiO4": "O-072",
}


@lru_cache(maxsize=None)
def table(species: str):
    rows = []
    with open(DIR / f"{SPECIES[species]}.txt") as fh:
        for line in fh.read().splitlines()[2:]:
            parts = line.split("\t")
            try:
                rows.append((float(parts[0]), float(parts[6])))
            except (ValueError, IndexError):
                continue  # transition marker lines
    arr = np.array(sorted(set(rows)))
    return arr


def dfG(species: str, T: float) -> float:
    """Standard Gibbs energy of formation, kJ/mol (elements, incl. O2, are zero)."""
    if species in ("O2", "elements"):
        return 0.0
    tab = table(species)
    if T < tab[0, 0] or T > tab[-1, 0]:
        raise ValueError(f"{species}: {T} K outside JANAF table range {tab[0,0]}-{tab[-1,0]} K")
    return float(np.interp(T, tab[:, 0], tab[:, 1]))


def drG(reaction: dict, T: float) -> float:
    """reaction: {species: stoichiometric coefficient (products +, reactants -)}; kJ/mol."""
    return sum(nu * dfG(sp, T) for sp, nu in reaction.items())


def equilibrium_T(reaction: dict, gas_species: str, p_gas_bar: float, lo: float, hi: float) -> float:
    """Temperature where the single-gas decomposition reaches partial pressure p (bar)."""
    nu = reaction[gas_species]

    def f(T):
        return drG(reaction, T) + nu * R * T * math.log(p_gas_bar)

    return brentq(f, lo, hi)


REACTIONS = {
    "MgCO3 = MgO + CO2": ({"MgCO3": -1, "MgO": 1, "CO2": 1}, "CO2"),
    "Mg(OH)2 = MgO + H2O": ({"Mg(OH)2": -1, "MgO": 1, "H2O_g": 1}, "H2O_g"),
    "Ca(OH)2 = CaO + H2O": ({"Ca(OH)2": -1, "CaO": 1, "H2O_g": 1}, "H2O_g"),
}
SOLID_REACTIONS = {
    "MgO + SiO2 = MgSiO3": {"MgO": -1, "SiO2_quartz": -1, "MgSiO3": 1},
    "2MgO + SiO2 = Mg2SiO4": {"MgO": -2, "SiO2_quartz": -1, "Mg2SiO4": 1},
    "MgSiO3 + MgO = Mg2SiO4": {"MgSiO3": -1, "MgO": -1, "Mg2SiO4": 1},
    "SiC + 2O2 = SiO2 + CO2": {"SiC_alpha": -1, "SiO2_quartz": 1, "CO2": 1},
}

if __name__ == "__main__":
    for name, (rx, g) in REACTIONS.items():
        tab_hi = min(table(s)[-1, 0] for s in rx)
        for p, label in ((1.0, "1 bar"), (0.02, "0.02 bar (humid air)" if g == "H2O_g" else "0.02 bar"),
                         (4.2e-4, "4.2e-4 bar (CO2 in air)" if g == "CO2" else "4.2e-4 bar")):
            try:
                T = equilibrium_T(rx, g, p, 298.15, tab_hi)
                print(f"{name:24s} p={label:26s} T_eq = {T:6.0f} K = {T-273.15:5.0f} C")
            except ValueError as e:
                print(f"{name:24s} p={label:26s} no root in table range ({e})")
    for name, rx in SOLID_REACTIONS.items():
        for T in (298.15, 800.0, 1100.0):
            try:
                print(f"{name:26s} T={T:7.1f} K  drG = {drG(rx, T):8.1f} kJ/mol")
            except ValueError as e:
                print(name, e)
    # hydration driving force of free MgO / CaO at 298 K in air of 50 % RH (p_H2O ~ 0.016 bar)
    for ox, hy in (("MgO", "Mg(OH)2"), ("CaO", "Ca(OH)2")):
        g = drG({ox: -1, "H2O_g": -1, hy: 1}, 298.15) - R * 298.15 * math.log(0.016)
        print(f"{ox} + H2O(g, 0.016 bar) = {hy} at 298 K: drG = {g:.1f} kJ/mol")
