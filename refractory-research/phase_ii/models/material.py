"""Phase II material evaluator: composition + structure -> k(T) split into parts.

    k = k_contact + k_coupled(gas in pores, solid, porosity) + k_rad

* gas: Knudsen-corrected (models/gases.py) at an effective pore size.  Pore size is either
  given explicitly (measured/assumed, flagged) or derived from the TRANSPORT surface area
  of the mix:  D_h = 4 V_pore / S, D_eff = c_D * D_h  (c_D family parameter).
* coupling: Zehner-Bauer-Schluender stagnant-bed model (models/structure.py), never below
  the Hashin-Shtrikman lower bound for the same phases (rigorous for isotropic media).
* contact: k_s(T) * C * f_s^n * bond_factor  (family parameters C, n).
* two-level structure (granules / porous grains / loose fill): level-1 body inside the
  grain, level-2 ZBS bed of grains with macro-voids of size ~ grain size.
* radiation: Rosseland diffusion with a spectral sum of per-precursor extinction, saturated
  at the geometric limit when grains are optically thick, plus transparent-gap limit.

Every assumption that is not anchored on a measurement of the same family raises an
out-of-domain flag; flags are returned with the numbers and are part of the result.
"""
from __future__ import annotations

import csv
import math
from functools import lru_cache
from pathlib import Path

import numpy as np

from models import opacifier_study as ops  # Phase I (read-only)
from models import optics as p1optics
from models import radiation as p1rad

from . import gases, structure

ROOT = Path(__file__).resolve().parents[1]
SIGMA = 5.670374419e-8

# family -> contact C, exponent n, pore factor c_D, ZBS shape.  CAL = calibrated here
# (models/calibrate.py); ASSUMED otherwise.  Ranges are used for the low/high scenarios.
FAMILY = {
    "nano_aggregate": dict(C=0.150, n=1.8, cD=1.6, shape=1.25),
    "fine_powder":    dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
    "platelet_clay":  dict(C=0.060, n=1.8, cD=3.0, shape=1.4),
    "fibrous_clay":   dict(C=0.060, n=1.8, cD=3.0, shape=2.5),
    "porous_grain":   dict(C=0.120, n=1.0, cD=2.0, shape=1.4),
    "expanded_grain": dict(C=0.200, n=1.0, cD=1.0, shape=1.4),
    "acicular":       dict(C=0.060, n=1.5, cD=2.0, shape=2.5),
    "fibre":          dict(C=0.050, n=1.5, cD=1.0, shape=2.5),
    "reactant":       dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
    "filler":         dict(C=0.060, n=1.8, cD=2.0, shape=1.25),
    "binder":         dict(C=0.300, n=1.0, cD=2.0, shape=1.25),
    "transforming":   dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
    "opacifier":      dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
}
# Bond state -> continuous-skeleton fraction xi (low, mid, high): the share of the solid that
# conducts as a connected network, k_skeleton = k_s * f_s * xi.  Back-calculated from measured
# bodies: xonotlite board ~0.27, insulating firebrick ~0.19, moler brick ~0.16 (see
# results/validation_by_family.csv); "pressed" and "loose" bodies have none.  For a NEW
# bonded body xi is unknown before measurement, hence the wide ranges.
BOND = {
    "loose": (0.0, 0.0, 0.0), "pressed": (0.0, 0.0, 0.01), "bonded": (0.04, 0.10, 0.20),
    "cast": (0.12, 0.20, 0.30), "sintered": (0.12, 0.20, 0.30),
}
ZBS_CONTACT = {"loose": 0.0, "pressed": 0.005, "bonded": 0.03, "cast": 0.06, "sintered": 0.06}
SCEN = {  # scenario -> (opacifier efficiency, pore-factor multiplier, bond index, accommodation)
    "low": (1.0, 0.7, 0, 0.8), "mid": (0.75, 1.0, 1, 1.0), "high": (0.4, 1.6, 2, 1.0),
}
# Fired penalty for silica-fume-dominated bodies (branch H re-read of US 6,921,506 / Phase I E03):
# 30 min at 700 C added +0.020 to +0.031 W/mK at 200-400 C to all-fume discs.  Applied additively
# (low, mid, high) when silica fume is >= 90 % of the silica and the body is used above 650 C; a
# fume/fumed blend (E08 Ex12, 2 h at 750 C, no rise) gets the penalty in the HIGH scenario only.
FIRED_PENALTY = (0.0, 0.025, 0.031)
MODEL_FORM = 0.20  # relative model-form uncertainty from grouped held-out validation (see validate.py)
E_FLOOR = 4.0  # m2/kg grey matrix floor (Phase I assumption, retained)


