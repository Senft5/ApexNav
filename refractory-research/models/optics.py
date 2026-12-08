"""Optical constants (n + ik) from the refractiveindex.info database (public domain, CC0).

Files in data/optical_nk/*.yml were downloaded unchanged on 2026-12-08 from
https://github.com/polyanskiy/refractiveindex.info-database (raw files).  Each file
names its primary reference in its REFERENCES field.  Only "tabulated nk" entries are
used.  No extrapolation: requests outside a table's wavelength range raise an error
unless clamp=True is given explicitly (then the end value is held and the caller must
flag the result as an assumption).

Caveat (epistemic): thin-film and single-crystal room-temperature constants are not the
constants of technical powders at 800 C (doping/free carriers in SiC, impurities,
temperature-broadened phonon bands).  Results are screening values.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import numpy as np
import yaml

NK_DIR = Path(__file__).resolve().parents[1] / "data" / "optical_nk"

# material key -> (file stem(s) averaged, density kg/m3, note)
MATERIALS = {
    "SiO2_glass": (["SiO2_Kischkat"], 2200.0, "amorphous SiO2 film, Kischkat 2012, 1.54-14.3 um"),
    "SiO2_franta": (["SiO2_Franta"], 2200.0, "amorphous SiO2, Franta 2016, 0.025-125 um"),
    "TiO2": (["TiO2_Siefke"], 4230.0, "TiO2 thin film (Siefke 2016); rutile density assumed"),
    "TiO2_kischkat": (["TiO2_Kischkat"], 4230.0, "TiO2 thin film (Kischkat 2012)"),
    "SiC": (["SiC_Larruquert"], 3210.0, "sputtered SiC film (Larruquert 2011); crystalline grit differs"),
    "Fe2O3": (["Fe2O3_Querry-o", "Fe2O3_Querry-e"], 5260.0, "hematite crystal, Querry 1985 (o,e averaged)"),
    "Fe3O4": (["Fe3O4_Querry"], 5170.0, "magnetite, Querry 1985"),
    "Al2O3": (["Al2O3_Querry-o"], 3980.0, "sapphire o-ray, Querry 1985"),
}


@lru_cache(maxsize=None)
def _load(stem: str):
    with open(NK_DIR / f"{stem}.yml", encoding="utf-8") as fh:
        doc = yaml.safe_load(fh)
    for block in doc["DATA"]:
        if block["type"].strip() == "tabulated nk":
            arr = np.array([[float(v) for v in line.split()] for line in block["data"].strip().splitlines()])
            order = np.argsort(arr[:, 0])
            return arr[order]
    raise ValueError(f"{stem}: no tabulated nk block")


def nk(material: str, wavelength_um, clamp: bool = False):
    """Complex refractive index n + ik at wavelength(s) in micrometres."""
    stems, _, _ = MATERIALS[material]
    lam = np.atleast_1d(np.asarray(wavelength_um, dtype=float))
    acc = np.zeros(lam.shape, dtype=complex)
    for stem in stems:
        tab = _load(stem)
        lo, hi = tab[0, 0], tab[-1, 0]
        if not clamp and (lam.min() < lo - 1e-12 or lam.max() > hi + 1e-12):
            raise ValueError(f"{stem}: wavelength outside {lo}-{hi} um")
        n = np.interp(lam, tab[:, 0], tab[:, 1])
        k = np.interp(lam, tab[:, 0], tab[:, 2])
        acc += n + 1j * k
    return acc / len(stems)


def density(material: str) -> float:
    return MATERIALS[material][1]


def wavelength_range_um(material: str):
    stems = MATERIALS[material][0]
    los, his = zip(*[(_load(s)[0, 0], _load(s)[-1, 0]) for s in stems])
    return max(los), min(his)