@lru_cache(maxsize=None)
def precursors():
    with open(ROOT / "data" / "precursors.csv", newline="") as fh:
        out = {}
        for r in csv.DictReader(fh):
            for k in ("rho_true", "bet_transport_m2_g", "d50_um", "grain_porosity", "rho_loose", "k300", "k_exp",
                      "t_limit_C", "loi", "price_low", "price_mid", "price_high"):
                r[k] = float(r[k])
            out[r["id"]] = r
        return out


@lru_cache(maxsize=None)
def _spectrum(spec: str):
    kind, *arg = spec.split(":")
    lam = ops.LAM_UM
    if kind == "grey":
        return np.full(lam.shape, float(arg[0]))
    if kind == "mie":
        return np.maximum(ops.spectrum(arg[0], float(arg[1])), 1e-4)
    if kind == "rayleigh":
        n = p1optics.nk(arg[0], lam)
        return np.maximum(p1rad.rayleigh_specific_absorption(lam * 1e-6, n, 2200.0), 1e-4)
    raise ValueError(spec)


class NotEvaluable(Exception):
    """Raised when the evaluator has no defensible model for the requested structure."""


def validate_material(m: dict):
    p = precursors()
    sol = m.get("solids") or {}
    if not sol:
        raise ValueError("material has no solids")
    for k, w in sol.items():
        if k not in p:
            raise ValueError(f"unknown precursor {k}")
        if not (isinstance(w, (int, float)) and w >= 0):
            raise ValueError(f"mass fraction of {k} is not a non-negative number")
    if abs(sum(sol.values()) - 1.0) > 1e-6:
        raise ValueError(f"mass fractions sum to {sum(sol.values()):.6f}, not 1")
    rho = m.get("bulk_density")
    if not (isinstance(rho, (int, float)) and 20 <= rho <= 3000):
        raise ValueError("bulk_density (kg/m3, as fired) missing or outside 20-3000")
    if m.get("bond", "pressed") not in BOND:
        raise ValueError(f"bond must be one of {sorted(BOND)}")
    if m.get("gas", "air") not in gases.GASES:
        raise ValueError("gas must be air or argon")
    mac = m.get("macro")
    if mac and not (0 < mac.get("void_frac", 0) < 0.9 and mac.get("grain_d_um", 0) > 0):
        raise ValueError("macro needs void_frac in (0,0.9) and grain_d_um > 0")


def k_solid(pid_fracs: dict, T):
    """Volume-weighted bulk conductivity of the skeleton-forming solids at T (W/mK).

    Dispersed opacifier grains are excluded: at a few vol % they do not form the heat path.
    """
    p = precursors()
    vol = {i: w / p[i]["rho_true"] for i, w in pid_fracs.items() if p[i]["family"] != "opacifier"}
    if not vol:  # a body made only of opacifier: use it as its own skeleton
        vol = {i: w / p[i]["rho_true"] for i, w in pid_fracs.items()}
    tot = sum(vol.values())
    return sum(v / tot * p[i]["k300"] * (300.0 / T) ** p[i]["k_exp"] for i, v in vol.items())


def e_rosseland(m: dict, T, efficiency=0.75):
    if m.get("e_override") is not None:
        return float(m["e_override"])
    p = precursors()
    spec = np.full(ops.LAM_UM.shape, E_FLOOR)
    oov = m.get("optics_override") or {}
    for i, w in m["solids"].items():
        s = _spectrum(oov.get(i, p[i]["optics"]))
        spec = spec + w * s * (efficiency if p[i]["family"] == "opacifier" else 1.0)
    e, _ = p1rad.rosseland_mean(ops.LAM_UM * 1e-6, spec, T)
    return float(e)


def evaluate(m: dict, T, scenario="mid"):
    """Return dict(solid, gas, rad, total, porosity, D_eff_nm, e, flags) at temperature T (K)."""
    validate_material(m)
    p = precursors()
    eff, pore_mult, bidx, alpha = SCEN[scenario]
    sol = m["solids"]
    rho = float(m["bulk_density"])
    gas = m.get("gas", "air")
    press = float(m.get("pressure_Pa", 101325.0))
    flags = []
    rho_s = 1.0 / sum(w / p[i]["rho_true"] for i, w in sol.items())
    if rho >= rho_s:
        raise ValueError("bulk density exceeds true density")
    phi_tot = 1.0 - rho / rho_s
    mac = m.get("macro")
    phi2 = mac["void_frac"] if mac else 0.0
    rho_grain = rho / (1.0 - phi2)
    if rho_grain >= rho_s:
        raise ValueError("macro void fraction inconsistent with bulk density")
    phi1 = 1.0 - rho_grain / rho_s
    # family parameters, mass-weighted for contact, surface-weighted for the pore factor
    bov = m.get("bet_override") or {}
    area = {i: w * float(bov.get(i, p[i]["bet_transport_m2_g"])) * 1e3 for i, w in sol.items()}
    S = sum(area.values())  # m2 per kg of solids
    fam = {k: sum(w * FAMILY[p[i]["family"]][k] for i, w in sol.items()) for k in ("C", "n", "shape")}
    cD = sum(a * FAMILY[p[i]["family"]]["cD"] for i, a in area.items()) / S
    ks = k_solid(sol, T)
    # level 1 pore size
    pore = m.get("pore") or {}
    if pore.get("d_nm"):
        D1 = pore["d_nm"] * 1e-9 * (pore_mult if pore.get("basis", "assumed") != "measured" else 1.0)
        flags.append("pore size supplied, not derived (" + pore.get("basis", "assumed") + ")")
    else:
        D1 = cD * pore_mult * 4.0 * (1.0 / rho_grain - 1.0 / rho_s) / S
    kg1 = float(gases.k_pore(gas, T, D1, press, alpha))
    bond = m.get("bond", "pressed")
    fs1 = 1.0 - phi1
    k_contact = ks * fs1 * (fam["C"] * fs1 ** (fam["n"] - 1.0) + BOND[bond][bidx])
    if phi1 > 0.02:
        k_cpl = max(structure.zbs(kg1, ks, phi1, fam["shape"]), structure.hs_bounds(ks, kg1, phi1)[0])
    else:
        k_cpl = ks
    k1 = min(k_contact + k_cpl, structure.hs_bounds(ks, kg1, phi1)[1])
    k_cond, D2 = k1, None
    if mac:
        d_g = mac["grain_d_um"] * 1e-6
        D2 = mac.get("void_d_um", 0.4 * mac["grain_d_um"] * phi2 / max(1 - phi2, 0.1)) * 1e-6
        kg2 = float(gases.k_pore(gas, T, D2, press, alpha))
        k_cond = max(structure.zbs(kg2, k1, phi2, 1.4, ZBS_CONTACT[bond]), structure.hs_bounds(k1, kg2, phi2)[0])
    # radiation
    e = e_rosseland(m, T, eff)
    beta = e * rho
    if mac:
        d_g = mac["grain_d_um"] * 1e-6
        tau_g = (2.0 / 3.0) * e * rho_grain * d_g
        beta = 1.5 * (1 - phi2) / d_g * (1.0 - math.exp(-tau_g))
        if tau_g > 1.0:
            flags.append("grains optically thick: radiation set by grain size, not opacifier dose")
    gap = m.get("transparent_gap_um")
    if gap:  # cracks / joints / spacer gaps in series with the body
        beta = min(beta, 4.0 / (3.0 * gap * 1e-6))
        flags.append("transparent gap limits extinction")
    k_rad = 16.0 * SIGMA * T ** 3 / (3.0 * beta)
    w_sf, w_fs = sol.get("SF", 0.0), sol.get("FS", 0.0) + sol.get("PS", 0.0)
    service_C = float(m.get("service_C", 816.0))
    if w_sf >= 0.3 and service_C > 650.0 and bond != "loose":
        if w_sf / (w_sf + w_fs) >= 0.9:
            k_cond += FIRED_PENALTY[bidx]
            flags.append("silica-fume body above 650 C: fired penalty applied (E03, 30 min at 700 C)")
        elif scenario == "high":
            k_cond += FIRED_PENALTY[2] * w_sf
            flags.append("fume/fumed blend above 650 C: neck growth possible (E03 vs E08 disagree)")
    # split for reporting: gas share = what remains if the solid had zero conductivity is not
    # separable in a coupled model; report coupled conduction and the contact term.
    out = dict(contact=k_contact * (k_cond / k1 if mac else 1.0), conduction=k_cond, rad=k_rad,
               total=k_cond + k_rad, porosity=phi_tot, phi1=phi1, D1_nm=D1 * 1e9,
               D2_um=None if D2 is None else D2 * 1e6, k_gas_pore=kg1, e=e, k_solid_bulk=ks, flags=flags)
    return out


def domain_flags(m: dict, T):
    """Out-of-domain / stability flags that do not depend on scenario."""
    p = precursors()
    fl = []
    Tc = T - 273.15
    for i, w in m["solids"].items():
        r = p[i]
        if w > 0.02 and Tc > r["t_limit_C"]:
            fl.append(f"{i} above its limit {r['t_limit_C']:.0f} C at {Tc:.0f} C: {r['property_basis'][:70]}")
        if w >= 0.05 and ("ASSUMED" in r["property_basis"] or "PROXY" in r["property_basis"]):
            fl.append(f"{i}: property basis contains assumptions ({r['property_basis'][:60]})")
    fams = {p[i]["family"] for i, w in m["solids"].items() if w >= 0.2}
    if not fams & {"nano_aggregate", "expanded_grain", "porous_grain", "fibre"}:
        fl.append("no measured k(T) anchor for this matrix family: structural parameters are assumed")
    if m.get("gas", "air") != "air" or m.get("pressure_Pa", 101325.0) < 9e4:
        fl.append("NON-AIR: needs a sealed, purged or evacuated enclosure (separate category)")
    return fl


def k_scenarios(m: dict, T):
    r = {s: evaluate(m, T, s) for s in ("low", "mid", "high")}
    mid = r["mid"]["total"]
    lo = min(r["low"]["total"], mid * (1 - MODEL_FORM))
    hi = max(r["high"]["total"], mid * (1 + MODEL_FORM))
    return lo, mid, hi, r["mid"]


def cost_per_L(m: dict, which="price_mid"):
    """Dry-material cost per litre of fired body; green mass = fired mass / (1 - LOI)."""
    p = precursors()
    sol = m["solids"]  # fired-basis mass fractions
    green = {i: w / (1.0 - p[i]["loi"]) for i, w in sol.items()}
    return m["bulk_density"] / 1000.0 * sum(g * p[i][which] for i, g in green.items())


def loose_density(m: dict):
    """Loose-fill bulk density of the dry mix if powders simply share volume (kg/m3).

    rho_loose values are vendor/handbook class values (ASSUMED where no datasheet was opened).
    A body lighter than this needs a pore-forming process (foaming, floc drying, burnout,
    freeze casting) that this evaluator does not model.
    """
    p = precursors()
    return 1.0 / sum(w / p[i]["rho_loose"] for i, w in m["solids"].items())
